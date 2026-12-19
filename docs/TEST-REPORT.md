# Test and verification status

Last updated: 2026-12-19

## PostgreSQL migration

- The PostgreSQL 19 service accepted connections, and the project schema and fictional seed data were loaded.
- The first backend startup connected to PostgreSQL but failed Hibernate validation because `APP_USERS.ACTIVE_FLAG` was `CHAR(1)` while the Java mapping expected `VARCHAR(1)`.
- The Java mapping and schema definition were changed to `VARCHAR(1)`. The existing PostgreSQL columns were then converted with `ALTER TABLE` commands.
- A successful backend startup after that conversion has not been confirmed in this report. PostgreSQL integration verification remains pending.
- The earlier automated and live database reports used Oracle. They are not evidence that the PostgreSQL migration passes tests.

## Earlier automated checks (before PostgreSQL migration)

Before the PostgreSQL migration, the project recorded 40 passing backend tests, a passing Angular production build, 23 passing browser tests, and live endpoint checks against Oracle. These checks were completed against the earlier Oracle configuration and do not verify the current PostgreSQL setup.

## Checks required for a current release

- Run the backend test suite and verify Hibernate schema validation against PostgreSQL.
- Run the Angular production build and browser tests.
- Verify login, contracts, requisitions, vendor evaluations, invoices and payments against the PostgreSQL database.
- Record the actual command results and date here after those checks are complete.
