# Database design

The application uses PostgreSQL. Lookup tables hold roles, vendor categories and module statuses. Transaction tables refer to those lookups through foreign keys. Monetary amounts use INR and `NUMERIC(16,2)`; business dates use `DATE`; audit timestamps use `TIMESTAMP`.

## Tables

| Table | Purpose |
|---|---|
| `APP_ROLES` | Role codes and names. |
| `APP_USERS` | Login identity, BCrypt password hash, active flag and contact details. |
| `APP_USER_ROLES` | Many-to-many user/role relationship. |
| `VENDOR_CATEGORIES` | Vendor category lookup. |
| `VENDORS` | Fictional vendor details and category. |
| `CONTRACT_STATUSES` | Contract status lookup. |
| `CONTRACTS` | Contract details, vendor, status, dates and value. |
| `REQUISITION_STATUSES` | Requisition status lookup. |
| `PROCUREMENT_REQUISITIONS` | Requisition header and requesting user. |
| `REQUISITION_ITEMS` | Requisition line items. |
| `VENDOR_EVALUATIONS` | Vendor score and recommendation for a requisition. |
| `INVOICE_STATUSES` | Invoice status lookup. |
| `INVOICES` | Invoice header linked to a contract. |
| `PAYMENT_STATUSES` | Payment status lookup. |
| `PAYMENTS` | Payments linked to invoices; supports partial payments. |

All transaction entities use identity primary keys. `APP_USER_ROLES` has a composite primary key. Foreign keys, unique natural keys, check constraints and indexes are defined in `database/schema.sql`. The schema is normalized so invoice vendor identity is obtained through its contract rather than duplicated.

## Relationships

```mermaid
erDiagram
  APP_USERS ||--o{ APP_USER_ROLES : assigned
  APP_ROLES ||--o{ APP_USER_ROLES : grants
  VENDOR_CATEGORIES ||--o{ VENDORS : classifies
  VENDORS ||--o{ CONTRACTS : awarded
  CONTRACT_STATUSES ||--o{ CONTRACTS : tracks
  APP_USERS ||--o{ PROCUREMENT_REQUISITIONS : requests
  REQUISITION_STATUSES ||--o{ PROCUREMENT_REQUISITIONS : tracks
  PROCUREMENT_REQUISITIONS ||--|{ REQUISITION_ITEMS : contains
  PROCUREMENT_REQUISITIONS ||--o{ VENDOR_EVALUATIONS : considered_for
  VENDORS ||--o{ VENDOR_EVALUATIONS : evaluated
  APP_USERS ||--o{ VENDOR_EVALUATIONS : evaluates
  CONTRACTS ||--o{ INVOICES : billed_by
  INVOICE_STATUSES ||--o{ INVOICES : tracks
  INVOICES ||--o{ PAYMENTS : settled_by
  PAYMENT_STATUSES ||--o{ PAYMENTS : tracks
```

## Data rules

Constraints enforce required fields, unique identifiers, active flags (`Y`/`N`), positive contract and invoice totals, positive quantities and payments, non-negative unit costs, scores from 0 to 100, and valid date order. `database/seed_data.sql` includes five fictional boundary examples labeled `[EDGE-1]` through `[EDGE-5]`.

The schema script is create-only and does not drop tables. Hibernate uses `ddl-auto: validate`; it checks the schema at startup but does not create or alter tables.
