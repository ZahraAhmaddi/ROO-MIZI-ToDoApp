# ROO MIZI | Task Management App

A pixel-art, web-based task management application built with Python, Flask, Flask-SQLAlchemy, Flask-WTF, Flask-Migrate, and SQLite.

[English](#english) | [فارسی](#فارسی)

---

# English

## Overview

ROO MIZI is a task management web application developed as part of a Software Engineering course. It allows users to create, view, edit, delete, and organize tasks through a three-column task board.

## Features

- **Create tasks:** Add a task with a required title and an optional description.
- **View tasks:** Display tasks in the To Do, In Progress, and Completed columns.
- **Change task status:** Move tasks between the three status columns.
- **Task priorities:** Assign Low, Medium, or High priority when creating or editing a task; new tasks default to Medium.
- **Priority display:** Show each task's priority on the task board.
- **Edit tasks:** Update a task's title, description, and priority.
- **Delete tasks:** Remove tasks after confirmation.
- **Input validation:** Trim input, reject empty or invisible titles, reject unsupported control characters, validate priority values, and enforce field-length limits.
- **Task limits:** Titles can contain up to 100 characters; descriptions can contain up to 2,000 characters.
- **Persistent storage:** Save task data in a local SQLite database.
- **Database migrations:** Manage schema changes with Flask-Migrate; existing tasks receive Medium priority when the priority migration is applied.
- **Creation timestamps:** Display when each task was created.
- **Task details:** View a task's description in a separate dialog.
- **Column counters and empty states:** Show the number of tasks in each column and a clear state when a column is empty.
- **Feedback messages:** Display success and error messages after user actions.
- **Pixel-art interface:** Responsive task board with light/dark theme support and saved theme preference.
- **Task ordering:** Display the newest tasks first.

## Technologies

- Python
- Flask
- Flask-SQLAlchemy
- Flask-WTF (CSRF protection)
- Flask-Migrate (database schema migrations)
- SQLite
- HTML, CSS, and JavaScript
- Jinja templates

## Project Structure

```text
ROO-MIZI-ToDoApp/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── main.js
├── migrations/
│   ├── versions/
│   │   ├── 0001_initial_schema.py
│   │   └── 1a7434d77d1f_add_priority_to_tasks.py
│   ├── alembic.ini
│   ├── env.py
│   ├── README
│   └── script.py.mako
├── Documents/
│   ├── Sprint1/
│   ├── Sprint2/
│   └── Phase2/
├── test/
│   └── test_task_validation.py
├── .gitignore
├── README.md
├── requirements.txt
└── run.py
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/ZahraAhmaddi/ROO-MIZI-ToDoApp.git
cd ROO-MIZI-ToDoApp
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Initialize or upgrade the database

Apply the committed migrations before the first run, and whenever you pull a change that includes new database migrations:

```bash
flask --app run db upgrade
```

### 5. Run the application

```bash
python run.py
```

Open [http://127.0.0.1:5000/](http://127.0.0.1:5000/) in your browser.

## Running Tests

With the virtual environment activated, run:

```bash
python -m unittest discover -s test -v
```

The current suite contains **35 automated tests** covering input validation and field limits, task creation/editing/deletion, priority validation and defaults, status changes, missing-task handling, board rendering and ordering, persistence across an application restart, CSRF protection, and database rollback handling.

## Task Statuses

| Status | Meaning |
|---|---|
| TODO | The task has not been started |
| IN_PROGRESS | The task is currently being worked on |
| DONE | The task has been completed |

New tasks are created with the TODO status by default.

## Task Priorities

| Priority | Meaning |
|---|---|
| Low | Low importance |
| Medium | Normal importance; default for new tasks |
| High | High importance |

Priority can be selected when creating or editing a task. Existing tasks are assigned Medium by the priority database migration.

## Data Storage

The application uses SQLite through Flask-SQLAlchemy. Database tables are managed through version-controlled migrations with Flask-Migrate; they are **not** created automatically by the application factory.

For a fresh installation, run `flask --app run db upgrade` after installing dependencies and before starting the application. Run the same command after pulling new migration files.

The database file is intentionally excluded from version control; each local installation maintains its own task data. To create a migration after changing a model during development, run:

```bash
flask --app run db migrate -m "describe schema change"
flask --app run db upgrade
```

Each task stores:
- A unique ID
- A title (maximum 100 characters)
- An optional description (maximum 2,000 characters)
- A status (TODO, IN_PROGRESS, or DONE)
- A priority (Low, Medium, or High; defaults to Medium)
- A creation timestamp

## Configuration

The application reads configuration from environment variables:

- `DATABASE_URL`: SQLAlchemy database connection string. Defaults to `sqlite:///tasks.db` (the local SQLite database used by the application).
- `SECRET_KEY`: Flask signing key used for sessions and CSRF protection. If omitted, the application generates a temporary random key. Sessions and CSRF tokens will become invalid after the application restarts.

Set the variables in the terminal before starting the application.

**Windows (PowerShell):**

```powershell
$env:DATABASE_URL = "sqlite:///tasks.db"
$env:SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"
python run.py
```

**Linux / macOS:**

```bash
export DATABASE_URL="sqlite:///tasks.db"
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
python run.py
```

The commands above generate a new secret key for the current terminal session. For deployment or persistent use, configure a long, random, private `SECRET_KEY` in the hosting environment and keep it stable between restarts. Never commit secret values to the repository.

The application reads environment variables directly; it does **not** automatically load values from a `.env` file. A `.env` file must be loaded by your development environment or another environment-variable loader before starting the application. Keep real `.env` files and secrets out of version control. All POST forms are protected by Flask-WTF CSRF validation.

## Development

This project is developed for a Software Engineering course using the Scrum framework. Project planning and sprint documents are available in the `Documents/` directory.

---

# فارسی

## معرفی پروژه

«رو میزی» (ROO MIZI) یک برنامه مدیریت وظایف تحت وب است که در قالب درس مهندسی نرم‌افزار و با استفاده از Python، فریم‌ورک Flask و پایگاه داده SQLite توسعه داده شده است. این برنامه امکان ثبت، مشاهده، ویرایش، حذف و دسته‌بندی وظایف را در یک برد سه‌ستونه فراهم می‌کند.

## قابلیت‌ها

- **ثبت وظیفه:** افزودن وظیفه با عنوان الزامی و توضیحات اختیاری.
- **مشاهده وظایف:** نمایش وظایف در ستون‌های «انجام‌نشده»، «در حال انجام» و «انجام‌شده».
- **تغییر وضعیت:** انتقال وظایف بین سه ستون وضعیت.
- **اولویت وظایف:** تعیین اولویت کم (Low)، متوسط (Medium) یا زیاد (High) هنگام ثبت یا ویرایش وظیفه؛ مقدار پیش‌فرض وظایف جدید Medium است.
- **نمایش اولویت:** نمایش اولویت هر وظیفه روی برد.
- **ویرایش وظیفه:** تغییر عنوان، توضیحات و اولویت وظیفه.
- **حذف وظیفه:** حذف وظیفه پس از نمایش پنجره تأیید.
- **اعتبارسنجی ورودی‌ها:** جلوگیری از ثبت عنوان خالی یا نامرئی، کنترل نویسه‌های نامعتبر، اعتبارسنجی مقدار اولویت و محدودیت طول فیلدها.
- **محدودیت طول:** حداکثر ۱۰۰ نویسه برای عنوان و ۲۰۰۰ نویسه برای توضیحات.
- **ذخیره‌سازی پایدار:** نگهداری اطلاعات در پایگاه داده محلی SQLite.
- **مدیریت مهاجرت دیتابیس:** مدیریت تغییرات ساختار پایگاه داده با Flask-Migrate؛ پس از اجرای مهاجرت مربوط به اولویت، وظایف قبلی نیز اولویت Medium دریافت می‌کنند.
- **زمان ایجاد:** نمایش زمان ثبت هر وظیفه.
- **جزئیات وظیفه:** نمایش توضیحات هر وظیفه در پنجره‌ای جداگانه.
- **شمارنده ستون‌ها و حالت خالی:** نمایش تعداد وظایف هر ستون و پیام مناسب برای ستون‌های بدون وظیفه.
- **پیام‌های بازخورد:** نمایش پیام موفقیت یا خطا پس از عملیات کاربر.
- **رابط کاربری پیکسلی:** طراحی واکنش‌گرای برد وظایف با پوسته روشن و تاریک و ذخیره ترجیح پوسته کاربر.
- **مرتب‌سازی وظایف:** نمایش وظایف بر اساس جدیدترین زمان ایجاد.

## فناوری‌های مورد استفاده

- Python
- Flask
- Flask-SQLAlchemy
- Flask-WTF (محافظت در برابر CSRF)
- Flask-Migrate (مدیریت مهاجرت‌های پایگاه داده)
- SQLite
- HTML، CSS و JavaScript
- قالب‌های Jinja

## ساختار پروژه

```text
ROO-MIZI-ToDoApp/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── main.js
├── migrations/
│   ├── versions/
│   │   ├── 0001_initial_schema.py
│   │   └── 1a7434d77d1f_add_priority_to_tasks.py
│   ├── alembic.ini
│   ├── env.py
│   ├── README
│   └── script.py.mako
├── Documents/
│   ├── Sprint1/
│   ├── Sprint2/
│   └── Phase2/
├── test/
│   └── test_task_validation.py
├── .gitignore
├── README.md
├── requirements.txt
└── run.py
```

## نصب و راه‌اندازی

### ۱. دریافت مخزن پروژه

```bash
git clone https://github.com/ZahraAhmaddi/ROO-MIZI-ToDoApp.git
cd ROO-MIZI-ToDoApp
```

### ۲. ایجاد و فعال‌سازی محیط مجازی

```bash
python -m venv .venv
```

**ویندوز (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### ۳. نصب وابستگی‌ها

```bash
python -m pip install -r requirements.txt
```

### ۴. ایجاد یا به‌روزرسانی ساختار پایگاه داده

پیش از اولین اجرای برنامه و همچنین پس از دریافت تغییراتی که شامل فایل مهاجرت جدید هستند، دستور زیر را اجرا کنید:

```bash
flask --app run db upgrade
```

### ۵. اجرای برنامه

```bash
python run.py
```

سپس آدرس [http://127.0.0.1:5000/](http://127.0.0.1:5000/) را در مرورگر باز کنید.

## اجرای تست‌ها

پس از فعال‌سازی محیط مجازی، دستور زیر را اجرا کنید:

```bash
python -m unittest discover -s test -v
```

مجموعه فعلی شامل **۳۵ تست خودکار** است و اعتبارسنجی ورودی‌ها و محدودیت طول فیلدها، ایجاد/ویرایش/حذف وظایف، اعتبارسنجی و مقدار پیش‌فرض اولویت، تغییر وضعیت، مدیریت شناسه ناموجود، نمایش و ترتیب برد، ماندگاری اطلاعات پس از راه‌اندازی مجدد برنامه، محافظت CSRF و مدیریت Rollback پایگاه داده را پوشش می‌دهد.

## وضعیت وظایف

| وضعیت | توضیح |
|---|---|
| TODO | انجام‌نشده |
| IN_PROGRESS | در حال انجام |
| DONE | انجام‌شده |

تمام وظایف جدید به‌صورت پیش‌فرض با وضعیت TODO ثبت می‌شوند.

## اولویت وظایف

| اولویت | توضیح |
|---|---|
| Low | اهمیت کم |
| Medium | اهمیت معمول؛ مقدار پیش‌فرض وظایف جدید |
| High | اهمیت زیاد |

اولویت هنگام ثبت یا ویرایش وظیفه قابل انتخاب است. با اجرای مهاجرت پایگاه داده مربوط به اولویت، وظایف قبلی نیز مقدار Medium دریافت می‌کنند.

## ذخیره‌سازی اطلاعات

برای ذخیره اطلاعات از SQLite و Flask-SQLAlchemy استفاده می‌شود. ساختار جدول‌های پایگاه داده از طریق مهاجرت‌های نسخه‌بندی‌شده و با Flask-Migrate مدیریت می‌شود؛ جدول‌ها در app factory به‌صورت خودکار ایجاد نمی‌شوند.

در نصب تازه، پس از نصب وابستگی‌ها و پیش از اجرای برنامه، دستور `flask --app run db upgrade` را اجرا کنید. پس از دریافت فایل‌های مهاجرت جدید نیز همین دستور را اجرا کنید.

فایل پایگاه داده عمداً در Git ثبت نمی‌شود و هر نصب محلی اطلاعات وظایف مستقل خود را دارد. هنگام تغییر مدل‌ها در فرایند توسعه، برای ساخت و اعمال مهاجرت از دستورهای زیر استفاده کنید:

```bash
flask --app run db migrate -m "describe schema change"
flask --app run db upgrade
```

اطلاعات هر وظیفه شامل موارد زیر است:
- شناسه یکتا
- عنوان (حداکثر ۱۰۰ نویسه)
- توضیحات اختیاری (حداکثر ۲۰۰۰ نویسه)
- وضعیت (TODO، IN_PROGRESS یا DONE)
- اولویت (Low، Medium یا High؛ مقدار پیش‌فرض Medium)
- زمان ایجاد

## تنظیمات

برنامه تنظیمات خود را از متغیرهای محیطی سیستم دریافت می‌کند:

- `DATABASE_URL`: رشته اتصال پایگاه داده. مقدار پیش‌فرض `sqlite:///tasks.db` است و از پایگاه داده محلی SQLite استفاده می‌کند.
- `SECRET_KEY`: کلید امضای Flask برای مدیریت نشست‌ها و محافظت CSRF. اگر تنظیم نشده باشد، برنامه یک کلید تصادفی موقت تولید می‌کند؛ در این حالت نشست‌ها و توکن‌های CSRF پس از راه‌اندازی مجدد برنامه معتبر نخواهند ماند.

متغیرها را پیش از اجرای برنامه در ترمینال تنظیم کنید.

**ویندوز (PowerShell):**

```powershell
$env:DATABASE_URL = "sqlite:///tasks.db"
$env:SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"
python run.py
```

**Linux / macOS:**

```bash
export DATABASE_URL="sqlite:///tasks.db"
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
python run.py
```

دستورهای بالا برای همان نشست ترمینال یک کلید جدید تولید می‌کنند. برای استقرار یا استفاده پایدار، یک مقدار تصادفی، طولانی و خصوصی برای `SECRET_KEY` در محیط میزبان تنظیم کنید و آن را بین راه‌اندازی‌ها ثابت نگه دارید. مقدار واقعی کلید را هرگز در مخزن Git ثبت نکنید.

برنامه متغیرهای محیطی سیستم را مستقیماً می‌خواند و فایل `.env` را به‌صورت خودکار بارگذاری نمی‌کند. اگر از فایل `.env` استفاده می‌کنید، محیط توسعه یا یک ابزار بارگذاری متغیرهای محیطی باید پیش از اجرای برنامه آن را بارگذاری کند. فایل واقعی `.env` و مقادیر محرمانه را در Git ثبت نکنید. تمام فرم‌های POST با Flask-WTF در برابر CSRF محافظت می‌شوند.

## روند توسعه

این پروژه در قالب درس مهندسی نرم‌افزار و با چارچوب Scrum توسعه داده می‌شود. مستندات برنامه‌ریزی و اسپرینت‌ها در پوشه `Documents/` قرار دارند.
