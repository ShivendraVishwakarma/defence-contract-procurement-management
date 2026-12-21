# Defence Contract and Procurement Management (J14)

A full-stack learning project for managing fictional defence contracts, procurement requisitions, vendor evaluations, invoices, and partial payments. All sample data is fictional.

## Technology

<<<<<<< HEAD
- **Frontend:** Angular 14, TypeScript, HTML, CSS
- **Backend:** Java 25, Spring Boot 3.5, Spring Web, Spring Security, Spring Data JPA, Maven
- **Database:** PostgreSQL
=======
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
>>>>>>> 0af09a1f3bf4a35fe6ac01298e7cac971bdd8b03
