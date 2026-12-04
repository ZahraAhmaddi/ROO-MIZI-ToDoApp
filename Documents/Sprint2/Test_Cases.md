# Phase 2 – Test Cases

## 1. Test Case Register (English)

**Execution environment:** Flask test client, SQLite in-memory database (except the persistence test, which uses a temporary file-based SQLite database).  
**Execution command:** `python -m unittest discover -s test -v`  
**Execution result:** 28 tests passed; 0 failed. The Actual Result and Status below reflect the automated test suite executed on the Phase 2 branch and merged into `main`.

| ID | Test case / Feature | Technique | Preconditions / Input | Steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| TC-01 | Create task with valid Unicode title and multiline description / Create | Equivalence Partitioning – valid input | App running; title contains visible Unicode characters; description contains newline/tab | POST valid data to `/add-task`; inspect response and database | Task is created; title is trimmed; description is stored | Success message returned; stored title and description match expected values | PASS |
| TC-02 | Reject empty, whitespace-only, invisible, or multiline title / Create validation | Equivalence Partitioning – invalid input | Empty/whitespace, zero-width-only, and newline-containing titles | Submit each invalid title; inspect response and database | Each invalid title is rejected; no task is created | Expected validation messages returned; task count remains zero | PASS |
| TC-03 | Enforce title length boundary / Create validation | Boundary Value Analysis | Title lengths: 100 and 101 characters | Submit each title length | 100 characters accepted; 101 characters rejected | 100-character title accepted; 101-character title rejected | PASS |
| TC-04 | Enforce description length boundary / Create validation | Boundary Value Analysis | Description lengths: 2,000 and 2,001 characters | Submit a valid task for each length | 2,000 characters accepted; 2,001 characters rejected | Boundary-length task created; over-limit description rejected | PASS |
| TC-05 | Reject invisible description / Create validation | Equivalence Partitioning – invalid input | Description contains only invisible characters | Submit task with valid title and invisible description | Request rejected; no task created | Validation message returned; task count remains zero | PASS |
| TC-06 | Display empty board and status columns / Read | Equivalence Partitioning – empty-state input | Empty database | Send GET request to `/` | Home page returns 200 and displays To Do, In Progress, Completed, and empty-state message | All expected page elements found; HTTP 200 | PASS |
| TC-07 | Display tasks in their status columns / Read | Equivalence Partitioning – valid records | One task each in TODO, IN_PROGRESS, DONE | Insert tasks; request home page | All task titles appear on the board | All three task titles appear; HTTP 200 | PASS |
| TC-08 | Update task title and description / Edit | Equivalence Partitioning – valid input | Existing task with original values | POST updated values to `/edit-task/{id}`; inspect database | Task is updated and success message displayed | Updated values stored; success message returned | PASS |
| TC-09 | Reject invalid edit without modifying existing task / Edit validation | Equivalence Partitioning – invalid input | Existing task; edited description contains unsupported control character | Submit invalid edit; reload task from database | Validation error shown; original task values remain unchanged | Validation error returned; original title and description preserved | PASS |
| TC-10 | Handle edit for unknown task ID / Edit | Equivalence Partitioning – invalid identifier | No task with ID 9999 | POST to `/edit-task/9999` | Not-found message; database remains unchanged | Not-found message returned; task count remains zero | PASS |
| TC-11 | Accept each supported task status / Status update | Equivalence Partitioning – valid values | Existing task; statuses TODO, IN_PROGRESS, DONE | Submit each supported status to `/update-status/{id}` | Each supported status is saved | All three statuses accepted and persisted | PASS |
| TC-12 | Reject unsupported task status / Status validation | Equivalence Partitioning – invalid value | Existing task in TODO; submitted status ARCHIVED | Submit unsupported status; inspect task | Invalid-status message; original status remains TODO | Invalid-status message returned; status remains TODO | PASS |
| TC-13 | Delete an existing task / Delete | Equivalence Partitioning – valid identifier | Existing task | POST to `/delete-task/{id}`; query database | Success message; task removed | Success message returned; task no longer exists | PASS |
| TC-14 | Handle deletion of unknown task ID / Delete | Equivalence Partitioning – invalid identifier | No task with ID 9999 | POST to `/delete-task/9999` | Not-found message; database unchanged | Not-found message returned; task count remains zero | PASS |
| TC-15 | Preserve task data after application restart / Persistence | State transition / persistence check | Temporary file-based SQLite database | Create task with first app instance; dispose it; create second app instance against same database; request board and query task | Task title, description, and status remain available after restart | Task remained visible and stored values/status matched | PASS |
| TC-16 | Reject POST without CSRF token / Security | Negative security test | CSRF enabled; no token supplied | POST to `/add-task` without token | HTTP 400; no task created | HTTP 400 returned; database remained empty | PASS |
| TC-17 | Accept POST with valid CSRF token / Security | Positive security test | CSRF enabled; token obtained from GET home page | Extract token; POST valid task with token | Request accepted and task created | HTTP 302 returned; task was stored | PASS |
| TC-18 | Reject edit without CSRF token / Security | Negative security test | Existing task; CSRF enabled; no token supplied | POST to `/edit-task/{id}` without token | HTTP 400; existing task remains unchanged | HTTP 400 returned; original task values preserved | PASS |
| TC-19 | Render CSRF token in all POST forms / Security | Security coverage check | Board contains tasks in all three statuses | GET home page; count rendered CSRF token fields | Every POST form includes a CSRF token | 13 CSRF token fields found, as expected by the test | PASS |
| TC-20 | Roll back failed task creation / Reliability | Fault injection / rollback | Commit operation mocked to raise RuntimeError | POST valid task while commit is forced to fail | Error message; no task persisted | Failure message returned; task count remains zero | PASS |
| TC-21 | Roll back failed task edit / Reliability | Fault injection / rollback | Existing task; commit operation mocked to fail | Submit changed values while commit is forced to fail | Error message; original values preserved | Failure message returned; original values preserved | PASS |
| TC-22 | Roll back failed task deletion / Reliability | Fault injection / rollback | Existing task; commit operation mocked to fail | Delete task while commit is forced to fail | Error message; task remains in database | Failure message returned; task still exists | PASS |
| TC-23 | Roll back failed status update / Reliability | Fault injection / rollback | Existing task in TODO; commit operation mocked to fail | Submit IN_PROGRESS while commit is forced to fail | Error message; status remains TODO | Failure message returned; status remains TODO | PASS |
| TC-24 | Display newest tasks first / Read | Ordering assertion | Two tasks with distinct creation timestamps | Insert older and newer tasks; request home page | Newer task appears before older task | Newer task appeared first in response | PASS |

## 2. Coverage Summary

- **Total test cases documented:** 24
- **Passed:** 24
- **Failed:** 0
- **Automated suite result:** 28 tests passed, 0 failed
- **Techniques used:** Equivalence Partitioning, Boundary Value Analysis, positive/negative testing, persistence testing, security testing, and fault injection for rollback.
- **Note:** The 24 rows above are scenario-level test cases. Some automated test methods exercise multiple data variants (for example, all supported statuses and multiple invalid title inputs), which explains why the automated test count is higher than the number of documented scenarios.

## 3. Notes and Limitations

1. Rollback cases deliberately simulate database commit failures through mocking. They verify application rollback handling; they are not tests of a real database outage.
2. The persistence test uses a temporary file-based SQLite database and two application instances to simulate restart behavior.
3. The test configuration disables CSRF for most functional tests; CSRF behavior is separately tested with protection enabled.
4. The documented results represent the automated test run available for this phase. They do not imply performance, load, or production-environment testing.

---

## نسخه فارسی

### ۱. فهرست موارد آزمون

**محیط اجرا:** Flask Test Client و پایگاه داده SQLite حافظه‌ای؛ به‌جز آزمون ماندگاری داده که از فایل موقت SQLite استفاده می‌کند.  
**دستور اجرا:** `python -m unittest discover -s test -v`  
**نتیجه اجرای مجموعه خودکار:** ۲۸ آزمون موفق و صفر آزمون ناموفق. نتایج ثبت‌شده در جدول بر اساس تست‌های خودکار اجراشده در شاخه Phase 2 است که با شاخه `main` ادغام شده‌اند.

| شناسه | مورد آزمون / قابلیت | تکنیک | پیش‌شرط / ورودی | مراحل اجرا | نتیجه مورد انتظار | نتیجه واقعی | وضعیت |
|---|---|---|---|---|---|---|---|
| TC-01 | ایجاد وظیفه با عنوان یونیکد معتبر و توضیحات چندخطی / ایجاد | تقسیم‌بندی هم‌ارزی – ورودی معتبر | عنوان دارای نویسه قابل مشاهده و توضیحات دارای خط جدید یا Tab | ارسال POST به `/add-task` و بررسی پاسخ و پایگاه داده | وظیفه ایجاد شود؛ فاصله ابتدا و انتهای عنوان حذف شود و توضیحات ذخیره شوند | پیام موفقیت دریافت شد و مقادیر ذخیره‌شده صحیح بودند | موفق |
| TC-02 | رد عنوان خالی، فقط شامل فاصله، نامرئی یا چندخطی / اعتبارسنجی ایجاد | تقسیم‌بندی هم‌ارزی – ورودی نامعتبر | عنوان خالی/فاصله، فقط نویسه نامرئی یا دارای خط جدید | ارسال هر ورودی و بررسی پاسخ و پایگاه داده | همه ورودی‌های نامعتبر رد شوند و وظیفه‌ای ایجاد نشود | پیام‌های اعتبارسنجی نمایش داده شد و تعداد وظایف صفر ماند | موفق |
| TC-03 | بررسی مرز طول عنوان | تحلیل مقادیر مرزی | عنوان‌های ۱۰۰ و ۱۰۱ کاراکتری | ارسال هر دو مقدار | طول ۱۰۰ پذیرفته و طول ۱۰۱ رد شود | عنوان ۱۰۰ کاراکتری پذیرفته و عنوان ۱۰۱ کاراکتری رد شد | موفق |
| TC-04 | بررسی مرز طول توضیحات | تحلیل مقادیر مرزی | توضیحات ۲۰۰۰ و ۲۰۰۱ کاراکتری | ارسال وظیفه با هر طول | طول ۲۰۰۰ پذیرفته و طول ۲۰۰۱ رد شود | مقدار مرزی پذیرفته و مقدار بیش از حد رد شد | موفق |
| TC-05 | رد توضیحات نامرئی / اعتبارسنجی ایجاد | تقسیم‌بندی هم‌ارزی – ورودی نامعتبر | توضیحات فقط شامل نویسه‌های نامرئی | ارسال عنوان معتبر همراه توضیحات نامرئی | درخواست رد شود و وظیفه ایجاد نشود | پیام خطای اعتبارسنجی نمایش داده شد و تعداد وظایف صفر ماند | موفق |
| TC-06 | نمایش برد خالی و ستون‌های وضعیت / مشاهده | تقسیم‌بندی هم‌ارزی – حالت خالی | پایگاه داده بدون وظیفه | ارسال GET به صفحه اصلی | پاسخ ۲۰۰ و نمایش ستون‌ها و پیام خالی بودن برد | همه عناصر مورد انتظار نمایش داده شدند؛ پاسخ ۲۰۰ بود | موفق |
| TC-07 | نمایش وظایف در ستون وضعیت مربوطه / مشاهده | تقسیم‌بندی هم‌ارزی – داده معتبر | یک وظیفه در هر وضعیت TODO، IN_PROGRESS و DONE | درج وظایف و درخواست صفحه اصلی | عنوان هر سه وظیفه روی برد دیده شود | هر سه عنوان در پاسخ صفحه وجود داشتند | موفق |
| TC-08 | ویرایش عنوان و توضیحات وظیفه / ویرایش | تقسیم‌بندی هم‌ارزی – ورودی معتبر | یک وظیفه موجود با مقادیر اولیه | ارسال مقادیر جدید به `/edit-task/{id}` و بررسی پایگاه داده | وظیفه به‌روزرسانی و پیام موفقیت نمایش داده شود | مقادیر جدید ذخیره و پیام موفقیت دریافت شد | موفق |
| TC-09 | رد ویرایش نامعتبر بدون تغییر وظیفه / اعتبارسنجی ویرایش | تقسیم‌بندی هم‌ارزی – ورودی نامعتبر | وظیفه موجود؛ توضیحات جدید دارای نویسه کنترلی غیرمجاز | ارسال ویرایش نامعتبر و خواندن مجدد وظیفه | خطای اعتبارسنجی؛ مقادیر قبلی حفظ شوند | خطا نمایش داده شد و مقادیر قبلی تغییر نکردند | موفق |
| TC-10 | مدیریت شناسه ناموجود هنگام ویرایش | تقسیم‌بندی هم‌ارزی – شناسه نامعتبر | وظیفه‌ای با شناسه ۹۹۹۹ وجود ندارد | ارسال POST به مسیر ویرایش شناسه ۹۹۹۹ | پیام یافت نشدن وظیفه و عدم تغییر پایگاه داده | پیام مورد انتظار نمایش داده شد و تعداد وظایف صفر ماند | موفق |
| TC-11 | پذیرش تمام وضعیت‌های مجاز / تغییر وضعیت | تقسیم‌بندی هم‌ارزی – مقادیر معتبر | وظیفه موجود؛ وضعیت‌های TODO، IN_PROGRESS و DONE | ارسال هر وضعیت به مسیر تغییر وضعیت | هر سه وضعیت ذخیره شوند | هر سه وضعیت پذیرفته و ذخیره شدند | موفق |
| TC-12 | رد وضعیت غیرمجاز / اعتبارسنجی وضعیت | تقسیم‌بندی هم‌ارزی – مقدار نامعتبر | وظیفه با وضعیت TODO؛ مقدار ارسالی ARCHIVED | ارسال وضعیت غیرمجاز و بررسی وظیفه | پیام خطا و حفظ وضعیت TODO | پیام خطا دریافت شد و وضعیت TODO باقی ماند | موفق |
| TC-13 | حذف وظیفه موجود / حذف | تقسیم‌بندی هم‌ارزی – شناسه معتبر | وظیفه موجود | ارسال POST به `/delete-task/{id}` و بررسی پایگاه داده | پیام موفقیت و حذف وظیفه | پیام موفقیت دریافت شد و وظیفه حذف شد | موفق |
| TC-14 | مدیریت حذف شناسه ناموجود | تقسیم‌بندی هم‌ارزی – شناسه نامعتبر | وظیفه‌ای با شناسه ۹۹۹۹ وجود ندارد | ارسال POST به `/delete-task/9999` | پیام یافت نشدن وظیفه و عدم تغییر پایگاه داده | پیام مورد انتظار نمایش داده شد و پایگاه داده خالی ماند | موفق |
| TC-15 | حفظ داده پس از راه‌اندازی مجدد برنامه / ماندگاری | بررسی ماندگاری و تغییر وضعیت اجرا | پایگاه داده موقت SQLite مبتنی بر فایل | ایجاد وظیفه با نمونه اول برنامه؛ بستن آن؛ اجرای نمونه دوم با همان پایگاه داده؛ بررسی برد و رکورد | عنوان، توضیحات و وضعیت پس از راه‌اندازی مجدد باقی بمانند | وظیفه و تمام مقادیر آن پس از راه‌اندازی مجدد قابل بازیابی بودند | موفق |
| TC-16 | رد درخواست POST بدون CSRF Token / امنیت | آزمون امنیتی منفی | CSRF فعال و بدون ارسال توکن | ارسال POST به `/add-task` بدون توکن | پاسخ ۴۰۰ و عدم ایجاد وظیفه | پاسخ ۴۰۰ دریافت شد و پایگاه داده خالی ماند | موفق |
| TC-17 | پذیرش درخواست POST با CSRF Token معتبر / امنیت | آزمون امنیتی مثبت | CSRF فعال و توکن دریافت‌شده از صفحه اصلی | استخراج توکن و ارسال آن همراه درخواست ایجاد وظیفه | درخواست پذیرفته و وظیفه ایجاد شود | پاسخ ۳۰۲ دریافت شد و وظیفه ذخیره شد | موفق |
| TC-18 | رد ویرایش بدون CSRF Token / امنیت | آزمون امنیتی منفی | وظیفه موجود، CSRF فعال و بدون توکن | ارسال POST ویرایش بدون توکن | پاسخ ۴۰۰ و حفظ اطلاعات قبلی | پاسخ ۴۰۰ دریافت شد و اطلاعات قبلی حفظ شدند | موفق |
| TC-19 | وجود CSRF Token در تمام فرم‌های POST / امنیت | بررسی پوشش امنیتی | برد شامل وظایف در هر سه وضعیت | دریافت صفحه اصلی و شمارش فیلدهای توکن | تمام فرم‌های POST دارای توکن باشند | ۱۳ فیلد CSRF Token مطابق انتظار تست پیدا شد | موفق |
| TC-20 | بازگردانی تراکنش ایجاد ناموفق / قابلیت اطمینان | تزریق خطا و بررسی Rollback | عملیات Commit با Mock خطای RuntimeError ایجاد می‌کند | ارسال وظیفه معتبر در زمان شکست اجباری Commit | نمایش خطا و عدم ذخیره وظیفه | پیام شکست نمایش داده شد و تعداد وظایف صفر ماند | موفق |
| TC-21 | بازگردانی تراکنش ویرایش ناموفق / قابلیت اطمینان | تزریق خطا و بررسی Rollback | وظیفه موجود و Commit شبیه‌سازی‌شده ناموفق | ارسال مقادیر جدید در زمان شکست Commit | نمایش خطا و حفظ مقادیر قبلی | پیام شکست نمایش داده شد و مقادیر قبلی حفظ شدند | موفق |
| TC-22 | بازگردانی تراکنش حذف ناموفق / قابلیت اطمینان | تزریق خطا و بررسی Rollback | وظیفه موجود و Commit شبیه‌سازی‌شده ناموفق | حذف وظیفه در زمان شکست Commit | نمایش خطا و باقی ماندن وظیفه | پیام شکست نمایش داده شد و وظیفه باقی ماند | موفق |
| TC-23 | بازگردانی تراکنش تغییر وضعیت ناموفق / قابلیت اطمینان | تزریق خطا و بررسی Rollback | وظیفه با وضعیت TODO و Commit شبیه‌سازی‌شده ناموفق | ارسال IN_PROGRESS در زمان شکست Commit | نمایش خطا و باقی ماندن وضعیت TODO | پیام شکست نمایش داده شد و وضعیت TODO باقی ماند | موفق |
| TC-24 | نمایش وظایف از جدیدترین به قدیمی‌ترین / مشاهده | بررسی ترتیب | دو وظیفه با زمان ایجاد متفاوت | درج وظایف و دریافت صفحه اصلی | وظیفه جدیدتر قبل از وظیفه قدیمی‌تر نمایش داده شود | وظیفه جدیدتر در پاسخ زودتر از وظیفه قدیمی‌تر قرار داشت | موفق |

### ۲. خلاصه پوشش آزمون

- **تعداد موارد آزمون مستندشده:** ۲۴
- **موفق:** ۲۴
- **ناموفق:** صفر
- **نتیجه مجموعه آزمون خودکار:** ۲۸ آزمون موفق و صفر ناموفق
- **تکنیک‌های استفاده‌شده:** تقسیم‌بندی هم‌ارزی، تحلیل مقادیر مرزی، آزمون مثبت و منفی، آزمون ماندگاری، آزمون امنیتی و تزریق خطا برای بررسی Rollback.
- **توضیح:** هر ردیف یک سناریوی آزمون را مستند می‌کند. بعضی متدهای تست خودکار چند مقدار ورودی را بررسی می‌کنند؛ برای مثال تمام وضعیت‌های مجاز و چند نوع عنوان نامعتبر. به همین دلیل تعداد تست‌های خودکار از تعداد سناریوهای مستندشده بیشتر است.

### ۳. محدودیت‌ها و ملاحظات

۱. در آزمون‌های Rollback، شکست Commit با Mock شبیه‌سازی شده است. این آزمون‌ها رفتار بازگردانی تراکنش در برنامه را بررسی می‌کنند، نه قطعی واقعی پایگاه داده را.  
۲. آزمون ماندگاری با پایگاه داده موقت مبتنی بر فایل SQLite و دو نمونه برنامه، راه‌اندازی مجدد را شبیه‌سازی می‌کند.  
۳. در بیشتر آزمون‌های عملکردی، CSRF غیرفعال است؛ رفتار CSRF به‌صورت جداگانه با فعال بودن محافظت بررسی شده است.  
۴. نتایج ثبت‌شده مربوط به مجموعه آزمون خودکار این فاز است و به معنی انجام آزمون کارایی، بار یا محیط عملیاتی نیست.
