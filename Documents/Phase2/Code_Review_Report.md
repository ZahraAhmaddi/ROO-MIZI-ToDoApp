# Code Review Report – Phase 2

**Project:** ROO MIZI – ToDo App  
**Review type:** Static code review  
**Review scope:** Application setup, data model, request handlers, HTML template, and client-side JavaScript  
**Review date:** 2026-12-04

## 1. Review Objective

The objective of this review was to inspect the implementation for correctness, security controls, maintainability, and consistency between the user interface and backend routes. The review was performed by examining the source code; it was not a full penetration test or a cross-browser usability test.

## 2. Files Reviewed

| File | Review focus |
|---|---|
| `app/__init__.py` | Flask configuration, database initialization, and CSRF protection |
| `app/models.py` | Task fields, constraints, and default values |
| `app/routes.py` | Input validation, task operations, status handling, and database error handling |
| `app/templates/index.html` | Form methods/actions and CSRF token inclusion |
| `app/static/js/main.js` | Client-side interactions and UI behavior |

## 3. Review Results

### 3.1 Application Configuration and Security

- CSRF protection is initialized globally through Flask-WTF.
- The application provides a generated fallback value for `SECRET_KEY` when the environment variable is not configured.
- **Observation – Low priority:** The fallback secret changes when the application process restarts. A session or CSRF token created before a restart may therefore become invalid. For a local classroom deployment, this is manageable; setting a stable `SECRET_KEY` through an environment variable is preferable when persistent sessions are required.
- The database URI can be configured through the `DATABASE_URL` environment variable.

### 3.2 Data Model

- The Task model defines a primary key, required title, optional description, status, and creation timestamp.
- Field lengths are aligned with the application validation limits: title up to 100 characters and description up to 2,000 characters.
- The default task status is `TODO`.
- No change was considered necessary in the reviewed model.

### 3.3 Backend Routes and Validation

- Task creation, editing, status updates, and deletion are handled through POST routes.
- The routes validate required title input and enforce the title and description length limits.
- Invalid or missing task identifiers are checked before modifying records.
- Database commit failures are handled with rollback logic.
- Status values are restricted to the supported values: `TODO`, `IN_PROGRESS`, and `DONE`.
- No critical defect was identified during source inspection.

### 3.4 HTML Template and Client-Side JavaScript

- The reviewed HTML forms use POST requests for state-changing operations.
- CSRF tokens are included in the forms.
- The form actions correspond to the backend task operations.
- The JavaScript file was inspected for the page's client-side interactions. No critical issue was identified through static inspection.

## 4. Recommendations and Follow-up

| Priority | Observation / recommendation | Action |
|---|---|---|
| Low | A generated fallback `SECRET_KEY` changes after each application restart. | Configure a stable secret through the `SECRET_KEY` environment variable if persistent sessions are needed. |
| Low | `db.create_all()` creates missing tables but does not update an existing database schema. | If the schema changes in future versions, introduce and manage a database migration strategy. |

These observations are improvement opportunities, not confirmed failures in the current classroom deployment.

## 5. Conclusion

No critical or high-priority issue requiring an immediate code change was identified in the reviewed files. The existing input validation, CSRF protection, task existence checks, and database rollback handling provide relevant safeguards for the current application scope.

The review was limited to source-code inspection. Runtime behavior, browser compatibility, and security against attacks beyond the inspected controls should be assessed through the project's automated and manual tests.

**Review outcome:** Accepted with low-priority recommendations.  
**Code changes required by this review:** None.

---

# گزارش بازبینی کد – فاز دوم

**پروژه:** برنامه مدیریت وظایف ROO MIZI  
**نوع بازبینی:** بازبینی ایستای کد (Static Code Review)  
**محدوده بازبینی:** راه‌اندازی برنامه، مدل داده، مدیریت درخواست‌ها، قالب HTML و JavaScript سمت کاربر  
**تاریخ بازبینی:** 2026-12-04

## ۱. هدف بازبینی

هدف این بازبینی، بررسی صحت پیاده‌سازی، کنترل‌های امنیتی، قابلیت نگه‌داری و هماهنگی رابط کاربری با مسیرهای سمت سرور بود. بازبینی از طریق بررسی کد منبع انجام شد و شامل آزمون نفوذ کامل یا آزمون کاربردپذیری در مرورگرهای مختلف نبود.

## ۲. فایل‌های بررسی‌شده

| فایل | محور بررسی |
|---|---|
| `app/__init__.py` | پیکربندی Flask، راه‌اندازی پایگاه داده و محافظت CSRF |
| `app/models.py` | فیلدهای وظیفه، محدودیت‌ها و مقادیر پیش‌فرض |
| `app/routes.py` | اعتبارسنجی ورودی، عملیات وظایف، مدیریت وضعیت و خطاهای پایگاه داده |
| `app/templates/index.html` | روش و مقصد فرم‌ها و وجود توکن CSRF |
| `app/static/js/main.js` | تعاملات سمت کاربر و رفتار رابط کاربری |

## ۳. نتایج بازبینی

### ۳.۱. پیکربندی برنامه و امنیت

- محافظت CSRF به‌صورت سراسری از طریق Flask-WTF فعال شده است.
- در صورت تنظیم نبودن متغیر محیطی `SECRET_KEY`، برنامه یک مقدار جایگزین تولید می‌کند.
- **نکته با اولویت پایین:** کلید جایگزین با هر بار راه‌اندازی مجدد برنامه تغییر می‌کند؛ بنابراین ممکن است نشست یا توکن CSRF ایجادشده پیش از راه‌اندازی مجدد نامعتبر شود. برای اجرای محلی در محیط کلاسی، مدیریت این موضوع امکان‌پذیر است؛ اما در صورت نیاز به حفظ نشست‌ها، بهتر است یک مقدار ثابت از طریق متغیر محیطی `SECRET_KEY` تنظیم شود.
- نشانی پایگاه داده از طریق متغیر محیطی `DATABASE_URL` قابل تنظیم است.

### ۳.۲. مدل داده

- مدل Task شامل کلید اصلی، عنوان اجباری، توضیحات اختیاری، وضعیت و زمان ایجاد است.
- حداکثر طول فیلدها با محدودیت‌های اعتبارسنجی برنامه هماهنگ است: عنوان حداکثر ۱۰۰ نویسه و توضیحات حداکثر ۲۰۰۰ نویسه.
- وضعیت پیش‌فرض هر وظیفه `TODO` است.
- در مدل بررسی‌شده، نیازی به تغییر تشخیص داده نشد.

### ۳.۳. مسیرهای سمت سرور و اعتبارسنجی

- ایجاد، ویرایش، تغییر وضعیت و حذف وظایف از طریق مسیرهای POST انجام می‌شوند.
- مسیرها اجباری بودن عنوان و محدودیت طول عنوان و توضیحات را بررسی می‌کنند.
- پیش از تغییر رکوردها، شناسه‌های نامعتبر یا شناسه‌های مربوط به وظایف ناموجود بررسی می‌شوند.
- در صورت شکست عملیات ثبت در پایگاه داده، منطق بازگردانی تغییرات (Rollback) اجرا می‌شود.
- مقادیر وضعیت به گزینه‌های پشتیبانی‌شده `TODO`، `IN_PROGRESS` و `DONE` محدود شده‌اند.
- در بررسی کد منبع، نقص بحرانی شناسایی نشد.

### ۳.۴. قالب HTML و JavaScript سمت کاربر

- فرم‌های HTML بررسی‌شده برای عملیات تغییردهنده داده از درخواست POST استفاده می‌کنند.
- توکن‌های CSRF در فرم‌ها قرار داده شده‌اند.
- مقصد فرم‌ها با عملیات متناظر در سمت سرور هماهنگ است.
- فایل JavaScript از نظر تعاملات سمت کاربر بررسی شد و در بررسی ایستا، مشکل بحرانی مشاهده نشد.

## ۴. پیشنهادها و اقدامات پیگیری

| اولویت | مشاهده یا پیشنهاد | اقدام |
|---|---|---|
| پایین | کلید جایگزین تولیدشده برای `SECRET_KEY` پس از هر بار راه‌اندازی مجدد تغییر می‌کند. | در صورت نیاز به حفظ نشست‌ها، یک کلید ثابت از طریق متغیر محیطی `SECRET_KEY` تنظیم شود. |
| پایین | دستور `db.create_all()` جدول‌های ایجادنشده را می‌سازد، اما ساختار جدول‌های موجود را به‌روزرسانی نمی‌کند. | در صورت تغییر ساختار پایگاه داده در نسخه‌های آینده، راهکار مهاجرت پایگاه داده در نظر گرفته شود. |

این موارد فرصت‌هایی برای بهبود هستند و به‌عنوان خطاهای تأییدشده در اجرای فعلی پروژه شناخته نمی‌شوند.

## ۵. جمع‌بندی

در فایل‌های بررسی‌شده، مشکل بحرانی یا با اولویت بالا که نیازمند تغییر فوری کد باشد شناسایی نشد. اعتبارسنجی ورودی، محافظت CSRF، بررسی وجود وظیفه و مدیریت بازگردانی تغییرات پایگاه داده، کنترل‌های مناسبی برای محدوده فعلی برنامه فراهم می‌کنند.

این بازبینی صرفاً به بررسی کد منبع محدود بوده است. رفتار زمان اجرا، سازگاری مرورگرها و مقاومت در برابر حملاتی فراتر از کنترل‌های بررسی‌شده باید از طریق آزمون‌های خودکار و دستی ارزیابی شوند.

**نتیجه بازبینی:** تأیید همراه با پیشنهادهای کم‌اولویت  
**تغییرات کد موردنیاز بر اساس این بازبینی:** هیچ‌کدام
