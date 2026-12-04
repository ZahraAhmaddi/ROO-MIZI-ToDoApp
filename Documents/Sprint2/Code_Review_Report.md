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
