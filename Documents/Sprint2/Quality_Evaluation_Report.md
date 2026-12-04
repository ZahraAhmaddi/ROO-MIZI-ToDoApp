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

## 4. Summary of Results

| Quality characteristic | Result | Evidence strength |
|---|---|---|
| Functional Suitability | Satisfactory | Automated tests and source inspection |
| Reliability | Satisfactory within tested scenarios | Rollback tests and source inspection |
| Security | Basic safeguards present | Source inspection and CSRF test |
| Interaction Capability | Partially evaluated | Static UI inspection; no usability study |

## 5. Limitations and Improvement Opportunities

1. Conduct manual usability testing with representative users.
2. Perform an accessibility review, including keyboard navigation and form feedback.
3. Add broader security testing, including dependency checks and tests for unauthorized or malformed requests.
4. Evaluate behavior under higher task volumes and repeated use.
5. Consider a stable environment-provided `SECRET_KEY` for deployments where sessions must remain valid across application restarts.
6. If the database schema changes in future versions, use a migration mechanism; `db.create_all()` does not modify existing table schemas.

## 6. Conclusion

Based on the available evidence, ROO MIZI demonstrates satisfactory functional suitability and reliability within the scenarios covered by its automated tests. Basic security controls are implemented and partially verified. Interaction capability is present at the implementation level, but requires manual usability and accessibility evaluation for a more complete conclusion.

The recorded automated test execution achieved **28/28 passing tests (100%)**. This result represents the pass rate of the current test suite, not a guarantee of defect-free software or a complete measure of product quality.
