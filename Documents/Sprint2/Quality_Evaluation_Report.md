# Software Quality Evaluation Report – Phase 2

**Project:** ROO MIZI – ToDo App  
**Evaluation date:** 2026-12-04  
**Standard:** ISO/IEC 25010:2023  
**Evaluation basis:** Source-code inspection and automated test execution

## 1. Objective and Scope

This report evaluates selected software product quality characteristics of ROO MIZI using the ISO/IEC 25010:2023 product quality model.

The evaluation focuses on four characteristics relevant to the application's scope:
- Functional Suitability
- Reliability
- Security
- Interaction Capability
- Maintainability

The evaluation is based on the implemented application and the available automated test results. It is not a formal certification or a complete usability, penetration, or performance assessment.

## 2. Evaluation Method

The following evidence was considered:
- Inspection of application configuration, data model, backend routes, HTML template, and client-side JavaScript.
- Execution of the automated test suite using:

```bash
python -m unittest discover -s test -v
```

- Review of test coverage for task creation, listing, editing, status changes, deletion, input validation, CSRF protection, and database rollback behavior.

**Recorded automated test result:** 28 tests executed; 28 passed; 0 failed.

## 3. Quality Characteristics

### 3.1 Functional Suitability

**Purpose:** Determine whether the application provides the functions needed to manage tasks correctly.

| Aspect | Evidence and evaluation |
|---|---|
| Functional completeness | The application supports creating, listing, editing, changing the status of, and deleting tasks. |
| Functional correctness | Automated tests cover the main task operations and validation rules. The recorded test run passed all 28 tests. |
| Functional appropriateness | Tasks are displayed according to their status, supporting the application's task-management purpose. |

**Assessment:** Satisfactory for the implemented scope. The main task-management operations are present and covered by automated tests.

### 3.2 Reliability

**Purpose:** Evaluate whether the application maintains correct behavior when operations encounter failures.

| Aspect | Evidence and evaluation |
|---|---|
| Fault tolerance | Database commit failure scenarios are simulated for create, edit, delete, and status-update operations. |
| Recoverability | The routes use database rollback handling when a commit fails. The corresponding automated tests passed. |
| Maturity | The complete recorded test suite passed, but this alone does not establish reliability under prolonged or high-load use. |

**Assessment:** Satisfactory for the tested failure scenarios. Long-running operation, load behavior, and recovery from real database or process failures were not evaluated.

### 3.3 Security

**Purpose:** Evaluate safeguards relevant to unauthorized or invalid task-changing requests.

| Aspect | Evidence and evaluation |
|---|---|
| Input validation | Backend validation checks required titles, maximum lengths, and invalid control characters. |
| CSRF protection | Flask-WTF CSRF protection is initialized globally, and the reviewed HTML forms include CSRF tokens. |
| Request validation | Routes check task existence and restrict status values to supported values. |
| Security testing | Automated tests include a request attempting to edit a task without a CSRF token; the test passed. |

**Assessment:** Basic safeguards are implemented and relevant automated checks pass. No full penetration test, dependency vulnerability assessment, or broader security audit was performed.

### 3.4 Interaction Capability

**Purpose:** Consider whether users can interact with the application and understand its task-management functions.

| Aspect | Evidence and evaluation |
|---|---|
| Operability | The interface provides task forms and controls corresponding to the available backend operations. |
| User interaction | The template and JavaScript were inspected for form wiring and client-side interactions. No critical issue was identified through static inspection. |
| User experience validation | No formal usability study, accessibility audit, or representative-user test was conducted as part of this evaluation. |

**Assessment:** The implementation provides the expected interaction mechanisms, but the available evidence is insufficient for a strong usability or accessibility conclusion.

### 3.5 Maintainability

**Purpose:** Evaluate how easily the software can be understood, tested, and modified.

| Aspect | Evidence and evaluation |
|---|---|
| Modularity | Application responsibilities are separated across configuration, data models, request routes, templates, and static assets. |
| Analyzability | The separation of backend routes and data models makes the main application responsibilities easier to locate and inspect. |
| Modifiability | Changes to task data definitions and request handling can generally be made in their respective modules rather than in one monolithic file. |
| Testability | The project has an automated test suite with 28 passing tests, providing a repeatable way to check behavior after changes. |

**Assessment:** Satisfactory at the current project scale. The modular structure and automated tests support maintenance, although no formal maintainability metrics, complexity analysis, or change-effort study was performed.

## 4. Summary of Results

| Quality characteristic | Result | Evidence strength |
|---|---|---|
| Functional Suitability | Satisfactory | Automated tests and source inspection |
| Reliability | Satisfactory within tested scenarios | Rollback tests and source inspection |
| Security | Basic safeguards present | Source inspection and CSRF test |
| Interaction Capability | Partially evaluated | Static UI inspection; no usability study |
| Maintainability | Satisfactory for the current project scale | Modular source structure and automated tests |

## 5. Limitations and Improvement Opportunities

1. Conduct manual usability testing with representative users.
2. Perform an accessibility review, including keyboard navigation and form feedback.
3. Add broader security testing, including dependency checks and tests for unauthorized or malformed requests.
4. Evaluate behavior under higher task volumes and repeated use.
5. Consider a stable environment-provided `SECRET_KEY` for deployments where sessions must remain valid across application restarts.
6. If the database schema changes in future versions, use a migration mechanism; `db.create_all()` does not modify existing table schemas.
7. Keep modules focused and add or update automated tests whenever application behavior changes; consider complexity and maintainability checks as the project grows.

## 6. Conclusion

Based on the available evidence, ROO MIZI demonstrates satisfactory functional suitability and reliability within the scenarios covered by its automated tests. Basic security controls are implemented and partially verified. Interaction capability is present at the implementation level, but requires manual usability and accessibility evaluation for a more complete conclusion. Maintainability is satisfactory for the current project scale because responsibilities are separated into modules and automated tests support regression checking; this assessment is not based on formal maintainability metrics.

The recorded automated test execution achieved **28/28 passing tests (100%)**. This result represents the pass rate of the current test suite, not a guarantee of defect-free software or a complete measure of product quality.

---

# گزارش ارزیابی کیفیت نرم‌افزار – فاز دوم

**پروژه:** برنامه مدیریت وظایف ROO MIZI  
**تاریخ ارزیابی:** 2026-12-04  
**استاندارد:** ISO/IEC 25010:2023  
**مبنای ارزیابی:** بررسی کد منبع و اجرای آزمون‌های خودکار

## ۱. هدف و محدوده

این گزارش، ویژگی‌های منتخب کیفیت محصول نرم‌افزاری ROO MIZI را بر اساس مدل کیفیت محصول استاندارد ISO/IEC 25010:2023 ارزیابی می‌کند.

ارزیابی بر چهار ویژگی متناسب با محدوده برنامه تمرکز دارد:

- تناسب عملکردی (Functional Suitability)
- قابلیت اطمینان (Reliability)
- امنیت (Security)
- قابلیت تعامل (Interaction Capability)
- نگهداشت‌پذیری (Maintainability)

این ارزیابی بر اساس پیاده‌سازی موجود و نتایج آزمون‌های خودکار در دسترس انجام شده است. این گزارش گواهی رسمی کیفیت محسوب نمی‌شود و جایگزین ارزیابی کامل کاربردپذیری، آزمون نفوذ یا سنجش عملکرد نیست.

## ۲. روش ارزیابی

شواهد زیر در ارزیابی در نظر گرفته شدند:

- بررسی پیکربندی برنامه، مدل داده، مسیرهای سمت سرور، قالب HTML و JavaScript سمت کاربر.
- اجرای مجموعه آزمون‌های خودکار با دستور زیر:

```bash
python -m unittest discover -s test -v
```

- بررسی پوشش آزمون‌ها برای ایجاد، نمایش، ویرایش، تغییر وضعیت و حذف وظایف، اعتبارسنجی ورودی، محافظت CSRF و رفتار بازگردانی تغییرات پایگاه داده.

**نتیجه ثبت‌شده آزمون‌های خودکار:** ۲۸ آزمون اجرا شد؛ هر ۲۸ آزمون موفق بودند و هیچ آزمونی شکست نخورد.

## ۳. ویژگی‌های کیفیت

### ۳.۱. تناسب عملکردی (Functional Suitability)

**هدف:** بررسی اینکه آیا برنامه قابلیت‌های موردنیاز برای مدیریت صحیح وظایف را ارائه می‌دهد یا خیر.

| جنبه | شواهد و ارزیابی |
|---|---|
| کامل بودن عملکردی | برنامه از ایجاد، نمایش، ویرایش، تغییر وضعیت و حذف وظایف پشتیبانی می‌کند. |
| صحت عملکردی | آزمون‌های خودکار، عملیات اصلی وظایف و قواعد اعتبارسنجی را پوشش می‌دهند. در اجرای ثبت‌شده، هر ۲۸ آزمون موفق بودند. |
| مناسب بودن عملکردی | وظایف بر اساس وضعیتشان نمایش داده می‌شوند و این موضوع از هدف اصلی برنامه، یعنی مدیریت وظایف، پشتیبانی می‌کند. |

**ارزیابی:** برای محدوده پیاده‌سازی‌شده رضایت‌بخش است. عملیات اصلی مدیریت وظایف پیاده‌سازی شده‌اند و آزمون‌های خودکار آن‌ها را پوشش می‌دهند.

### ۳.۲. قابلیت اطمینان (Reliability)

**هدف:** ارزیابی توانایی برنامه در حفظ رفتار صحیح هنگام مواجهه عملیات با خطا.

| جنبه | شواهد و ارزیابی |
|---|---|
| تحمل‌پذیری خطا | سناریوهای شکست عملیات ثبت در پایگاه داده برای ایجاد، ویرایش، حذف و تغییر وضعیت شبیه‌سازی شده‌اند. |
| بازیابی‌پذیری | در صورت شکست عملیات ثبت، مسیرهای برنامه از سازوکار بازگردانی تغییرات پایگاه داده استفاده می‌کنند. آزمون‌های مربوطه موفق بوده‌اند. |
| بلوغ | تمام آزمون‌های ثبت‌شده موفق بوده‌اند؛ بااین‌حال، این نتیجه به‌تنهایی قابلیت اطمینان در استفاده طولانی‌مدت یا بار کاری بالا را اثبات نمی‌کند. |

**ارزیابی:** در سناریوهای خطای آزموده‌شده رضایت‌بخش است. عملکرد طولانی‌مدت، رفتار تحت بار و بازیابی از خطاهای واقعی پایگاه داده یا فرایند برنامه ارزیابی نشده‌اند.

### ۳.۳. امنیت (Security)

**هدف:** ارزیابی کنترل‌های مرتبط با جلوگیری از درخواست‌های غیرمجاز یا نامعتبر برای تغییر وظایف.

| جنبه | شواهد و ارزیابی |
|---|---|
| اعتبارسنجی ورودی | اعتبارسنجی سمت سرور، اجباری بودن عنوان، حداکثر طول فیلدها و نویسه‌های کنترلی نامعتبر را بررسی می‌کند. |
| محافظت CSRF | محافظت Flask-WTF به‌صورت سراسری فعال شده و فرم‌های HTML بررسی‌شده دارای توکن CSRF هستند. |
| اعتبارسنجی درخواست | مسیرها وجود وظیفه را بررسی می‌کنند و مقادیر وضعیت را به گزینه‌های پشتیبانی‌شده محدود می‌سازند. |
| آزمون امنیتی | آزمون‌های خودکار شامل تلاش برای ویرایش وظیفه بدون توکن CSRF هستند؛ این آزمون موفق بوده است. |

**ارزیابی:** کنترل‌های امنیتی پایه پیاده‌سازی شده‌اند و بررسی‌های خودکار مرتبط موفق بوده‌اند. آزمون نفوذ کامل، ارزیابی آسیب‌پذیری وابستگی‌ها یا ممیزی امنیتی گسترده انجام نشده است.

### ۳.۴. قابلیت تعامل (Interaction Capability)

**هدف:** بررسی امکان تعامل کاربران با برنامه و درک قابلیت‌های مدیریت وظایف.

| جنبه | شواهد و ارزیابی |
|---|---|
| قابلیت بهره‌برداری | رابط کاربری، فرم‌ها و کنترل‌هایی متناسب با عملیات موجود در سمت سرور ارائه می‌دهد. |
| تعامل کاربر | قالب HTML و فایل JavaScript از نظر اتصال فرم‌ها و تعاملات سمت کاربر بررسی شدند. در بررسی ایستا مشکل بحرانی مشاهده نشد. |
| ارزیابی تجربه کاربری | در این ارزیابی، مطالعه رسمی کاربردپذیری، ممیزی دسترس‌پذیری یا آزمون با کاربران نماینده انجام نشده است. |

**ارزیابی:** سازوکارهای مورد انتظار برای تعامل در پیاده‌سازی وجود دارند؛ اما شواهد موجود برای نتیجه‌گیری قطعی درباره کاربردپذیری یا دسترس‌پذیری کافی نیستند.

### ۳.۵. نگهداشت‌پذیری (Maintainability)

**هدف:** ارزیابی میزان سهولت درک، آزمون و اعمال تغییرات در نرم‌افزار.

| جنبه | شواهد و ارزیابی |
|---|---|
| ماژولار بودن | مسئولیت‌های برنامه میان فایل‌های پیکربندی، مدل‌های داده، مسیرهای درخواست، قالب‌ها و فایل‌های ایستا تفکیک شده‌اند. |
| تحلیل‌پذیری | جداسازی مسیرهای سمت سرور از مدل‌های داده، یافتن و بررسی مسئولیت‌های اصلی برنامه را آسان‌تر می‌کند. |
| تغییرپذیری | تغییر در تعریف داده‌های وظیفه و منطق پردازش درخواست‌ها معمولاً در ماژول‌های مربوط به همان بخش انجام می‌شود، نه در یک فایل یکپارچه و بزرگ. |
| آزمون‌پذیری | پروژه دارای مجموعه آزمون خودکار با ۲۸ آزمون موفق است که امکان بررسی تکرارپذیر رفتار برنامه پس از تغییرات را فراهم می‌کند. |

**ارزیابی:** در مقیاس فعلی پروژه رضایت‌بخش است. ساختار ماژولار و آزمون‌های خودکار از نگهداشت برنامه پشتیبانی می‌کنند؛ بااین‌حال، سنجه‌های رسمی نگهداشت‌پذیری، تحلیل پیچیدگی یا بررسی زمان و تلاش لازم برای اعمال تغییرات انجام نشده است.

## ۴. خلاصه نتایج

| ویژگی کیفیت | نتیجه | میزان اتکاپذیری شواهد |
|---|---|---|
| تناسب عملکردی | رضایت‌بخش | آزمون‌های خودکار و بررسی کد منبع |
| قابلیت اطمینان | رضایت‌بخش در سناریوهای آزموده‌شده | آزمون‌های Rollback و بررسی کد منبع |
| امنیت | کنترل‌های پایه پیاده‌سازی شده‌اند | بررسی کد منبع و آزمون CSRF |
| قابلیت تعامل | ارزیابی‌شده به‌صورت محدود | بررسی ایستای رابط کاربری؛ بدون مطالعه کاربردپذیری |
| نگهداشت‌پذیری | رضایت‌بخش در مقیاس فعلی پروژه | ساختار ماژولار کد و آزمون‌های خودکار |

## ۵. محدودیت‌ها و فرصت‌های بهبود

۱. آزمون دستی کاربردپذیری با کاربران نماینده انجام شود.  
۲. دسترس‌پذیری، از جمله پیمایش با صفحه‌کلید و بازخورد فرم‌ها، بررسی شود.  
۳. آزمون‌های امنیتی گسترده‌تری شامل بررسی وابستگی‌ها و درخواست‌های غیرمجاز یا نامعتبر اضافه شوند.  
۴. رفتار برنامه در حجم بالاتر وظایف و استفاده مکرر ارزیابی شود.  
۵. در محیط‌هایی که نشست‌ها باید پس از راه‌اندازی مجدد برنامه معتبر بمانند، استفاده از `SECRET_KEY` ثابت و تنظیم‌شده از طریق متغیر محیطی در نظر گرفته شود.  
۶. در صورت تغییر ساختار پایگاه داده در نسخه‌های آینده، از سازوکار مهاجرت استفاده شود؛ زیرا `db.create_all()` ساختار جدول‌های موجود را تغییر نمی‌دهد.  
۷. ماژول‌ها تا حد امکان مسئولیت مشخص و متمرکز داشته باشند و با هر تغییر در رفتار برنامه، آزمون‌های خودکار مرتبط نیز اضافه یا به‌روزرسانی شوند؛ با بزرگ‌تر شدن پروژه، بررسی پیچیدگی و نگهداشت‌پذیری نیز در نظر گرفته شود.

## ۶. نتیجه‌گیری

بر اساس شواهد موجود، برنامه ROO MIZI در تناسب عملکردی و قابلیت اطمینان، در محدوده سناریوهای پوشش‌داده‌شده توسط آزمون‌های خودکار، عملکرد رضایت‌بخشی دارد. کنترل‌های امنیتی پایه پیاده‌سازی شده‌اند و بخشی از آن‌ها با آزمون بررسی شده‌اند. قابلیت تعامل در سطح پیاده‌سازی وجود دارد، اما برای نتیجه‌گیری کامل‌تر به ارزیابی دستی کاربردپذیری و دسترس‌پذیری نیاز است. نگهداشت‌پذیری در مقیاس فعلی پروژه رضایت‌بخش ارزیابی می‌شود؛ زیرا مسئولیت‌ها در ماژول‌های جداگانه قرار گرفته‌اند و آزمون‌های خودکار امکان بررسی رگرسیون را فراهم می‌کنند. این ارزیابی بر پایه سنجه‌های رسمی نگهداشت‌پذیری انجام نشده است.

در اجرای ثبت‌شده، **۲۸ آزمون از ۲۸ آزمون موفق بوده‌اند (۱۰۰٪)**. این عدد فقط نرخ موفقیت مجموعه آزمون فعلی را نشان می‌دهد و تضمینی برای نبود نقص در نرم‌افزار یا سنجه‌ای کامل از کیفیت محصول نیست.
