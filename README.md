# Defence Contract and Procurement Management (J14)

A full-stack learning project for managing fictional defence contracts, procurement requests, vendor assessments, invoices and payments. The browser application uses Angular; a Spring Boot REST API connects it to PostgreSQL. All sample data is fictional.

## Technology

- Java 25, Spring Boot 3.5, Spring Web, Spring Security, Spring Data JPA and Maven
- Angular 14, TypeScript, HTML and CSS
- PostgreSQL, SQL and JDBC

## Project folders

```text
backend/       Spring Boot REST API and tests
frontend/      Angular application
database/      PostgreSQL schema, sample data and ER diagram
docs/          API documentation, design notes, requirements and reports
scripts/       Optional API verification scripts
```

## Requirements

- Java 25 and Maven 3.9 or later
- Node.js 16.14 or later and npm 8
- PostgreSQL 15 or later, with a database and login created for this app

## Create a fresh database

In PostgreSQL, create a database named `j14_app` and a user that owns it. For example, from `psql` as a PostgreSQL administrator:

```text
CREATE ROLE j14_app LOGIN;
CREATE DATABASE j14_app OWNER j14_app;
\password j14_app
\q
```

From the project root, load the schema and fictional sample records:

```powershell
psql -v ON_ERROR_STOP=1 -h localhost -U j14_app -d j14_app -f database/schema.sql
psql -v ON_ERROR_STOP=1 -h localhost -U j14_app -d j14_app -f database/seed_data.sql
```

The seed accounts have placeholder password hashes and cannot log in until you set passwords for them. The schema is create-only and the seed script inserts sample records; run both once on a fresh database.

To set a local demo password after seeding, connect with `psql -h localhost -U j14_app -d j14_app` and run the following for each account, replacing the example password. Do not save the query with a real password in the repository:

```sql
CREATE EXTENSION IF NOT EXISTS pgcrypto;

UPDATE app_users
SET password_hash = crypt('YOUR_NEW_PASSWORD', gen_salt('bf', 12))
WHERE username = 'a.sharma';
```

Use `c.mehta` in the `WHERE` clause to set the other sample account. The update should report `UPDATE 1`.

## Run the backend

In PowerShell from the project root, set the password you chose above and start Spring Boot:

```powershell
$javaPath = (Get-Command java).Source
$env:JAVA_HOME = Split-Path (Split-Path $javaPath -Parent) -Parent
$env:DB_URL = 'jdbc:postgresql://localhost:5432/j14_app'
$env:DB_USERNAME = 'j14_app'
$securePassword = Read-Host 'PostgreSQL password' -AsSecureString
$env:DB_PASSWORD = [System.Net.NetworkCredential]::new('', $securePassword).Password
mvn.cmd -f backend/pom.xml spring-boot:run
```

Keep this window open. The API listens on `http://localhost:8080`. The backend validates the existing schema at startup and does not create or modify tables automatically.

## Run the frontend

Open a second PowerShell window in the project root:

```powershell
cd frontend
npm.cmd install
npm.cmd start
```

Open `http://localhost:4200`. Angular forwards `/api` requests to the backend on port 8080.

## Documentation

- API endpoints: [docs/API.md](docs/API.md)
- Database design: [docs/DATABASE.md](docs/DATABASE.md)
- Test status: [docs/TEST-REPORT.md](docs/TEST-REPORT.md)

The original course brief named Oracle. This implementation uses PostgreSQL by project decision; confirm with your mentor that this change is acceptable. PostgreSQL verification status is recorded in [docs/TEST-REPORT.md](docs/TEST-REPORT.md).
