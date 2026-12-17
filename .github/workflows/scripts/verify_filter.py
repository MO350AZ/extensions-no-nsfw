import gzip
import json
import sys
from html.parser import HTMLParser
from pathlib import Path

import index_pb2

REPO_DIR = Path.cwd()

ALLOWED_PB_STANDARD = {
    index_pb2.CONTENT_WARNING_SAFE,
    index_pb2.CONTENT_WARNING_MIXED,
}
ALLOWED_PB_STRICT = {
    index_pb2.CONTENT_WARNING_SAFE,
}

ALLOWED_JSON_STANDARD = {"CONTENT_WARNING_SAFE", "CONTENT_WARNING_MIXED"}
ALLOWED_JSON_STRICT = {"CONTENT_WARNING_SAFE"}


class LinkExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "a":
            for k, v in attrs:
                if k.lower() == "href" and v is not None:
                    self.links.append(v)


def verify_variant(
    variant_dir: Path,
    label: str,
    expected_name: str,
    expected_badge: str,
    expected_count: int,
    allowed_pb: set[int],
    allowed_json: set[str],
    errors: list[str],
) -> None:
    pb_path = variant_dir / "index.pb"
    if not pb_path.is_file():
        errors.append(f"[{label}] Missing {pb_path}")
        return

    pb_index = index_pb2.Index()
    try:
        with gzip.open(pb_path, "rb") as f:
            pb_index.ParseFromString(f.read())
    except Exception as exc:
        errors.append(f"[{label}] Failed to parse {pb_path}: {exc}")
        return

    if pb_index.name == "Keiyoushi" or pb_index.name != expected_name:
        errors.append(
            f"[{label}] Unexpected index.pb name: {pb_index.name!r} (expected {expected_name!r})"
        )
    if pb_index.badgeLabel != expected_badge:
        errors.append(
            f"[{label}] Unexpected index.pb badgeLabel: {pb_index.badgeLabel!r} (expected {expected_badge!r})"
        )

    pb_exts = pb_index.extensionList.extensions
    if len(pb_exts) != expected_count:
        errors.append(
            f"[{label}] index.pb count {len(pb_exts)} != stats.json {expected_count}"
        )

    pb_pkgs: set[str] = set()
    pb_apk_urls: set[str] = set()
    for ext in pb_exts:
        pb_pkgs.add(ext.packageName)
        pb_apk_urls.add(ext.resources.apkUrl)
        if ext.contentWarning not in allowed_pb:
            errors.append(
                f"[{label}] index.pb contains disallowed contentWarning={ext.contentWarning} for {ext.packageName}"
            )

    for json_name in ("index.json", "index.min.json"):
        json_path = variant_dir / json_name
        if not json_path.is_file():
            errors.append(f"[{label}] Missing {json_path}")
            continue
        try:
            data = json.loads(json_path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"[{label}] Failed to parse {json_path}: {exc}")
            continue

        if not isinstance(data, dict):
            errors.append(f"[{label}] {json_name} is not a v2 JSON object")
            continue
        if data.get("name") == "Keiyoushi" or data.get("name") != expected_name:
            errors.append(
                f"[{label}] {json_name} unexpected name: {data.get('name')!r}"
            )
        if data.get("badgeLabel") != expected_badge:
            errors.append(
                f"[{label}] {json_name} unexpected badgeLabel: {data.get('badgeLabel')!r}"
            )

        exts = data.get("extensionList", {}).get("extensions", [])
        if len(exts) != expected_count:
            errors.append(
                f"[{label}] {json_name} count {len(exts)} != stats.json {expected_count}"
            )

        json_pkgs: set[str] = set()
        for ext in exts:
            pkg = ext.get("packageName", "")
            cw = ext.get("contentWarning", "")
            json_pkgs.add(pkg)
            if cw not in allowed_json:
                errors.append(
                    f"[{label}] {json_name} contains disallowed contentWarning={cw!r} for {pkg}"
                )
        if json_pkgs != pb_pkgs:
            errors.append(f"[{label}] {json_name} package set differs from index.pb")

    html_path = variant_dir / "index.html"
    if not html_path.is_file():
        errors.append(f"[{label}] Missing {html_path}")
    else:
        parser = LinkExtractor()
        parser.feed(html_path.read_text(encoding="utf-8"))
        if len(parser.links) != len(pb_exts):
            errors.append(
                f"[{label}] index.html link count {len(parser.links)} != index.pb count {len(pb_exts)}"
            )
        bad_links = [href for href in parser.links if href not in pb_apk_urls]
        if bad_links:
            errors.append(
                f"[{label}] index.html contains {len(bad_links)} link(s) not in index.pb (first: {bad_links[0]})"
            )

    repo_json_path = variant_dir / "repo.json"
    if not repo_json_path.is_file():
        errors.append(f"[{label}] Missing {repo_json_path}")
    else:
        try:
            repo_meta = json.loads(repo_json_path.read_text(encoding="utf-8"))
            if repo_meta.get("meta", {}).get("name") != expected_name:
                errors.append(
                    f"[{label}] repo.json meta.name != {expected_name!r}"
                )
        except Exception as exc:
            errors.append(f"[{label}] Failed to parse {repo_json_path}: {exc}")


def main() -> int:
    errors: list[str] = []

    if (REPO_DIR / "release-assets.json").exists():
        errors.append("release-assets.json must not exist")

    stats_path = REPO_DIR / "stats.json"
    if not stats_path.is_file():
        errors.append("Missing stats.json")
        stats = {}
    else:
        try:
            stats = json.loads(stats_path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Failed to parse stats.json: {exc}")
            stats = {}

    total = stats.get("total", 0)
    std_count = stats.get("standard", 0)
    strict_count = stats.get("strict", 0)
    if std_count <= 0 or strict_count <= 0:
        errors.append(
            f"Invalid counts in stats.json: standard={std_count}, strict={strict_count}"
        )
    if stats.get("removed_standard") != total - std_count:
        errors.append("stats.json removed_standard mismatch")
    if stats.get("removed_strict") != total - strict_count:
        errors.append("stats.json removed_strict mismatch")

    verify_variant(
        variant_dir=REPO_DIR,
        label="standard",
        expected_name="Extensions No NSFW",
        expected_badge="NF",
        expected_count=std_count,
        allowed_pb=ALLOWED_PB_STANDARD,
        allowed_json=ALLOWED_JSON_STANDARD,
        errors=errors,
    )

    verify_variant(
        variant_dir=REPO_DIR / "strict",
        label="strict",
        expected_name="Extensions No NSFW (Strict)",
        expected_badge="NFS",
        expected_count=strict_count,
        allowed_pb=ALLOWED_PB_STRICT,
        allowed_json=ALLOWED_JSON_STRICT,
        errors=errors,
    )

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(
        f"Verification passed: standard={std_count}, strict={strict_count}, total={total}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
