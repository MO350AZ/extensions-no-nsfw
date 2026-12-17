Safe NSFW-filtered extension repository for Mihon, Tachimanga, Tachiyomi, and other compatible manga reader applications.

![Last Commit](https://img.shields.io/github/last-commit/MO350AZ/extensions-no-nsfw/repo?style=for-the-badge&label=Last%20Update)
![Auto Update](https://img.shields.io/github/actions/workflow/status/MO350AZ/extensions-no-nsfw/filter.yml?branch=repo&style=for-the-badge&label=Auto%20Update)
![NSFW Free](https://img.shields.io/badge/NSFW-Free-success?style=for-the-badge)
![Auto Sync](https://img.shields.io/badge/Auto%20Sync-Hourly-blue?style=for-the-badge)
![Standard Extensions](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FMO350AZ%2Fextensions-no-nsfw%2Frepo%2Fstats.json&query=%24.standard&label=Standard%20Extensions&color=success&style=for-the-badge)
![Strict Extensions](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FMO350AZ%2Fextensions-no-nsfw%2Frepo%2Fstats.json&query=%24.strict&label=Strict%20Extensions&color=blue&style=for-the-badge)

# 📚 Extensions No NSFW for Mihon & Tachimanga

### Safe Extensions Repository for Mihon & Compatible Apps

A filtered extension repository for Mihon-compatible applications that automatically excludes extensions marked as **NSFW (+18)** while staying synchronized with the official **Keiyoushi** repository—available in both **Standard** and **Strict** editions.

مستودع إضافات مفلتر يستبعد تلقائيًا الإضافات المصنفة **(+18)**، مع المزامنة المستمرة مع مستودع **Keiyoushi** الرسمي، دون تعديل ملفات الإضافات الأصلية أو الشيفرة المصدرية—ومتوفر بنسختين: **العادية (Standard)** و**الصارمة (Strict)**.

---

# 🛡️ Available Editions | النسخ المتوفرة

| Edition / النسخة | What's Filtered / ما يتم استبعاده | Best For / الأنسب لـ |
| :--- | :--- | :--- |
| **Standard (Default)**<br>النسخة العادية (الافتراضية) | Removes **NSFW-only** extensions (`CONTENT_WARNING_NSFW`). Keeps general/mixed sources like MangaDex.<br>تستبعد الإضافات الإباحية الصرفة فقط وتبقي المصادر العامة/المختلطة مثل MangaDex. | Most users who want adult-only sites removed without losing major manga sources.<br>أغلب المستخدمين لإزالة المواقع الإباحية دون خسارة المصادر الكبرى. |
| **Strict**<br>النسخة الصارمة | Removes **both NSFW and Mixed** extensions (`CONTENT_WARNING_NSFW` + `CONTENT_WARNING_MIXED`).<br>تستبعد الإضافات المصنفة **NSFW** والمصادر المختلطة **Mixed** معًا. | Users who want a strictly safe-only list with zero mixed sources.<br>من يريد قائمة آمنة بالكامل بدون أي مصادر مختلطة. |

---

# 📱 Supported Applications | التطبيقات المدعومة

This repository is compatible with applications that support **Mihon / Keiyoushi** extension repositories.

هذا المستودع متوافق مع التطبيقات التي تدعم مستودعات إضافات **Mihon / Keiyoushi**.

| Application | Platform | Official Website |
| :--- | :--- | :--- |
| **Mihon** ⭐ Recommended for Android | Android | https://mihon.app |
| **Tachimanga** ⭐ Recommended for iPhone / iPad / Mac | iOS / iPadOS / macOS | https://tachimanga.app |
| **Suwayomi** | Windows / Linux / macOS | https://suwayomi.com |
| **Tachiyomi** *(Discontinued)* | Android | https://tachiyomi.org |

> **Android:** We recommend using **Mihon**, the actively maintained successor to Tachiyomi.
>
> **iPhone / iPad / Mac:** We recommend using **Tachimanga**.

> **مستخدمي Android:** نوصي باستخدام **Mihon**، فهو الخليفة الرسمي لـ Tachiyomi وما يزال يحصل على تحديثات مستمرة.
>
> **مستخدمي iPhone / iPad / Mac:** نوصي باستخدام **Tachimanga**.

> **Note:** Tachiyomi is no longer actively maintained, but older installations may still work with this repository.
>
> **ملاحظة:** توقف تطوير Tachiyomi رسميًا، لكن قد تستمر بعض النسخ القديمة في العمل مع هذا المستودع.

---

# 🔗 Repository URLs | روابط المستودع

Add your preferred URL inside your application via:

**Settings → Browse → Extension Repositories → Add**

أضف الرابط المناسب لك داخل التطبيق من خلال:

**Settings → Browse → Extension Repositories → Add**

## ✅ Standard Edition (Recommended) | النسخة العادية (موصى بها)

### ⭐ Modern Apps (`repo.json`)
```text
https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/repo.json
```

### 📦 Raw Protobuf Index (`index.pb`)
```text
https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/index.pb
```

### 📄 Minified v2 JSON Index (`index.min.json`)
*Minified copy of the v2 JSON index (not legacy Mihon v1 format):*
```text
https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/index.min.json
```

---

## 🔒 Strict Edition (No NSFW & No Mixed) | النسخة الصارمة

### ⭐ Modern Apps (`repo.json`)
```text
https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/strict/repo.json
```

### 📦 Raw Protobuf Index (`index.pb`)
```text
https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/strict/index.pb
```

### 📄 Minified v2 JSON Index (`index.min.json`)
*Minified copy of the v2 JSON index (not legacy Mihon v1 format):*
```text
https://raw.githubusercontent.com/MO350AZ/extensions-no-nsfw/repo/strict/index.min.json
```

---

# ✨ Features | المميزات

### English

* ✅ Uses strict **allowlist** filtering (`CONTENT_WARNING_SAFE` + `CONTENT_WARNING_MIXED` in Standard; `CONTENT_WARNING_SAFE` only in Strict), automatically dropping NSFW and any unknown classifications.
* ✅ Keeps the original extension packages and metadata untouched, and excludes `release-assets.json`.
* ✅ Does **NOT** modify APK files or source code.
* ✅ Automatically synchronized with the official repository.
* ✅ Updated **hourly**.

### العربية

* ✅ استبعاد تلقائي لجميع الإضافات المصنفة **(+18)** عبر قائمة سماح صارمة (**Allowlist**): تبقي `SAFE` و`MIXED` في النسخة العادية و`SAFE` فقط في النسخة الصارمة، وتستبعد تلقائيًا أي تصنيف إباحي أو غير معروف.
* ✅ الحفاظ على ملفات الإضافات وبياناتها الأصلية دون تعديل، مع استبعاد ملف `release-assets.json`.
* ✅ لا يتم تعديل ملفات **APK** أو الشيفرة المصدرية.
* ✅ مزامنة تلقائية مع المستودع الرسمي.
* ✅ تحديث تلقائي **كل ساعة**.

---

# 🔄 Automatic Updates | التحديثات التلقائية

This repository synchronizes with the official **Keiyoushi** repository **hourly**.

* New extensions are added automatically.
* Existing extensions are updated automatically.
* NSFW (and Mixed in Strict) extensions are excluded automatically.

يتم تحديث المستودع تلقائيًا **كل ساعة**.

* إضافة الإضافات الجديدة تلقائيًا.
* تحديث الإضافات الحالية تلقائيًا.
* استبعاد الإضافات المصنفة **(+18)** (والمختلطة في النسخة الصارمة) تلقائيًا.

---

# 📖 Original Source | المصدر الأصلي

Official Keiyoushi Extensions Repository:

https://github.com/keiyoushi/extensions

This project automatically generates filtered indexes from the official repository while keeping the original extension packages untouched.

يعتمد هذا المشروع على المزامنة مع مستودع **Keiyoushi** الرسمي، ثم إنشاء فهارس مفلترة تستبعد الإضافات المصنفة **(+18)** دون تعديل ملفات الإضافات الأصلية.

---

# ⚖️ Copyright

All extension packages, icons, names, metadata, and intellectual property belong to their respective owners.

This repository only provides automatically generated filtered indexes and **does not modify, rebuild, or redistribute** extension packages.

جميع ملفات الإضافات والأيقونات والأسماء والبيانات الوصفية وحقوق الملكية الفكرية تعود إلى أصحابها الأصليين.

يقتصر دور هذا المشروع على إنشاء فهارس مفلترة فقط، ولا يقوم بتعديل أو إعادة بناء أو إعادة توزيع ملفات الإضافات.

---

# ⚠️ Disclaimer | إخلاء المسؤولية

This project is **independent** and is **not affiliated with or endorsed by the Keiyoushi project**.

If you have any concerns regarding an extension, please contact its original maintainer or refer to the official repository.

هذا المشروع **مستقل**، ولا يتبع أو يمثل مشروع **Keiyoushi** الرسمي.

في حال وجود أي استفسارات أو ملاحظات تتعلق بأي إضافة، يُرجى التواصل مع المطور الأصلي أو الرجوع إلى المستودع الرسمي.
