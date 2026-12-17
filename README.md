Safe NSFW-filtered extension repository for Mihon, Tachimanga, and compatible manga reader apps.

![Last Commit](https://img.shields.io/github/last-commit/MO350AZ/extensions-no-nsfw/repo?style=for-the-badge&label=Last%20Update)
![Auto Update](https://img.shields.io/github/actions/workflow/status/MO350AZ/extensions-no-nsfw/filter.yml?branch=repo&style=for-the-badge&label=Auto%20Update)
![NSFW Free](https://img.shields.io/badge/NSFW-Free-success?style=for-the-badge)
![Auto Sync](https://img.shields.io/badge/Auto%20Sync-Hourly-blue?style=for-the-badge)
![Standard Extensions](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FMO350AZ%2Fextensions-no-nsfw%2Frepo%2Fstats.json&query=%24.standard&label=Standard%20Extensions&color=success&style=for-the-badge)
![Strict Extensions](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FMO350AZ%2Fextensions-no-nsfw%2Frepo%2Fstats.json&query=%24.strict&label=Strict%20Extensions&color=blue&style=for-the-badge)

# 📚 Extensions No NSFW

A filtered mirror of the **Keiyoushi** extension index that excludes **NSFW (+18)** extensions (and **Mixed** sources in Strict mode) without modifying any APK files.

مستودع فهارس مفلتر من **Keiyoushi** يستبعد إضافات **(+18)** تلقائيًا (والمصادر المختلطة في النسخة الصارمة) دون تعديل ملفات الـ APK الأصلية.

---

## 🔗 Quick Setup | الإضافة السريعة

Go to: **Settings → Browse → Extension Repositories → Add**

**Standard (Recommended) | النسخة العادية (موصى بها)** — `Extensions No NSFW` (`NF`)
```text
[https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/repo.json](https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/repo.json)
```

**Strict (Safe Only) | النسخة الصارمة** — `Extensions No NSFW (Strict)` (`NFS`)
```text
[https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/strict/repo.json](https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/strict/repo.json)
```

<details>
<summary><b>Alternative / Direct Index URLs | روابط بديلة (index.pb / index.min.json)</b></summary>

Most modern apps only need `repo.json` above. Use these only if your client asks for a direct index URL (`index.min.json` is a minified v2 copy, not legacy Mihon v1):

* **Standard `index.pb`:** `https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/index.pb`
* **Standard `index.min.json`:** `https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/index.min.json`
* **Strict `index.pb`:** `https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/strict/index.pb`
* **Strict `index.min.json`:** `https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/strict/index.min.json`

</details>

---

## 🛡️ Editions | النسخ المتوفرة

| Edition / النسخة | In-App Name / الاسم والشارة | Filter / ما يتم الإبقاء عليه |
| :--- | :--- | :--- |
| **Standard** (العادية) | `Extensions No NSFW` (`NF`) | **SAFE** + **MIXED** (like MangaDex). Drops NSFW & unknown ratings.<br>تبقي **SAFE** و**MIXED** وتستبعد الإباحية وأي تصنيف غير معروف. |
| **Strict** (الصارمة) | `Extensions No NSFW (Strict)` (`NFS`) | **SAFE** only. Drops NSFW, MIXED & unknown ratings.<br>تبقي **SAFE** فقط وتستبعد الباقي. |

---

## 📱 Supported Apps | التطبيقات المدعومة

| App | Platform | Note |
| :--- | :--- | :--- |
| **[Mihon](https://mihon.app)** | Android | ⭐ Recommended |
| **[Tachimanga](https://tachimanga.app)** | iOS / iPadOS / macOS | ⭐ Recommended |
| **[Suwayomi](https://suwayomi.com)** | Windows / Linux / macOS | Supported |
| **[Tachiyomi](https://tachiyomi.org)** | Android | Discontinued (older builds may still work) |

---

## ✨ How It Works | المميزات

* **Allowlist filtering:** Only extensions labeled `SAFE` (or `MIXED` in Standard) pass through; unknown labels are dropped automatically.
* **Hourly sync:** Syncs with upstream about once an hour (GitHub may delay scheduled runs).
* **Untouched packages:** No APKs are modified, rebuilt, or redistributed, and upstream's `release-assets.json` is excluded.

---

## ⚖️ Source & Disclaimer | المصدر وإخلاء المسؤولية

Built from the official **[Keiyoushi Extensions Repository](https://github.com/keiyoushi/extensions)**. This project is **independent** and not affiliated with or endorsed by Keiyoushi. All extensions, icons, and metadata belong to their respective owners.

هذا المشروع **مستقل** ولا يتبع مستودع **Keiyoushi** الرسمي. جميع الإضافات والأيقونات والبيانات الوصفية ملك لأصحابها الأصليين، ودور هذا المستودع يقتصر على توليد فهارس مفلترة فقط.
