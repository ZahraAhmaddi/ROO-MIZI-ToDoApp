# Test Plan – Phase 2

**Project:** ROO MIZI – ToDo App  
**Document type:** Software Test Plan  
**Version:** 1.0  
**Date:** 2026-12-04

## 1. Purpose

This plan defines the objectives, scope, approach, environment, responsibilities, and completion criteria for testing the Phase 2 implementation of ROO MIZI.

The goal is to verify the task-management workflows, input validation, request protection, and database error handling. Testing is based on the implemented application and its automated test suite.

## 2. Test Objectives

- Verify that users can create, view, edit, update the status of, and delete tasks.
- Verify that invalid input is rejected and valid boundary values are accepted.
- Verify that unsupported status values and requests for nonexistent tasks are handled safely.
- Verify that state-changing requests are protected by CSRF validation.
- Verify that database changes are rolled back when a commit operation fails.
- Run the automated suite and record reproducible results.

## 3. Scope

### 3.1 In Scope

| Feature | What will be tested |
|---|---|
| Task creation | Valid and invalid titles/descriptions; default status |
| Task listing | Display of saved tasks grouped by TODO, IN_PROGRESS, and DONE |
| Task editing | Valid edits, invalid input, and nonexistent task IDs |
| Status update | Supported status values and invalid values |
| Task deletion | Successful deletion and nonexistent task IDs |
| Input validation | Empty/whitespace-only values, maximum lengths, and unsupported control characters |
| Security | CSRF validation on state-changing requests |
| Persistence and error handling | Data persistence and rollback after simulated commit failures |

### 3.2 Out of Scope

- Formal penetration testing or a complete security audit.
- Load, stress, and long-duration reliability testing.
- Formal accessibility or usability studies with representative users.
- Cross-browser compatibility testing across a broad browser matrix.
- Database migration testing; the current project uses `db.create_all()` and does not include a migration framework.

## 4. Test Types and Techniques

| Test type / technique | Purpose and application |
|---|---|
| Unit testing | Test field-validation behavior and other isolated logic. |
| Integration testing | Verify interactions between routes, models, and the database. |
| Functional testing | Verify create, list, edit, status-update, and delete workflows. |
| Negative testing | Submit missing, malformed, unsupported, or invalid data and verify safe handling. |
| Security testing | Verify CSRF rejection for a state-changing request without a valid token. |
| Persistence testing | Verify that committed changes remain available through the application/database. |
| Error-handling testing | Simulate commit failures and verify rollback behavior. |
| Equivalence Partitioning | Test representative valid and invalid input classes, such as non-empty versus empty titles. |
| Boundary Value Analysis | Test values at, below, and above field limits, including title length 100 and description length 2,000. |
| Regression testing | Re-run the suite after changes to ensure previously working behavior remains intact. |

At least two test cases should apply Equivalence Partitioning and at least two should apply Boundary Value Analysis. The test-case document records the selected technique for each applicable case.

## 5. Test Environment and Tools

| Item | Configuration |
|---|---|
| Application framework | Flask |
| Database layer | Flask-SQLAlchemy |
| Database | SQLite |
| CSRF protection | Flask-WTF |
| Test framework | Python `unittest` |
| Test client | Flask test client |
| Execution command | `python -m unittest discover -s test -v` |
| Source control | Git and GitHub |
| Application configuration | Test configuration overrides are supplied through the application factory where required. |

Tests should use an isolated test configuration/database so that test data does not alter a developer's normal local task database. Tests that simulate commit failures must verify rollback and clean up their test state.

## 6. Test Approach and Execution

1. Review the test environment and confirm dependencies are installed.
2. Run the full automated test suite using the command in Section 5.
3. Check that the test suite covers all in-scope features and the required input classes.
4. Record each test case's actual result and status in the Test Cases document.
5. For every failure, record reproducible steps, expected result, actual result, and severity in the Bug Report.
6. Fix confirmed defects and run the relevant test again.
7. Run the complete suite after fixes to perform regression testing.
8. Record totals, pass/fail counts, limitations, and unresolved issues in the Final Test Report.

## 7. Roles and Responsibilities

| Role | Responsibility |
|---|---|
| Developer / student | Implement features, prepare test cases, execute automated tests, investigate failures, fix defects, and maintain test evidence. |
| Reviewer / instructor | Review submitted deliverables and assess whether requirements and evidence are adequately addressed. |
| Test owner | Maintain the test plan and test records. For this project, this responsibility is assigned to the developer/student. |

## 8. Entry Criteria

Testing may begin when:

- The Phase 2 application code is available in the repository.
- Required Python dependencies are installed.
- The test suite and test configuration are available.
- The application can be initialized with the test configuration.
- The test cases and expected results are defined.

## 9. Exit and Success Criteria

Testing is considered complete when:

- All planned test cases have an actual result and a recorded status.
- All automated tests have been executed.
- There are no unresolved critical or high-severity defects within the tested scope.
- Confirmed defects have been documented and relevant fixes have been retested.
- The complete automated suite has been run after fixes.
- Test results and known limitations are documented in the Final Test Report.

**Pass-rate calculation:**

```text
Pass rate = (Passed test cases / Executed test cases) × 100
```

The target for the current automated suite is 100% passing tests. A passing test suite does not prove that the application is defect-free; it only indicates that the executed test cases passed.

## 10. Current Execution Status

At the time this plan was prepared, the latest recorded automated execution was:

- Tests executed: 28
- Passed: 28
- Failed: 0
- Recorded pass rate: 100%

This is a snapshot of the current test execution, not a substitute for recording individual actual results in the Test Cases document or preparing the Final Test Report.

## 11. Risks and Limitations

- Automated tests cannot fully represent real user behavior or all browser environments.
- Simulated database failures verify selected rollback paths, not every possible infrastructure failure.
- The test suite does not constitute a complete security audit.
- The current SQLite setup and `db.create_all()` approach do not verify schema migration scenarios.
- Manual UI, accessibility, and usability checks remain necessary for conclusions beyond the automated test scope.

---

# برنامه آزمون – فاز دوم

**پروژه:** برنامه مدیریت وظایف ROO MIZI  
**نوع سند:** برنامه آزمون نرم‌افزار  
**نسخه:** ۱.۰  
**تاریخ:** 2026-12-04

## ۱. هدف

این سند، اهداف، محدوده، رویکرد، محیط، مسئولیت‌ها و معیارهای تکمیل آزمون‌های نسخه فاز دوم برنامه ROO MIZI را مشخص می‌کند.

هدف اصلی، بررسی گردش‌کارهای مدیریت وظایف، اعتبارسنجی ورودی‌ها، محافظت درخواست‌ها و مدیریت خطاهای پایگاه داده است. آزمون‌ها بر اساس برنامه پیاده‌سازی‌شده و مجموعه آزمون خودکار پروژه انجام می‌شوند.

## ۲. اهداف آزمون

- اطمینان از امکان ایجاد، مشاهده، ویرایش، تغییر وضعیت و حذف وظایف.
- بررسی رد ورودی‌های نامعتبر و پذیرش مقادیر معتبر در مرز محدودیت‌ها.
- بررسی مدیریت ایمن وضعیت‌های پشتیبانی‌نشده و درخواست‌های مربوط به وظایف ناموجود.
- بررسی محافظت درخواست‌های تغییردهنده داده با اعتبارسنجی CSRF.
- اطمینان از بازگردانی تغییرات پایگاه داده در صورت شکست عملیات ثبت.
- اجرای مجموعه آزمون خودکار و ثبت نتایج قابل تکرار.

## ۳. محدوده آزمون

### ۳.۱. موارد داخل محدوده

| قابلیت | موارد مورد آزمون |
|---|---|
| ایجاد وظیفه | عنوان و توضیحات معتبر و نامعتبر؛ وضعیت پیش‌فرض |
| نمایش وظایف | نمایش وظایف ذخیره‌شده در گروه‌های TODO، IN_PROGRESS و DONE |
| ویرایش وظیفه | ویرایش معتبر، ورودی نامعتبر و شناسه وظیفه ناموجود |
| تغییر وضعیت | مقادیر وضعیت مجاز و مقادیر نامعتبر |
| حذف وظیفه | حذف موفق و شناسه وظیفه ناموجود |
| اعتبارسنجی ورودی | مقادیر خالی یا صرفاً شامل فاصله، حداکثر طول و نویسه‌های کنترلی پشتیبانی‌نشده |
| امنیت | اعتبارسنجی CSRF برای درخواست‌های تغییردهنده داده |
| ماندگاری داده و مدیریت خطا | ماندگاری تغییرات و بازگردانی تغییرات پس از شبیه‌سازی شکست عملیات ثبت |

### ۳.۲. موارد خارج از محدوده

- آزمون نفوذ رسمی یا ممیزی امنیتی کامل.
- آزمون بار، فشار و قابلیت اطمینان در بازه زمانی طولانی.
- مطالعات رسمی کاربردپذیری یا دسترس‌پذیری با کاربران نماینده.
- آزمون سازگاری گسترده میان مرورگرهای مختلف.
- آزمون مهاجرت پایگاه داده؛ نسخه فعلی از `db.create_all()` استفاده می‌کند و چارچوب مهاجرت ندارد.

## ۴. انواع آزمون و تکنیک‌ها

| نوع آزمون / تکنیک | هدف و نحوه استفاده |
|---|---|
| آزمون واحد (Unit Testing) | بررسی رفتار اعتبارسنجی فیلدها و منطق‌های مستقل. |
| آزمون یکپارچه‌سازی (Integration Testing) | بررسی تعامل میان مسیرها، مدل‌ها و پایگاه داده. |
| آزمون عملکردی (Functional Testing) | بررسی گردش‌کارهای ایجاد، نمایش، ویرایش، تغییر وضعیت و حذف. |
| آزمون منفی (Negative Testing) | ارسال داده‌های ناقص، نامعتبر یا پشتیبانی‌نشده و بررسی مدیریت ایمن آن‌ها. |
| آزمون امنیتی (Security Testing) | بررسی رد درخواست تغییردهنده داده در صورت نبود توکن CSRF معتبر. |
| آزمون ماندگاری داده (Persistence Testing) | بررسی باقی ماندن تغییرات ثبت‌شده در برنامه و پایگاه داده. |
| آزمون مدیریت خطا (Error-handling Testing) | شبیه‌سازی شکست عملیات ثبت و بررسی رفتار Rollback. |
| افراز هم‌ارزی (Equivalence Partitioning) | آزمون نمونه‌هایی از گروه‌های ورودی معتبر و نامعتبر؛ مانند عنوان غیرخالی در برابر عنوان خالی. |
| تحلیل مقادیر مرزی (Boundary Value Analysis) | آزمون مقادیر در حد، پایین‌تر و بالاتر از محدودیت فیلدها؛ از جمله طول عنوان ۱۰۰ و توضیحات ۲۰۰۰ نویسه. |
| آزمون رگرسیون (Regression Testing) | اجرای مجدد مجموعه آزمون پس از تغییرات برای اطمینان از حفظ رفتارهای قبلی. |

حداقل دو مورد آزمون باید از تکنیک افراز هم‌ارزی و حداقل دو مورد از تحلیل مقادیر مرزی استفاده کنند. تکنیک انتخاب‌شده برای هر مورد در سند Test Cases ثبت می‌شود.

## ۵. محیط و ابزارهای آزمون

| مورد | پیکربندی |
|---|---|
| چارچوب برنامه | Flask |
| لایه پایگاه داده | Flask-SQLAlchemy |
| پایگاه داده | SQLite |
| محافظت CSRF | Flask-WTF |
| چارچوب آزمون | `unittest` در Python |
| ابزار ارسال درخواست آزمایشی | Flask test client |
| دستور اجرای آزمون | `python -m unittest discover -s test -v` |
| کنترل نسخه | Git و GitHub |
| پیکربندی برنامه | در صورت نیاز، تنظیمات آزمایشی از طریق application factory اعمال می‌شوند. |

آزمون‌ها باید از پیکربندی یا پایگاه داده آزمایشی مجزا استفاده کنند تا داده‌های آزمون، پایگاه داده معمول توسعه‌دهنده را تغییر ندهند. آزمون‌هایی که شکست عملیات ثبت را شبیه‌سازی می‌کنند باید بازگردانی تغییرات و پاک‌سازی داده‌های آزمایشی را بررسی کنند.

## ۶. رویکرد و مراحل اجرا

۱. محیط آزمون بررسی و نصب بودن وابستگی‌ها تأیید شود.  
۲. کل مجموعه آزمون خودکار با دستور بخش ۵ اجرا شود.  
۳. پوشش تمام قابلیت‌های داخل محدوده و گروه‌های ورودی موردنیاز بررسی شود.  
۴. نتیجه واقعی و وضعیت هر مورد در سند Test Cases ثبت شود.  
۵. برای هر شکست، مراحل بازتولید، نتیجه مورد انتظار، نتیجه واقعی و شدت در Bug Report ثبت شود.  
۶. نقص‌های تأییدشده برطرف و آزمون مرتبط مجدداً اجرا شود.  
۷. پس از اصلاحات، کل مجموعه آزمون برای انجام آزمون رگرسیون اجرا شود.  
۸. تعداد کل آزمون‌ها، تعداد موفق و ناموفق، محدودیت‌ها و مشکلات حل‌نشده در Final Test Report ثبت شوند.

## ۷. نقش‌ها و مسئولیت‌ها

| نقش | مسئولیت |
|---|---|
| توسعه‌دهنده / دانشجو | پیاده‌سازی قابلیت‌ها، آماده‌سازی موارد آزمون، اجرای آزمون‌های خودکار، بررسی شکست‌ها، رفع نقص‌ها و نگه‌داری شواهد آزمون. |
| بازبین / استاد | بررسی مستندات تحویلی و ارزیابی کفایت پوشش نیازمندی‌ها و شواهد. |
| مسئول آزمون | نگه‌داری برنامه آزمون و سوابق آزمون؛ در این پروژه این مسئولیت بر عهده توسعه‌دهنده / دانشجو است. |

## ۸. معیارهای شروع آزمون

آزمون زمانی آغاز می‌شود که:

- کد فاز دوم در مخزن پروژه موجود باشد.
- وابستگی‌های موردنیاز Python نصب شده باشند.
- مجموعه آزمون و پیکربندی آزمایشی در دسترس باشند.
- برنامه با پیکربندی آزمایشی قابل راه‌اندازی باشد.
- موارد آزمون و نتایج مورد انتظار تعریف شده باشند.

## ۹. معیارهای پایان و موفقیت

آزمون زمانی تکمیل‌شده محسوب می‌شود که:

- برای تمام موارد آزمون برنامه‌ریزی‌شده، نتیجه واقعی و وضعیت ثبت شده باشد.
- تمام آزمون‌های خودکار اجرا شده باشند.
- هیچ نقص بحرانی یا با شدت بالا در محدوده آزموده‌شده حل‌نشده باقی نمانده باشد.
- نقص‌های تأییدشده مستند شده و اصلاحات مرتبط دوباره آزمون شده باشند.
- پس از اصلاحات، کل مجموعه آزمون خودکار اجرا شده باشد.
- نتایج آزمون و محدودیت‌های شناخته‌شده در Final Test Report ثبت شده باشند.

**فرمول محاسبه نرخ موفقیت:**

```text
نرخ موفقیت = (تعداد آزمون‌های موفق / تعداد آزمون‌های اجراشده) × ۱۰۰
```

هدف مجموعه آزمون خودکار فعلی، دستیابی به نرخ موفقیت ۱۰۰ درصد است. موفقیت همه آزمون‌ها اثبات نمی‌کند که نرم‌افزار فاقد نقص است؛ بلکه فقط نشان می‌دهد موارد آزمون اجراشده با موفقیت عبور کرده‌اند.

## ۱۰. وضعیت فعلی اجرای آزمون

در زمان تهیه این برنامه، آخرین نتیجه ثبت‌شده اجرای خودکار به شرح زیر بوده است:

- تعداد آزمون اجراشده: ۲۸
- تعداد موفق: ۲۸
- تعداد ناموفق: ۰
- نرخ موفقیت ثبت‌شده: ۱۰۰٪

این اطلاعات صرفاً تصویری از وضعیت فعلی اجرای آزمون‌هاست و جایگزین ثبت نتیجه واقعی هر مورد در سند Test Cases یا تهیه گزارش نهایی آزمون نیست.

## ۱۱. ریسک‌ها و محدودیت‌ها

- آزمون‌های خودکار نمی‌توانند تمام رفتارهای واقعی کاربران یا همه محیط‌های مرورگر را بازنمایی کنند.
- شکست‌های شبیه‌سازی‌شده پایگاه داده فقط مسیرهای مشخصی از Rollback را بررسی می‌کنند، نه تمام خطاهای احتمالی زیرساخت را.
- مجموعه آزمون، ممیزی امنیتی کامل محسوب نمی‌شود.
- پیکربندی فعلی SQLite و روش `db.create_all()` سناریوهای مهاجرت ساختار پایگاه داده را بررسی نمی‌کند.
- برای نتیجه‌گیری درباره کاربردپذیری و دسترس‌پذیری، بررسی دستی رابط کاربری همچنان ضروری است.
