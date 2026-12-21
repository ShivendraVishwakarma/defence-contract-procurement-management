# Defence Contract and Procurement Management (J14)

A full-stack learning project for managing fictional defence contracts, procurement requisitions, vendor evaluations, invoices, and partial payments. Built with **Angular 14**, **Java 25 / Spring Boot 3.5**, and **PostgreSQL**. All sample data is fictional.

## Technology

- **Frontend:** Angular 14, TypeScript, HTML, CSS (deployable on **Vercel**)
- **Backend:** Java 25, Spring Boot 3.5, Spring Web, Spring Security, Spring Data JPA, Maven (deployable on **Render** via Docker)
- **Database:** PostgreSQL (`j14_app`), JDBC (compatible with **Render PostgreSQL**)

## Project Structure

```text
Defence-Project/
├── backend/       Spring Boot REST API, Dockerfile, and tests
├── frontend/      Angular 14 SPA and Vercel rewrite config (vercel.json)
├── database/      Reference PostgreSQL schema and seed scripts
├── docs/          API, database, test status, and deployment guides
├── render.yaml    Render Blueprint (PostgreSQL + Backend)
└── .env.example   Example environment variables
```

## Roles & Prepopulated Accounts

The application uses two roles: **`ADMIN`** (`ROLE_ADMIN`) and **`USER`** (`ROLE_USER`).

When the backend starts on a fresh PostgreSQL database, it **automatically creates all 15 tables, 13 indexes, roles, and sample data**:

| Username | Role | Default Password | Capabilities |
| :--- | :--- | :--- | :--- |
| `admin` | `ADMIN` | `Admin@123` (override with `APP_ADMIN_PASSWORD`) | Full access + **Users (Admin)** (`/users`) to create/manage `ADMIN` and `USER` accounts |
| `user` | `USER` | `User@123` (override with `APP_USER_PASSWORD`) | Access to Contracts, Procurement, Vendors, and Invoices |

## Deploy to Render + Render PostgreSQL + Vercel

See [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) for the step-by-step guide:
1. **Render:** Create a Blueprint from `render.yaml` to provision **Render PostgreSQL (`j14-postgres`)** and **Backend (`j14-backend`)**.
2. **Vercel:** Import the repo with **Root Directory** set to `frontend`. Update the backend URL in `frontend/vercel.json` if needed so `/api/*` proxies to your Render backend.

## Run Locally

### 1. Database (PostgreSQL)

Create an empty database named `j14_app` owned by `j14_app`:

```sql
CREATE ROLE j14_app LOGIN PASSWORD 'your_password';
CREATE DATABASE j14_app OWNER j14_app;
```

You do **not** need to run `schema.sql` or `seed_data.sql` manually — Spring Boot initializes the schema and seeds the prepopulated `admin` and `user` accounts automatically on startup.

### 2. Backend (Port 8080)

In PowerShell from the project root:

```powershell
$javaPath = (Get-Command java).Source
$env:JAVA_HOME = Split-Path (Split-Path $javaPath -Parent) -Parent
$env:DB_URL = 'jdbc:postgresql://localhost:5432/j14_app'
$env:DB_USERNAME = 'j14_app'
$env:DB_PASSWORD = 'your_password'
mvn.cmd -f backend/pom.xml spring-boot:run
```

*(You can also pass `DATABASE_URL=postgresql://user:password@host:port/db` directly, just like Render.)*

### 3. Frontend (Port 4200)

In a second PowerShell window:

```powershell
cd frontend
npm.cmd install
npm.cmd start
```

Open `http://localhost:4200`. Angular proxies `/api` requests to `http://localhost:8080`.

## Documentation

- Deployment guide (Render + Vercel): [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)
- API endpoints: [docs/API.md](docs/API.md)
- Database design: [docs/DATABASE.md](docs/DATABASE.md)
- Test status: [docs/TEST-REPORT.md](docs/TEST-REPORT.md)
