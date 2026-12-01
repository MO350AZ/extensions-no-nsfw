import gzip
import html
import json
from pathlib import Path

from google.protobuf import json_format

import index_pb2

REPO_DIR = Path.cwd()
STRICT_DIR = REPO_DIR / "strict"
STRICT_DIR.mkdir(exist_ok=True)

BASE_RAW_URL = "https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo"
SIGNING_KEY = "9add655a78e96c4ec7a53ef89dccb557cb5d767489fac5e785d671a5a75d4da2"


def write_variant(
    out_dir: Path,
    base_index: index_pb2.Index,
    raw_json,
    excluded_warnings: set,
    repo_name: str,
    index_v2_url: str,
) -> int:
    variant = index_pb2.Index()
    variant.CopyFrom(base_index)

    filtered = [
        ext
        for ext in variant.extensionList.extensions
        if ext.contentWarning not in excluded_warnings
    ]
    allowed_pkgs = {ext.packageName for ext in filtered}

    del variant.extensionList.extensions[:]
    variant.extensionList.extensions.extend(filtered)

    # 1. index.pb (mtime=0 يمنع الكوميتات الوهمية كل 30 دقيقة)
    (out_dir / "index.pb").write_bytes(
        gzip.compress(variant.SerializeToString(deterministic=True), mtime=0)
    )

    # 2. index.json & index.min.json (يحافظ على صيغة Mihon v1 لو كانت list)
    if isinstance(raw_json, list):
        filtered_json = [
            ext
            for ext in raw_json
            if ext.get("nsfw", 0) != 1
            and (ext.get("pkg") in allowed_pkgs or ext.get("packageName") in allowed_pkgs)
        ]
        (out_dir / "index.json").write_text(
            json.dumps(filtered_json, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        (out_dir / "index.min.json").write_text(
            json.dumps(filtered_json, separators=(",", ":"), ensure_ascii=False),
            encoding="utf-8",
        )
    else:
        pb_json_str = json_format.MessageToJson(
            variant,
            preserving_proto_field_name=True,
            always_print_fields_with_no_presence=False,
        )
        (out_dir / "index.json").write_text(pb_json_str, encoding="utf-8")
        (out_dir / "index.min.json").write_text(
            json.dumps(json.loads(pb_json_str), separators=(",", ":"), ensure_ascii=False),
            encoding="utf-8",
        )

    # 3. index.html
    lines = [
        "<!DOCTYPE html>",
        "<html>",
        "<head>",
        '<meta charset="UTF-8">',
        f"<title>{html.escape(repo_name)}</title>",
        "</head>",
        "<body>",
        "<pre>",
    ]
    for ext in variant.extensionList.extensions:
        url = html.escape(ext.resources.apkUrl)
        name = html.escape(f"Tachiyomi: {ext.name}")
        lines.append(f'<a href="{url}">{name}</a>')
    lines.extend(["</pre>", "</body>", "</html>", ""])
    (out_dir / "index.html").write_text("\n".join(lines), encoding="utf-8")

    # 4. repo.json
    repo_meta = {
        "index_v2": index_v2_url,
        "meta": {
            "name": repo_name,
            "website": "https://github.com/MO350AZ/extensions-no-nsfw",
            "signingKeyFingerprint": SIGNING_KEY,
        },
    }
    (out_dir / "repo.json").write_text(
        json.dumps(repo_meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    return len(filtered)


with gzip.open(REPO_DIR / "index.pb", "rb") as f:
    source_index = index_pb2.Index()
    source_index.ParseFromString(f.read())

raw_json_data = json.loads((REPO_DIR / "index.json").read_text(encoding="utf-8"))
total_before = len(source_index.extensionList.extensions)

# النسخة العادية: تحذف NSFW الصرف فقط وتبقي MIXED
std_count = write_variant(
    out_dir=REPO_DIR,
    base_index=source_index,
    raw_json=raw_json_data,
    excluded_warnings={index_pb2.CONTENT_WARNING_NSFW},
    repo_name="Extensions No NSFW",
    index_v2_url=f"{BASE_RAW_URL}/index.pb",
)

# النسخة الصارمة: تحذف NSFW + MIXED
strict_count = write_variant(
    out_dir=STRICT_DIR,
    base_index=source_index,
    raw_json=raw_json_data,
    excluded_warnings={
        index_pb2.CONTENT_WARNING_NSFW,
        index_pb2.CONTENT_WARNING_MIXED,
    },
    repo_name="Extensions No NSFW (Strict)",
    index_v2_url=f"{BASE_RAW_URL}/strict/index.pb",
)
stats = {
    "total": total_before,
    "standard": std_count,
    "strict": strict_count,
    "removed_standard": total_before - std_count,
    "removed_strict": total_before - strict_count,
}
(REPO_DIR / "stats.json").write_text(
    json.dumps(stats, indent=2), encoding="utf-8"
)
if std_count == 0 or strict_count == 0:
    raise SystemExit("Safety stop: filtered extension list is empty!")

if total_before - std_count == 0:
    raise SystemExit("Safety stop: 0 NSFW extensions removed — upstream schema may have changed!")
print(f"Total upstream   : {total_before}")
print(f"Standard (noNSFW): {std_count} (removed {total_before - std_count})")
print(f"Strict (safeOnly): {strict_count} (removed {total_before - strict_count})")
