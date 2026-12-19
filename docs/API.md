# REST API

All endpoints use the `/api` prefix. Requests and responses use JSON. Except for health, CSRF-token, and login requests, endpoints require an authenticated session. State-changing requests require the CSRF token.

## Authentication

| Method and path | Purpose |
|---|---|
| `GET /api/health` | Liveness check; returns `{"status":"UP"}`. |
| `GET /api/auth/csrf` | Issues the CSRF cookie and returns its token. |
| `POST /api/auth/login` | Signs in with `username` and `password`; returns the profile. |
| `GET /api/auth/me` | Returns the signed-in profile. |
| `POST /api/auth/logout` | Ends the session; requires CSRF. |

Passwords are stored as BCrypt hashes. The sample users `a.sharma` and `c.mehta` have placeholder hashes in `database/seed_data.sql`; set usable passwords after seeding. There is no sign-up or user-management screen. Roles exist in the schema, but role-specific permissions are not implemented; all authenticated users can use the modules.

## Contracts

Base path: `/api/contracts`.

| Method and path | Purpose |
|---|---|
| `GET /api/contracts` | List contracts. |
| `GET /api/contracts/{id}` | Read one contract. |
| `GET /api/contracts/options` | Get vendor and contract-status choices. |
| `POST /api/contracts` | Create a contract; returns `201`. |
| `PUT /api/contracts/{id}` | Edit contract details. |
| `PATCH /api/contracts/{id}/status` | Change to an existing status. |

Creation and updates validate required fields, unique contract numbers, vendor/status references, positive value and date order. The API has no delete, approval, audit-history, upload, export or advanced-filter endpoints.

## Procurement requisitions

Base path: `/api/requisitions`.

| Method and path | Purpose |
|---|---|
| `GET /api/requisitions` | List requisitions. |
| `GET /api/requisitions/{id}` | Read a requisition and its items. |
| `GET /api/requisitions/options` | Get existing status choices. |
| `POST /api/requisitions` | Create a requisition; requester comes from the signed-in user. |
| `PUT /api/requisitions/{id}` | Edit requisition details. |
| `PATCH /api/requisitions/{id}/status` | Change to an existing status. |
| `POST /api/requisitions/{id}/items` | Add a line item. |
| `PUT /api/requisitions/{id}/items/{itemId}` | Edit a line item. |

Quantities must be positive; unit cost must be non-negative; line numbers must be positive and unique within a requisition. This module does not implement approval transitions, deletion or vendor selection.

## Vendor evaluations

Base path: `/api/vendor-evaluations`.

| Method and path | Purpose |
|---|---|
| `GET /api/vendor-evaluations` | List evaluations, newest first. |
| `GET /api/vendor-evaluations/options` | Get active vendor and requisition choices. |
| `POST /api/vendor-evaluations` | Create an evaluation for the signed-in user. |
| `PUT /api/vendor-evaluations/{id}` | Update an evaluation. |

Requests contain `requisitionId`, `vendorId`, `score` from 0 to 100, and `recommendation`. A vendor can be evaluated once per requisition.

## Invoices and payments

Base path: `/api/invoices`.

| Method and path | Purpose |
|---|---|
| `GET /api/invoices` | List invoices by due date. |
| `GET /api/invoices/options` | Get contract, invoice-status and payment-status choices. |
| `POST /api/invoices` | Create an invoice. |
| `PATCH /api/invoices/{id}/status` | Change invoice status. |
| `POST /api/invoices/{id}/payments` | Record a payment for an invoice. |

Invoice numbers and payment references must be unique. Amounts must be positive, and invoice due dates cannot precede invoice dates.

## Common responses and security

- `400`: invalid fields or references.
- `401`: no authenticated session or invalid credentials.
- `403`: missing or invalid CSRF token.
- `404`: requested contract, requisition, item, invoice or evaluation was not found.

Login uses a protected HTTP session cookie. The frontend sends it with API requests. For local development, Angular's proxy forwards `/api` to `http://localhost:8080`.
