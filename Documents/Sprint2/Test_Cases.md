# Phase 2 – Test Cases

## 1. English Test Case Register

**Source:** Each case below maps one-to-one to an automated test method in `test/test_task_validation.py`.  
**Execution command:** `python -m unittest discover -s test -v`  
**Recorded execution:** 28 tests passed, 0 failed.

| ID | Automated test method | Test case / feature | Preconditions / input | Steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| TC-01 | `test_add_accepts_unicode_and_multiline_description` | Create valid Unicode title and multiline description | Valid title with surrounding spaces and Unicode; multiline/tab description | POST /add-task; inspect response and stored task | Task created; title trimmed; description preserved | Success message; stored values matched | PASS |
| TC-02 | `test_add_rejects_empty_and_invisible_titles` | Reject empty, whitespace-only, invisible, and multiline titles | Whitespace-only, zero-width-only, and newline-containing titles | Submit each invalid title; inspect response and task count | Each title rejected; no task created | Expected validation messages; task count zero | PASS |
| TC-03 | `test_add_rejects_overlong_fields_and_control_characters` | Reject overlong title/description and control characters | 101-character title; overlong description; NUL/control characters | Submit invalid title and description inputs | All invalid fields rejected with validation errors | All expected validation messages returned; no task created | PASS |
| TC-04 | `test_add_rejects_invisible_description` | Reject description containing only invisible characters | Valid title; zero-width-only description | POST /add-task; inspect response and database | Request rejected; no task created | Validation message returned; task count zero | PASS |
| TC-05 | `test_edit_uses_validation_without_changing_existing_task` | Apply validation to edit operation | Existing task; description contains unsupported control character | POST invalid data to /edit-task/{id}; reload task | Validation error; original task unchanged | Validation error returned; original values preserved | PASS |
| TC-06 | `test_length_limits_accept_their_boundaries` | Accept maximum title and description lengths | Title length 100; description length 2,000 | POST task at both maximum lengths; inspect stored lengths | Both boundary values accepted | Task created; stored lengths were 100 and 2,000 | PASS |
| TC-07 | `test_add_task_uses_todo_as_default_status` | Assign default TODO status on creation | Valid title; empty description; no status supplied | POST /add-task; inspect stored task | New task status defaults to TODO | Task created with TODO status; empty description stored as null | PASS |
| TC-08 | `test_add_task_redirects_to_home` | Redirect after successful creation | Valid task data | POST /add-task without following redirects; inspect status and Location | HTTP 302 redirect to / | HTTP 302 and Location / returned | PASS |
| TC-09 | `test_home_page_renders_empty_board` | Render empty board | Empty database | GET /; inspect status and page content | HTTP 200; three status columns and empty-state message shown | All expected content found; HTTP 200 | PASS |
| TC-10 | `test_home_page_displays_tasks_in_their_status_columns` | Display tasks on board | One task in each of TODO, IN_PROGRESS, DONE | Insert tasks; GET /; inspect response | All three task titles displayed | All three titles found; HTTP 200 | PASS |
| TC-11 | `test_edit_task_updates_title_and_description` | Edit task title and description | Existing task with original values | POST valid updated values to /edit-task/{id}; query task | Updated values stored; success message displayed | Updated values stored; success message returned | PASS |
| TC-12 | `test_edit_task_can_clear_description` | Allow description to be cleared | Existing task with non-empty description; submitted description whitespace-only | POST edit with whitespace description; query task | Description becomes null; edit succeeds | Success message returned; description stored as null | PASS |
| TC-13 | `test_edit_task_returns_not_found_for_unknown_id` | Handle edit of unknown task ID | No task with ID 9999 | POST /edit-task/9999; inspect response and database | Not-found message; no record created or changed | Not-found message returned; task count zero | PASS |
| TC-14 | `test_update_status_accepts_each_supported_status` | Accept each supported status | Existing task; submitted statuses TODO, IN_PROGRESS, DONE | Submit each status to /update-status/{id}; query task | Each supported status is saved | All three statuses accepted and persisted | PASS |
| TC-15 | `test_update_status_rejects_unsupported_value` | Reject unsupported status | Existing TODO task; submitted status ARCHIVED | POST unsupported status; query task | Invalid-status message; task remains TODO | Invalid-status message returned; status remained TODO | PASS |
| TC-16 | `test_update_status_returns_not_found_for_unknown_id` | Handle status update for unknown task ID | No task with ID 9999 | POST /update-status/9999 | Not-found message returned | Expected not-found message returned | PASS |
| TC-17 | `test_delete_task_removes_existing_task` | Delete existing task | Existing task | POST /delete-task/{id}; query database | Success message; task removed | Success message returned; task no longer exists | PASS |
| TC-18 | `test_delete_task_returns_not_found_for_unknown_id` | Handle deletion of unknown task ID | No task with ID 9999 | POST /delete-task/9999; query database | Not-found message; database unchanged | Not-found message returned; task count zero | PASS |
| TC-19 | `test_tasks_are_displayed_newest_first` | Display newest tasks first | Two tasks with distinct creation timestamps | Insert older/newer tasks; GET /; compare positions | Newer task appears before older task | Newer task appeared first in response | PASS |
| TC-20 | `test_tasks_persist_after_application_restart` | Preserve task data after application restart | Temporary file-based SQLite database | Create task with first app; dispose app; start second app on same DB; inspect task | Task title, description, and status remain available | Task remained visible; stored values and status matched | PASS |
| TC-21 | `test_add_rolls_back_when_commit_fails` | Rollback failed task creation | Commit mocked to raise RuntimeError | POST valid task while commit fails; query database | Error shown; task not persisted | Failure message returned; task count zero | PASS |
| TC-22 | `test_edit_rolls_back_when_commit_fails` | Rollback failed task edit | Existing task; commit mocked to fail | Submit changed values while commit fails; query task | Error shown; original values preserved | Failure message returned; original values preserved | PASS |
| TC-23 | `test_delete_rolls_back_when_commit_fails` | Rollback failed task deletion | Existing task; commit mocked to fail | Delete task while commit fails; query task | Error shown; task remains | Failure message returned; task remained | PASS |
| TC-24 | `test_update_status_rolls_back_when_commit_fails` | Rollback failed status update | Existing TODO task; commit mocked to fail | Submit IN_PROGRESS while commit fails; query task | Error shown; status remains TODO | Failure message returned; status remained TODO | PASS |
| TC-25 | `test_post_without_csrf_token_is_rejected` | Reject POST without CSRF token | CSRF enabled; no token supplied | POST /add-task without token | HTTP 400; no task created | HTTP 400 returned; database remained empty | PASS |
| TC-26 | `test_post_with_csrf_token_is_accepted` | Accept POST with valid CSRF token | CSRF enabled; valid token obtained from GET / | Extract token; POST valid task with token | Request accepted and task created | HTTP 302 returned; task stored | PASS |
| TC-27 | `test_edit_without_csrf_token_is_rejected` | Reject edit without CSRF token | Existing task; CSRF enabled; no token supplied | POST /edit-task/{id} without token | HTTP 400; original task unchanged | HTTP 400 returned; original values preserved | PASS |
| TC-28 | `test_every_post_form_renders_a_csrf_token` | Render CSRF token in every POST form | Board contains tasks in all three statuses | GET /; count csrf_token fields in response | Every POST form includes a token; expected count is 13 | 13 CSRF token fields found | PASS |

## 2. Coverage and Results

- **Documented test cases:** 28 (one per automated test method)
- **Passed:** 28
- **Failed:** 0
- **Pass rate:** 100%
- **Techniques:** Equivalence Partitioning, Boundary Value Analysis, positive/negative testing, persistence testing, security testing, ordering assertions, and fault injection for rollback.
- The four rollback tests use mocked commit failures to verify application rollback behavior. They do not simulate an actual database outage.
- The persistence test uses a temporary file-based SQLite database and two application instances to simulate restart behavior.
- CSRF is disabled for most functional tests and explicitly enabled in the dedicated security tests.

---

## نسخه فارسی

### ۱. فهرست موارد آزمون

**منبع:** هر مورد زیر دقیقاً با یک متد آزمون خودکار در فایل `test/test_task_validation.py` مطابقت دارد.  
**دستور اجرا:** `python -m unittest discover -s test -v`  
**نتیجه ثبت‌شده اجرا:** ۲۸ آزمون موفق و صفر آزمون ناموفق.

| شناسه | متد آزمون خودکار | مورد آزمون / قابلیت | پیش‌شرط / ورودی | مراحل اجرا | نتیجه مورد انتظار | نتیجه واقعی | وضعیت |
|---|---|---|---|---|---|---|---|
| TC-01 | `test_add_accepts_unicode_and_multiline_description` | ایجاد عنوان یونیکد معتبر و توضیحات چندخطی | Valid title with surrounding spaces and Unicode; multiline/tab description | POST /add-task; inspect response and stored task | Task created; title trimmed; description preserved | Success message; stored values matched | موفق |
| TC-02 | `test_add_rejects_empty_and_invisible_titles` | رد عنوان خالی، فاصله‌ای، نامرئی و چندخطی | Whitespace-only, zero-width-only, and newline-containing titles | Submit each invalid title; inspect response and task count | Each title rejected; no task created | Expected validation messages; task count zero | موفق |
| TC-03 | `test_add_rejects_overlong_fields_and_control_characters` | رد عنوان/توضیحات بیش از حد و نویسه‌های کنترلی | 101-character title; overlong description; NUL/control characters | Submit invalid title and description inputs | All invalid fields rejected with validation errors | All expected validation messages returned; no task created | موفق |
| TC-04 | `test_add_rejects_invisible_description` | رد توضیحات فقط شامل نویسه‌های نامرئی | Valid title; zero-width-only description | POST /add-task; inspect response and database | Request rejected; no task created | Validation message returned; task count zero | موفق |
| TC-05 | `test_edit_uses_validation_without_changing_existing_task` | اعمال اعتبارسنجی هنگام ویرایش | Existing task; description contains unsupported control character | POST invalid data to /edit-task/{id}; reload task | Validation error; original task unchanged | Validation error returned; original values preserved | موفق |
| TC-06 | `test_length_limits_accept_their_boundaries` | پذیرش حداکثر طول عنوان و توضیحات | Title length 100; description length 2,000 | POST task at both maximum lengths; inspect stored lengths | Both boundary values accepted | Task created; stored lengths were 100 and 2,000 | موفق |
| TC-07 | `test_add_task_uses_todo_as_default_status` | تعیین وضعیت پیش‌فرض TODO هنگام ایجاد | Valid title; empty description; no status supplied | POST /add-task; inspect stored task | New task status defaults to TODO | Task created with TODO status; empty description stored as null | موفق |
| TC-08 | `test_add_task_redirects_to_home` | هدایت به صفحه اصلی پس از ایجاد موفق | Valid task data | POST /add-task without following redirects; inspect status and Location | HTTP 302 redirect to / | HTTP 302 and Location / returned | موفق |
| TC-09 | `test_home_page_renders_empty_board` | نمایش برد خالی | Empty database | GET /; inspect status and page content | HTTP 200; three status columns and empty-state message shown | All expected content found; HTTP 200 | موفق |
| TC-10 | `test_home_page_displays_tasks_in_their_status_columns` | نمایش وظایف روی برد | One task in each of TODO, IN_PROGRESS, DONE | Insert tasks; GET /; inspect response | All three task titles displayed | All three titles found; HTTP 200 | موفق |
| TC-11 | `test_edit_task_updates_title_and_description` | ویرایش عنوان و توضیحات وظیفه | Existing task with original values | POST valid updated values to /edit-task/{id}; query task | Updated values stored; success message displayed | Updated values stored; success message returned | موفق |
| TC-12 | `test_edit_task_can_clear_description` | امکان خالی کردن توضیحات | Existing task with non-empty description; submitted description whitespace-only | POST edit with whitespace description; query task | Description becomes null; edit succeeds | Success message returned; description stored as null | موفق |
| TC-13 | `test_edit_task_returns_not_found_for_unknown_id` | مدیریت ویرایش شناسه ناموجود | No task with ID 9999 | POST /edit-task/9999; inspect response and database | Not-found message; no record created or changed | Not-found message returned; task count zero | موفق |
| TC-14 | `test_update_status_accepts_each_supported_status` | پذیرش وضعیت‌های مجاز | Existing task; submitted statuses TODO, IN_PROGRESS, DONE | Submit each status to /update-status/{id}; query task | Each supported status is saved | All three statuses accepted and persisted | موفق |
| TC-15 | `test_update_status_rejects_unsupported_value` | رد وضعیت غیرمجاز | Existing TODO task; submitted status ARCHIVED | POST unsupported status; query task | Invalid-status message; task remains TODO | Invalid-status message returned; status remained TODO | موفق |
| TC-16 | `test_update_status_returns_not_found_for_unknown_id` | مدیریت تغییر وضعیت شناسه ناموجود | No task with ID 9999 | POST /update-status/9999 | Not-found message returned | Expected not-found message returned | موفق |
| TC-17 | `test_delete_task_removes_existing_task` | حذف وظیفه موجود | Existing task | POST /delete-task/{id}; query database | Success message; task removed | Success message returned; task no longer exists | موفق |
| TC-18 | `test_delete_task_returns_not_found_for_unknown_id` | مدیریت حذف شناسه ناموجود | No task with ID 9999 | POST /delete-task/9999; query database | Not-found message; database unchanged | Not-found message returned; task count zero | موفق |
| TC-19 | `test_tasks_are_displayed_newest_first` | نمایش وظایف از جدیدترین به قدیمی‌ترین | Two tasks with distinct creation timestamps | Insert older/newer tasks; GET /; compare positions | Newer task appears before older task | Newer task appeared first in response | موفق |
| TC-20 | `test_tasks_persist_after_application_restart` | حفظ داده پس از راه‌اندازی مجدد | Temporary file-based SQLite database | Create task with first app; dispose app; start second app on same DB; inspect task | Task title, description, and status remain available | Task remained visible; stored values and status matched | موفق |
| TC-21 | `test_add_rolls_back_when_commit_fails` | بازگردانی تراکنش ایجاد ناموفق | Commit mocked to raise RuntimeError | POST valid task while commit fails; query database | Error shown; task not persisted | Failure message returned; task count zero | موفق |
| TC-22 | `test_edit_rolls_back_when_commit_fails` | بازگردانی تراکنش ویرایش ناموفق | Existing task; commit mocked to fail | Submit changed values while commit fails; query task | Error shown; original values preserved | Failure message returned; original values preserved | موفق |
| TC-23 | `test_delete_rolls_back_when_commit_fails` | بازگردانی تراکنش حذف ناموفق | Existing task; commit mocked to fail | Delete task while commit fails; query task | Error shown; task remains | Failure message returned; task remained | موفق |
| TC-24 | `test_update_status_rolls_back_when_commit_fails` | بازگردانی تراکنش تغییر وضعیت ناموفق | Existing TODO task; commit mocked to fail | Submit IN_PROGRESS while commit fails; query task | Error shown; status remains TODO | Failure message returned; status remained TODO | موفق |
| TC-25 | `test_post_without_csrf_token_is_rejected` | رد درخواست POST بدون CSRF Token | CSRF enabled; no token supplied | POST /add-task without token | HTTP 400; no task created | HTTP 400 returned; database remained empty | موفق |
| TC-26 | `test_post_with_csrf_token_is_accepted` | پذیرش POST با CSRF Token معتبر | CSRF enabled; valid token obtained from GET / | Extract token; POST valid task with token | Request accepted and task created | HTTP 302 returned; task stored | موفق |
| TC-27 | `test_edit_without_csrf_token_is_rejected` | رد ویرایش بدون CSRF Token | Existing task; CSRF enabled; no token supplied | POST /edit-task/{id} without token | HTTP 400; original task unchanged | HTTP 400 returned; original values preserved | موفق |
| TC-28 | `test_every_post_form_renders_a_csrf_token` | نمایش CSRF Token در تمام فرم‌های POST | Board contains tasks in all three statuses | GET /; count csrf_token fields in response | Every POST form includes a token; expected count is 13 | 13 CSRF token fields found | موفق |

### ۲. پوشش و نتایج

- **تعداد موارد آزمون مستندشده:** ۲۸ مورد؛ هر مورد متناظر با یک متد آزمون خودکار
- **موفق:** ۲۸
- **ناموفق:** صفر
- **درصد موفقیت:** ۱۰۰٪
- **تکنیک‌ها:** تقسیم‌بندی هم‌ارزی، تحلیل مقادیر مرزی، آزمون مثبت و منفی، آزمون ماندگاری، آزمون امنیتی، بررسی ترتیب نمایش و تزریق خطا برای بررسی Rollback.
- چهار آزمون Rollback با شبیه‌سازی شکست عملیات Commit انجام می‌شوند و رفتار بازگردانی تراکنش در برنامه را می‌سنجند؛ این آزمون‌ها قطعی واقعی پایگاه داده را شبیه‌سازی نمی‌کنند.
- آزمون ماندگاری از پایگاه داده موقت مبتنی بر فایل SQLite و دو نمونه برنامه برای شبیه‌سازی راه‌اندازی مجدد استفاده می‌کند.
- در بیشتر تست‌های عملکردی CSRF غیرفعال است و در تست‌های امنیتی اختصاصی، این قابلیت فعال می‌شود.
