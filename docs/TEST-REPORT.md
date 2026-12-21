# Test and verification status

Last checked: 2026-12-19

## Current PostgreSQL status

- The project owner confirms that the application works locally after the PostgreSQL schema correction.
- The PostgreSQL 19 Windows service was running and `pg_isready` reported that localhost:5432 accepts connections.
- The Angular production build completed successfully. Angular reported a warning that `dashboard.component.css` is 1.99 kB over its configured 6 kB style budget.
- Backend automated tests could not be relaunched in this check. After setting the installed Java 25 `JAVA_HOME`, Maven failed before running tests because it could not open a lock file in the user's local Maven repository.
- The backend was not listening on port 8080 during this check, so no fresh HTTP or browser workflow results were recorded.

## PostgreSQL migration history

- The PostgreSQL schema and fictional seed data were loaded.
- An initial backend startup connected to PostgreSQL but failed Hibernate validation because `APP_USERS.ACTIVE_FLAG` used `CHAR(1)` while the Java mapping expected `VARCHAR(1)`.
- The Java mapping and schema were corrected, and the existing PostgreSQL columns were altered. The project owner subsequently confirmed that the application works.

## Earlier checks

Before the PostgreSQL migration, the project recorded 40 passing backend tests, a passing Angular production build, 23 passing browser tests, and live endpoint checks against Oracle. These results describe the earlier Oracle configuration; they are not presented as PostgreSQL test results.

## Next repeatable checks

- Run the backend test suite from an environment where Maven can access its local artifact repository.
- Start Spring Boot against PostgreSQL and retain the successful Hibernate validation log.
- Verify login, contracts, requisitions, vendor evaluations, invoices and payments in the browser, then record the date and actual results here.
