from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
DOCX = OUT / "Defence_Contract_and_Procurement_Management_Report.docx"
PDF = OUT / "Defence_Contract_and_Procurement_Management_Report.pdf"

pages = []
def add(chapter, title, paragraphs, bullets=None, table=None):
    pages.append(dict(chapter=chapter, title=title, paragraphs=paragraphs, bullets=bullets or [], table=table))

add("CHAPTER 1  INTRODUCTION", "Project Background", [
"Defence organizations procure equipment, services, maintenance and other resources through a chain of planning, contracting, supplier assessment, invoicing and payment activities. Information spread across paper files and separate spreadsheets can make it difficult to see the current state of a request or contract. This project provides a small web-based demonstration of those connected activities.",
"The application is named Defence Contract and Procurement Management (J14). It is a learning project, not a production defence system. Its records and vendors are fictional. The goal is to demonstrate a full-stack application with a relational database, REST API, web user interface, validation and session-based sign-in.",
"The implementation uses Angular in the browser, a Java Spring Boot API and PostgreSQL for persistent data. The user interface sends JSON requests to the API. The API applies business validation and persistence rules through Spring Data JPA. PostgreSQL stores users, reference values and the procurement records."
])
add("CHAPTER 1  INTRODUCTION", "Problem Statement", [
"A small procurement office needs a consistent way to register contracts, create purchasing requisitions, compare vendor offers, and follow invoices and payments. Without a shared record, a user may have to search several files to answer basic questions: which supplier is linked to a contract, whether an invoice is due, or what status a requisition currently has.",
"The project addresses this demonstration problem by keeping the core records in one relational database and providing screens for common activities. It focuses on recording and retrieving information, checking data before saving it, and showing relationships between related records.",
"The prototype does not automate real defence approvals or provide classified-data safeguards. It is intentionally limited to fictional data and classroom demonstration."
])
add("CHAPTER 1  INTRODUCTION", "Project Objectives", [
"The primary objective is to build a working full-stack application that demonstrates a connected procurement workflow. Users can sign in, review a dashboard, maintain contract information, create requisitions with line items, record vendor evaluations, register invoices and record payments.",
"The database objective is to model the principal entities with primary keys, foreign keys, uniqueness rules and checks. The API objective is to expose the operations as REST endpoints and validate inputs. The user-interface objective is to provide Angular screens that consume those endpoints and show useful feedback.",
"A further objective is to make the project understandable to another learner through repository documentation, schema scripts, API descriptions and an honest test-status record."
])
add("CHAPTER 1  INTRODUCTION", "Scope and Boundaries", [
"Included in the current scope are session login and logout, contracts and their status, procurement requisitions and items, vendor evaluations, invoices and payments. PostgreSQL is the selected database in the current codebase. The schema and fictional sample data are provided as SQL scripts under the database directory.",
"The current scope does not include production hosting, classified information, document upload, electronic signatures, real payment processing, audit-history screens, automatic approval routing, advanced search, role-based authorization or user self-registration. Roles are represented in the schema, while current module access is available to any authenticated account.",
"The original course brief named Oracle. The repository has been changed to PostgreSQL at the learner's choice. Acceptance of this substitution is a course decision to confirm with the mentor."
])
add("CHAPTER 1  INTRODUCTION", "Intended Users", [
"The demonstration is intended for a contracts or procurement staff member reviewing and recording work, and for a project administrator showing the workflow. Seeded identities are demonstration accounts. They are not intended to represent actual employees or real defence roles.",
"A user signs in through the login screen and then uses the application modules. The procurement requester recorded on a new requisition is taken from the signed-in account by the backend. This avoids trusting a requester identity supplied by the browser for that operation.",
"The current implementation has no user-management screen. Creating, deactivating or assigning roles to accounts is a database or future-administration task."
])
add("CHAPTER 1  INTRODUCTION", "Development Approach", [
"The project is organized as a repository with distinct database, backend, frontend and documentation folders. SQL scripts describe the PostgreSQL schema and sample data. Maven manages Java dependencies and runs Spring Boot. npm manages Angular dependencies and serves the frontend during local development.",
"A typical development cycle is to update a module, run its relevant checks, review the API and UI together, and record the change with Git. The repository includes automated backend and frontend test sources; however, the test status document distinguishes checks performed before the PostgreSQL migration from checks still needed against PostgreSQL.",
"The project owner confirms that the current application works locally after the PostgreSQL schema correction. During report preparation, PostgreSQL was accepting connections and the Angular production build completed successfully. The backend was not running during this check, and Maven could not start its test suite because its local repository lock could not be opened in this shell."
])
add("CHAPTER 1  INTRODUCTION", "Technology Overview", [
"Angular 14 and TypeScript implement the single-page browser client. HTML templates describe screen structure, CSS provides presentation and Angular services perform HTTP calls. The development server proxies API paths to the local Spring Boot service.",
"Java 25 and Spring Boot 3.5 implement the REST API. Spring Web handles HTTP routes, Spring Security configures authentication and CSRF protection, Spring Validation checks request fields, and Spring Data JPA maps entities to relational tables. Maven builds and runs the backend.",
"PostgreSQL is the data store. The application uses a PostgreSQL JDBC driver, and Hibernate is configured to validate the existing schema at startup. The application configuration does not ask Hibernate to create or alter database tables."
])
add("CHAPTER 1  INTRODUCTION", "Report Organization", [
"Chapter 1 introduces the problem, objectives, scope and technologies. Chapter 2 reviews feasibility and risks. Chapter 3 records functional and non-functional requirements. Chapter 4 explains architecture, workflows and database design. Chapter 5 describes the interface and modules.",
"Chapter 6 describes implementation choices and selected code patterns. Chapter 7 documents verification status, limitations and future work. Chapter 8 lists the technical references used. Appendices provide setup commands, API route summary and a traceability view for a project demonstration.",
"The contents page uses hierarchical entries with aligned page numbers and dot leaders so a reader can locate chapters and major subsections quickly."
])

add("CHAPTER 2  FEASIBILITY STUDY", "Technical Feasibility", [
"The project is technically feasible as a classroom web application because its chosen technologies are widely used in full-stack development and are already reflected in the repository. The browser, REST API and relational database have clear boundaries, allowing each tier to be developed and explained separately.",
"The local setup requires a compatible Java Development Kit, Maven, Node.js with npm, and PostgreSQL. The README lists Java 25, Maven 3.9 or later, Node.js 16.14 or later, npm 8 and PostgreSQL 15 or later. Actual compatibility should be checked on the machine used for the demonstration.",
"A key technical risk is database schema mismatch. Hibernate uses validation mode, so the database schema must match Java entity mappings. The recorded PostgreSQL migration encountered an active_flag type mismatch, which was addressed in code and through an ALTER TABLE command; a clean post-fix startup still needs evidence."
])
add("CHAPTER 2  FEASIBILITY STUDY", "Operational Feasibility", [
"The interface groups procurement work into familiar modules, which makes the demo understandable without specialized operational training. A local demonstration can use fictional sample records and a small number of seeded accounts.",
"The workflow can be explained by navigating from a requisition to vendor assessment and contract records, then reviewing invoices and payments. The system provides record keeping and status display rather than a complete policy workflow. Users must not interpret a displayed status as an official approval.",
"Operational adoption in a real organization would require stakeholder review, security assessment, role definitions, records-retention rules, audit requirements and approved infrastructure. Those controls are outside this learner prototype."
])
add("CHAPTER 2  FEASIBILITY STUDY", "Economic Feasibility", [
"The application uses open-source development frameworks and a local PostgreSQL database. For a learning demonstration, the main cost is the developer's time and the computer used to run the services. No paid hosting or commercial database license is required for the local setup described in the repository.",
"A production cost estimate cannot be derived from this prototype. Production operation would introduce costs for hosting, monitoring, backups, security controls, support, network configuration, data migration and operational maintenance.",
"The project is therefore economically feasible for an academic proof of concept, while any operational deployment requires a separate cost and procurement review."
])
add("CHAPTER 2  FEASIBILITY STUDY", "Schedule and Resource Feasibility", [
"The work can be divided into database design, backend API implementation, frontend screens, integration and documentation. The repository already contains the main modules and scripts, so remaining work is concentrated on reliable PostgreSQL verification, UI walkthrough checks, evidence capture and final mentor review.",
"The minimum local resources are a development computer with enough memory for the Java process, Angular development server and PostgreSQL service, plus network access to localhost. A browser and terminal are required to demonstrate the application.",
"A release should reserve time for restoring a fresh database, confirming account credentials, starting services in the correct order and rehearsing the demo using the same machine and configuration."
])
add("CHAPTER 2  FEASIBILITY STUDY", "Risk Analysis", [
"The most immediate risk is that the PostgreSQL schema may still differ from the entity mappings. The mitigation is to run the backend against the actual PostgreSQL database and retain the successful startup and API results as evidence.",
"Other risks include forgotten local credentials, inconsistent sample data after truncation, environment-variable errors, and services being stopped before the demonstration. A written startup checklist and a database backup can reduce these risks.",
"Security risk is high if real sensitive defence data is entered. The demo must use fictional information only. Before any wider use, the project needs authorization, access controls, secure deployment, logging review, backup and recovery planning, and an independent security assessment."
])
add("CHAPTER 2  FEASIBILITY STUDY", "Feasibility Conclusion", [
"The project is feasible as an academic prototype and can demonstrate the core ideas of a layered web application. Its implementation provides enough functional breadth to discuss contracts, requisitions, supplier evaluation, invoices and payments.",
"The project owner reports that the PostgreSQL version and application workflow are working locally. The current check independently confirmed that PostgreSQL accepts connections and that Angular builds for production. The backend test suite could not be repeated from this shell because Maven could not open its local repository lock; this environment limitation is recorded separately from the owner's working application.",
"A mentor should also confirm that PostgreSQL is acceptable in place of Oracle because the original brief specified Oracle."
])

add("CHAPTER 3  REQUIREMENTS", "Hardware and Software Requirements", [
"The application is intended to run on a developer workstation that can run the database service, Java backend, Angular development server and a modern web browser. The project does not define a tested minimum processor, memory or disk capacity, so this report does not invent numeric hardware minimums.",
"The software versions below are taken from the repository setup documentation and project manifests. Java 25 and PostgreSQL are required by the current backend setup; Angular and Node.js provide the frontend development environment.",
"Internet access is needed when downloading dependencies for the first time. The three local application components communicate through localhost during development."
], table=[("Component","Requirement in repository"),("Java","JDK 25"),("Build tool","Maven 3.9 or later"),("Frontend runtime","Node.js 16.14 or later; npm 8"),("Frontend framework","Angular 14; TypeScript"),("Database","PostgreSQL 15 or later"),("Browser","Modern browser with JavaScript enabled")])
add("CHAPTER 3  REQUIREMENTS", "Stakeholders and User Classes", [
"The primary stakeholder is the learner demonstrating the application. The mentor evaluates whether the software meets the educational brief and whether the design, implementation and report are understandable. A procurement user is represented as the application user who records or reviews transactions.",
"The current application has authenticated users and role records in the database. However, role-based permissions are not implemented in the API. Consequently, the report describes roles as stored data, not as enforced permissions.",
"This distinction matters for requirements traceability: a future requirements statement should not claim that only a particular role can approve a contract unless the application actually enforces that rule."
])
add("CHAPTER 3  REQUIREMENTS", "Functional Requirements", [
"The system shall allow a user to log in and log out using a username and password. It shall provide a health endpoint and a CSRF-token endpoint needed by the session-security flow. It shall allow an authenticated user to view the current profile.",
"The system shall list, view, create and update contract records and change a contract to an existing status. It shall list and view requisitions, create and update requisition headers, change status and add or edit line items.",
"The system shall list vendor evaluations and allow an authenticated user to create or update an evaluation. It shall list invoices, create an invoice, change its status, and record one or more payments. Lookup options are supplied for forms."
])
add("CHAPTER 3  REQUIREMENTS", "Data Validation Requirements", [
"Contract creation and updates validate required values, contract-number uniqueness, vendor and status references, positive contract value and date ordering. Requisition item validation requires positive quantities and line numbers, non-negative unit cost, and unique line numbers within the requisition.",
"Vendor evaluation scores are limited to the range 0 through 100, and a vendor may be evaluated once for a given requisition. Invoice numbers and payment references are unique. Invoice dates must be valid, the due date cannot precede the invoice date, and invoice and payment amounts must be positive.",
"The database defines additional constraints so data integrity is enforced beyond the browser. Application validation improves the error response; database constraints protect stored relationships and key values."
])
add("CHAPTER 3  REQUIREMENTS", "Non-Functional Requirements", [
"Usability: pages should show the current record state, provide clear form labels and report validation errors in understandable language. Maintainability: modules should keep related controller, service, repository, model and UI code together.",
"Data integrity: relational constraints should prevent broken references and invalid business values. Security: password values should be stored as BCrypt hashes, sessions should use protected cookies, and state-changing browser requests should include a CSRF token.",
"Portability: local setup instructions should identify required software and configuration. Performance and availability targets have not been specified or load-tested, so this report does not claim response-time or uptime guarantees."
])
add("CHAPTER 3  REQUIREMENTS", "Security Requirements and Limits", [
"The API uses Spring Security for the session-based login flow. The API documentation states that passwords are stored as BCrypt hashes. The backend sets an HTTP-only session cookie with SameSite=Lax and requires CSRF protection for state-changing requests.",
"Endpoints other than health, CSRF and login require authentication. The current API documentation states that all authenticated users can access the modules because role-specific permissions are not implemented. The demo therefore must not be presented as a complete authorization solution.",
"The system is not cleared for classified or sensitive operational information. A production implementation would need a formal threat model, stronger identity controls, authorization policy, secret management, transport security, audit logging, secure backups and deployment review."
])
add("CHAPTER 3  REQUIREMENTS", "Use Case Model", [
"The main actor is an authenticated application user. The actor signs in, reviews the dashboard, manages contracts, prepares requisitions, records line items, evaluates vendors and processes invoice and payment information. A visitor can request the health status and obtain a CSRF token before attempting sign-in.",
"The database supports user and role relationships, but administration of accounts is not exposed through the web interface. Account creation and password maintenance are setup operations in the current demo, and the repository documents seeded sample identities.",
"The use case boundary excludes approval automation, external vendor portals, bank connectivity, procurement-market integrations and document-signing services."
], bullets=["Visitor: request service health and sign in.","Authenticated user: view and maintain the included procurement records.","Database administrator: provision the local schema and demo account credentials outside the UI."])
add("CHAPTER 3  REQUIREMENTS", "Requirement Traceability", [
"Traceability links the learning brief to application modules and verification evidence. Contract repository requirements map to the contract API and Angular contract screens. Procurement planning maps to requisition headers and their line items. Vendor evaluation maps to the score and recommendation records. Invoice and payment processing maps to invoice status and payment records.",
"Security requirements map to the authentication controller, Spring Security configuration, CSRF endpoint, BCrypt password handling and HTTP session cookie settings. Database requirements map to the SQL schema, its lookup tables and relational constraints.",
"Verification status must remain explicit. The owner confirms the application is working locally, and the current environment check confirmed the PostgreSQL service and frontend production build. Earlier automated and live Oracle checks are historical and are not used as evidence for PostgreSQL. The backend automated suite could not be relaunched in this shell because Maven could not open a file lock in its local artifact repository."
], table=[("Requirement area","Implementation evidence"),("Contracts","Contract REST controller, service, repository and Angular screens"),("Requisitions","Requisition API, header and item persistence, Angular forms"),("Vendor assessment","Vendor evaluation API, score and recommendation"),("Billing","Invoice and payment API and relational records"),("Persistence","PostgreSQL schema and seed scripts; Hibernate validate mode")])

add("CHAPTER 4  SYSTEM DESIGN", "System Architecture", [
"The application follows a three-tier design. The presentation tier runs in the browser as an Angular single-page application. The application tier is a Spring Boot service exposing REST endpoints. The data tier is a PostgreSQL relational database.",
"The frontend communicates with the API over HTTP using JSON. During local development, Angular's proxy forwards /api requests to http://localhost:8080. The API uses repositories and JPA entities to read and write PostgreSQL records.",
"This separation allows the browser to focus on interaction, the backend to enforce application rules and security, and the database to enforce persistent integrity. The tiers are developed and started separately in the local setup."
])
add("CHAPTER 4  SYSTEM DESIGN", "Context and Data Flow", [
"At the system boundary, the authenticated user enters data through Angular screens. The browser sends an HTTP request to the Spring Boot API. The API validates identity and request data, applies the relevant business operation and asks the repository layer to persist changes.",
"PostgreSQL returns the result to the backend, which maps the result to a response object. The API serializes it as JSON and Angular updates the visible page. For a rejected request, the API returns an appropriate status and message and the UI presents feedback.",
"Login establishes a session. The frontend obtains a CSRF token and sends it with state-changing requests. The API checks the session and token before allowing the operation."
], bullets=["User → Angular screen → HTTP/JSON request.","Spring Security and controller → service validation → JPA repository.","PostgreSQL result → API response → updated Angular view."])
add("CHAPTER 4  SYSTEM DESIGN", "Module Decomposition", [
"The backend groups source code by domain: authentication, contracts, requisitions, vendor evaluations, invoices, and user data. Domain controllers expose HTTP routes; services contain use-case logic; repositories perform persistence. Request and response models separate the API contract from persistent entities.",
"The Angular application similarly separates feature screens and services. Contract, requisition, vendor-evaluation and invoice areas contain their models and HTTP operations, while shared authentication code manages identity and route protection.",
"The database contains shared lookup tables and transaction tables. A contract references a vendor and contract status. A requisition references its requester and status and owns items. Evaluation connects a requisition and vendor. An invoice references a contract and has payments."
])
add("CHAPTER 4  SYSTEM DESIGN", "Authentication Sequence", [
"A browser first requests a CSRF token from the API. It then submits a login request with the username and password. Spring Security verifies the credentials and establishes an authenticated session using a session cookie. The frontend can request the current profile to confirm the signed-in identity.",
"For a state-changing operation, Angular includes the session cookie and CSRF token. The backend rejects a request without an authenticated session or with a missing/invalid token. Logout is also a state-changing request and requires CSRF protection.",
"This flow is appropriate to explain as a local demonstration. It does not by itself establish enterprise identity, multi-factor authentication or complete authorization by job role."
])
add("CHAPTER 4  SYSTEM DESIGN", "Contract Workflow Design", [
"The contract workflow begins with a contract record containing a unique contract number, a vendor reference, status, dates and a value. A user can list records, open one record, create a new record or update details. Status changes select from an existing lookup status.",
"The API checks that required values are present, the number is unique, the vendor and status exist, the value is positive and date ordering is valid. Foreign keys keep the vendor and status references valid after the record is saved.",
"The current API does not implement a formal approval lifecycle, contract deletion, file attachments, audit-history view or advanced search. These are future extensions, not completed features."
])
add("CHAPTER 4  SYSTEM DESIGN", "Requisition Workflow Design", [
"A requisition represents a request to procure goods or services. Its header stores summary information, requester and status. One or more requisition item records store the requested line number, item description, quantity and unit cost.",
"When a user creates a requisition, the backend takes the requester from the authenticated profile. The user can add or edit line items through endpoints scoped to the requisition. Validation prevents invalid quantities, unit costs and duplicate line numbers.",
"The current module can change to an existing status but does not implement a policy-driven approval chain, requisition deletion or vendor selection at requisition level."
])
add("CHAPTER 4  SYSTEM DESIGN", "Vendor Evaluation Workflow", [
"Vendor evaluations record a score and recommendation for a vendor considered for a requisition. The evaluation connects to both the vendor and the requisition and records the evaluating user. Option endpoints provide active vendors and requisitions for form selections.",
"The score range is 0 to 100. A uniqueness rule prevents the same vendor from being evaluated twice for a requisition. The API supports listing, creation and update of evaluations.",
"The score is a recorded assessment, not an automatic award decision. The application does not define weighted criteria, evidence attachments, conflict declarations or a formal evaluation committee approval."
])
add("CHAPTER 4  SYSTEM DESIGN", "Invoice and Payment Workflow", [
"An invoice is linked to a contract and has an invoice number, issue and due dates, amount, and status. The invoice module provides list and option data, creates an invoice and changes its status. The supplier identity can be obtained through the linked contract rather than duplicated on the invoice.",
"Payments are separate records linked to invoices. This supports multiple payment entries against one invoice, including partial payments. Payment references are unique, and payment amounts must be positive.",
"The module records payment information; it does not connect to a bank or move funds. Reconciliation, tax handling, currency conversion and automatic detection of overpayment are not claimed as implemented."
])
add("CHAPTER 4  SYSTEM DESIGN", "Entity Relationship Design", [
"The relational model uses lookup tables for roles, vendor categories, contract statuses, requisition statuses, invoice statuses and payment statuses. User-role membership is a junction table with a composite key. This separates reusable reference values from transactional data.",
"Vendors are classified by category. Contracts reference vendors and contract statuses. Requisitions reference users and requisition statuses, and each requisition has item rows. Vendor evaluations connect users, vendors and requisitions. Invoices reference contracts and statuses, and payments reference invoices and payment statuses.",
"Primary and foreign keys express identity and relationships. Unique natural keys protect identifiers such as usernames, contract numbers, invoice numbers and payment references. Check constraints enforce allowed ranges and positive amounts."
])
add("CHAPTER 4  SYSTEM DESIGN", "Normalization and Integrity", [
"The schema separates entities that have independent identity and lifecycle. Lookup descriptions are stored once and referenced by transaction rows. User role assignments are represented by a join table rather than repeated role text. Requisition line items are stored as rows rather than a repeating group inside the header.",
"Invoice supplier identity is derived through the contract relationship, avoiding a duplicate vendor field that could disagree with the contract. A payment belongs to an invoice, so invoice data is not repeated in payment records.",
"Foreign keys and checks make invalid references and out-of-range values harder to store. Normalization reduces update anomalies while indexes support common joins and lookups."
])
add("CHAPTER 4  SYSTEM DESIGN", "Database Tables", [
"The current PostgreSQL schema contains 16 application tables. Core identity tables are APP_USERS, APP_ROLES and APP_USER_ROLES. Supplier classification uses VENDOR_CATEGORIES and VENDORS. The transaction workflow uses CONTRACTS, PROCUREMENT_REQUISITIONS, REQUISITION_ITEMS, VENDOR_EVALUATIONS, INVOICES and PAYMENTS.",
"Status lookups are stored separately for contracts, requisitions, invoices and payments. This allows the transaction to reference a valid status row and makes the allowed status list available to forms.",
"Amounts use NUMERIC(16,2) in INR, business dates use DATE, and audit timestamps use TIMESTAMP. Identity keys are used for transaction entities, while the join between users and roles uses a composite primary key."
], table=[("Table group","Tables"),("Identity","APP_USERS, APP_ROLES, APP_USER_ROLES"),("Vendors","VENDOR_CATEGORIES, VENDORS"),("Contracts","CONTRACT_STATUSES, CONTRACTS"),("Procurement","REQUISITION_STATUSES, PROCUREMENT_REQUISITIONS, REQUISITION_ITEMS"),("Evaluation","VENDOR_EVALUATIONS"),("Billing","INVOICE_STATUSES, INVOICES, PAYMENT_STATUSES, PAYMENTS")])
add("CHAPTER 4  SYSTEM DESIGN", "API Design Principles", [
"The API uses a common /api prefix and HTTP methods that reflect the operation. GET retrieves data, POST creates records, PUT replaces editable details and PATCH changes a smaller part such as a status. Create operations return a created response where documented.",
"Controllers accept request models and return response models. Validation errors are reported as client errors, missing records as not found, missing authentication as unauthorized, and CSRF failures as forbidden. Domain exception handlers keep common response behavior consistent.",
"The frontend uses JSON services and a local proxy. The API documentation is the reference for routes and limitations; it does not claim capabilities such as deletion or workflow approval that are absent from the implemented endpoints."
])
add("CHAPTER 4  SYSTEM DESIGN", "Deployment Design", [
"For local development, PostgreSQL runs as a database service, Spring Boot listens on port 8080, and Angular's development server listens on port 4200. The browser opens the Angular URL and API calls are proxied to Spring Boot.",
"Database connection settings can be supplied using DB_URL, DB_USERNAME and DB_PASSWORD. The configuration defaults to a local j14_app database and does not contain a non-empty password. The developer sets the password in the terminal environment before starting the backend.",
"This is a local topology, not a production deployment design. A hosted environment would need managed configuration, HTTPS, network restrictions, secret storage, monitoring and backup services."
])

add("CHAPTER 5  USER INTERFACE", "Interface Overview", [
"The frontend is an Angular single-page application. Routes lead to the login page and to authenticated feature areas. Feature components pair TypeScript behavior with HTML templates and CSS styles. Services keep HTTP communication separate from the visible page logic.",
"The modules represent the main project functions: dashboard, contracts, requisitions, vendor evaluations and invoices. Authentication is shared across those areas. Angular's route guard prevents unauthenticated navigation into protected views.",
"The UI is a client of the API, not a separate source of business truth. The backend validates requests even when the browser also checks form fields."
])
add("CHAPTER 5  USER INTERFACE", "Login Screen", [
"The login screen collects a username and password and sends them through the shared authentication service. On success, the application stores the signed-in profile in its client state and navigates to a protected view. On failure, the user receives an error message.",
"The session cookie is managed by the browser and marked HTTP-only by the backend configuration. The frontend must obtain and send the CSRF token for protected state-changing calls. Passwords should not be placed in screenshots or report examples.",
"The interface does not provide public account registration or a password reset flow. Demo account setup is described in the repository README and should be completed before the presentation."
])
add("CHAPTER 5  USER INTERFACE", "Dashboard", [
"The dashboard is the application landing area after authentication. It provides a way to orient the user and reach the principal modules. The screens should be demonstrated with seeded fictional records so each section has context.",
"Dashboard figures should be understood as a view of the current demo dataset. No claim is made about analytical forecasting, procurement optimization or official financial reporting.",
"A useful demonstration sequence is to sign in, inspect the dashboard, open contracts, create or review a requisition and its items, view vendor evaluations, and finish by reviewing an invoice and payment record."
])
add("CHAPTER 5  USER INTERFACE", "Contract Screens", [
"The contract list provides a way to review existing contracts and open a record. The contract form captures fields required by the API, including a unique number, vendor, status, dates and value. The detail view provides a focused view of one selected contract.",
"Form choices are populated from API options so vendor and status references correspond to database records. The backend remains responsible for validating those values and ensuring uniqueness.",
"The current design supports creating, editing and changing status. It does not provide a delete control, attachment repository or approval timeline."
])
add("CHAPTER 5  USER INTERFACE", "Requisition Screens", [
"The requisition list lets an authenticated user review requests. A detail screen shows the header and its associated line items. A form captures a request summary and status while the backend assigns the requester from the session.",
"Line-item operations add or edit descriptions, quantities, unit costs and line numbers. The detail page can present each item and its values in the context of its parent requisition.",
"The module records requisition state but does not implement an approval chain. A demonstration should explain status as a stored value and avoid implying that a status transition is an authorized procurement decision."
])
add("CHAPTER 5  USER INTERFACE", "Vendor Evaluation Screen", [
"The vendor evaluation screen presents existing assessments and provides form choices for eligible vendors and requisitions. An evaluation records a numeric score and a recommendation. It is associated with the current authenticated evaluator.",
"The validation range helps prevent accidental scores outside zero through one hundred. The uniqueness rule prevents duplicate vendor assessment rows for the same requisition.",
"This screen demonstrates structured comparison data. It does not calculate an award winner, enforce a scoring rubric or replace a committee decision."
])
add("CHAPTER 5  USER INTERFACE", "Invoice and Payment Screens", [
"Invoice views show invoice records and their contract relationship. Creation uses options for contracts and status values. A status operation updates the invoice status through the API.",
"A payment operation records a payment against the invoice with amount, reference and status. Because the data model permits multiple payments, the records can represent partial settlement.",
"The project should be presented as record tracking only. It does not issue payments, connect to a financial institution or calculate a complete accounts-payable ledger."
])
add("CHAPTER 5  USER INTERFACE", "Accessibility and Usability Notes", [
"A clear form should associate each visible label with its input and give validation feedback near the relevant field. Status values and buttons should be understandable without relying only on color. Keyboard use should be checked during the final UI walkthrough.",
"The codebase contains component templates and styles for each feature. A complete accessibility audit has not been recorded, so accessibility compliance should not be claimed without testing against the intended standard.",
"For a mentor presentation, use readable browser zoom, a prepared account and realistic fictional records. Keep personal passwords and database credentials out of visible windows and screenshots."
])

add("CHAPTER 6  IMPLEMENTATION", "Backend Structure", [
"The backend Maven project is identified as defence-procurement-api. The main application uses Spring Boot and is organized into domain packages. The usual request path begins at a controller, continues through a service and repository, and maps to a PostgreSQL entity.",
"Spring Web provides REST support. Spring Data JPA provides repository abstractions. Spring Security and Spring Validation provide security and request-validation capabilities. The PostgreSQL JDBC driver is included at runtime, and Spring Boot Test plus Spring Security Test support automated tests.",
"The application configuration sets Hibernate ddl-auto to validate. This choice expects schema scripts to be applied explicitly and avoids automatic schema mutation during normal application startup."
])
add("CHAPTER 6  IMPLEMENTATION", "Frontend Structure", [
"The Angular project is named defence-procurement-ui and uses Angular 14 with TypeScript 4.7. The app module registers components, services and routing. Feature-specific folders keep contracts, requisitions, vendor assessments and invoices together.",
"Services encapsulate HTTP calls and models describe data used by screens. Shared authentication code manages login state and guarded navigation. Templates define HTML and CSS controls their appearance.",
"Angular CLI scripts provide local serving, production build, watch mode and unit test execution. The README shows npm commands for launching the development server."
])
add("CHAPTER 6  IMPLEMENTATION", "PostgreSQL Connection", [
"Spring Boot obtains its JDBC connection from the application datasource settings. DB_URL selects the database address, DB_USERNAME selects the login and DB_PASSWORD supplies the secret. The defaults point to localhost and the j14_app database, while the password is blank unless supplied at startup.",
"The PostgreSQL driver is packaged as a runtime Maven dependency. Hibernate checks entity mappings against the existing schema. The developer first creates the database, loads schema.sql and seed_data.sql, and sets account passwords before the application is useful.",
"Credentials should be supplied through the local process environment and should not be committed in source control."
])
add("CHAPTER 6  IMPLEMENTATION", "Schema Creation and Seed Data", [
"The database/schema.sql script creates the normalized application tables, constraints and indexes in a transaction. It is create-only and is intended for a fresh database; it does not drop existing tables. The seed_data.sql script inserts lookup values and fictional sample records.",
"The seed accounts contain placeholder password hashes. The repository README explains that the learner sets local passwords after loading seed data using PostgreSQL's pgcrypto extension. A real password must not be copied into the repository or report.",
"The seed dataset is a demo dataset. It should be reset only with a deliberate backup or on a fresh database because truncation removes records."
])
add("CHAPTER 6  IMPLEMENTATION", "Input Validation and Errors", [
"Request models and validation annotations can reject missing or malformed values before persistence. Domain services check business conditions that require database lookups, such as referenced records and unique identifiers. Database constraints provide a final integrity boundary.",
"The API uses common error categories: bad request for invalid data, unauthorized for missing or invalid authentication, forbidden for CSRF failure and not found for absent records. Exception handlers convert expected failures into HTTP responses.",
"Error messages should avoid exposing internal SQL, stack traces or credentials. The server configuration does not include application error messages in responses."
])
add("CHAPTER 6  IMPLEMENTATION", "Authentication Implementation", [
"Authentication uses a username and password request. Passwords are compared as BCrypt hashes, then a protected session represents the signed-in state. A profile endpoint supplies the frontend with the current user information.",
"CSRF is part of the session design. The browser requests a token and supplies it for state-changing calls. Session cookies are HTTP-only and SameSite=Lax in the application configuration.",
"Account administration is not included in the web UI. Demo credential setup is therefore a database preparation step, which should be rehearsed before presenting."
])
add("CHAPTER 6  IMPLEMENTATION", "Sample API Request Flow", [
"A contract creation request begins in the Angular form. The service sends JSON to POST /api/contracts. The API validates the session, CSRF token and request body, then checks referenced vendor and status records and contract number uniqueness.",
"If the request is valid, the service persists a contract entity and returns a created response. Angular can then refresh the list or navigate to the detail view. If the request is invalid, a client error is returned for display.",
"The same separation applies to requisition items, evaluations, invoices and payments. The documented API paths and limits are listed in Appendix B."
])
add("CHAPTER 6  IMPLEMENTATION", "Selected Data Integrity Rules", [
"Relational foreign keys prevent contracts from referencing nonexistent vendors or statuses, requisitions from referencing nonexistent users or statuses, and payments from referencing nonexistent invoices. Unique constraints protect natural identifiers from duplication.",
"Check constraints restrict active flags to Y/N, contract and invoice values to positive amounts, item quantities and payments to positive values, unit costs to non-negative values, and evaluation scores to the defined range. Dates are checked for valid ordering where appropriate.",
"These rules are especially valuable when multiple clients interact with the API because they do not rely exclusively on one browser form."
])
add("CHAPTER 6  IMPLEMENTATION", "Source Control and Team Workflow", [
"The project brief expects Git-based team development using feature branches, pull requests, code review and tagged releases. A clean repository history helps reviewers understand incremental changes and associate a release with a known application state.",
"A typical contribution should use a focused branch, include the relevant source and documentation, pass the appropriate checks, and be reviewed before merging. Secrets, local database dumps and generated dependency folders should remain outside commits.",
"This report does not assert that a formal pull-request review or tagged release has already occurred. Those activities should be recorded if they are completed as part of the course."
])
add("CHAPTER 6  IMPLEMENTATION", "Local Startup Configuration", [
"The local environment has three services: PostgreSQL, Spring Boot and Angular. PostgreSQL should be running and contain the schema and seed records. The backend receives its database connection values through environment variables and listens at port 8080.",
"Angular runs from the frontend directory and serves port 4200. Its proxy routes /api requests to the backend. The learner visits the Angular URL in a browser and signs in using the prepared demo account.",
"The two application terminals must remain open during a normal local demo. The database service must remain running as well. A startup checklist is included in Appendix A."
])
add("CHAPTER 6  IMPLEMENTATION", "Implementation Limitations", [
"The project is a functional prototype with a constrained scope. User administration, role-specific access, approval workflows, audit trails, file uploads, export, advanced filtering, vendor self-service and external payment connectivity are not implemented as complete features.",
"The database technology differs from the original course brief, which specified Oracle. The learner chose PostgreSQL for a simpler local setup. Mentor acceptance should be obtained before presenting the technology substitution as satisfying the original requirement.",
"The owner confirms that the application works after the PostgreSQL correction. During this report check, PostgreSQL was accepting connections and Angular compiled successfully. The API process was stopped at the time of inspection, and Maven tests could not be relaunched because the local artifact repository lock was unavailable in this shell."
])

add("CHAPTER 7  TESTING AND EVALUATION", "Verification Strategy", [
"Verification should cover unit-level business rules, controller responses, authentication and a full browser-to-database path. Backend tests should validate service logic and API behavior. Frontend tests should verify component and service behavior. Integration checks should use PostgreSQL, not an earlier Oracle database.",
"A manual walkthrough should cover valid login, rejected login, contract list and creation, requisition with items, vendor evaluation, invoice creation and payment entry. Negative checks should cover invalid amounts, duplicate identifiers, missing references, unauthorized access and missing CSRF.",
"Every result should record the command or user action, environment, date, expected outcome and actual outcome. A test should be marked passed only when there is current evidence."
])
add("CHAPTER 7  TESTING AND EVALUATION", "Current Test Evidence", [
"The repository contains Java test sources for authentication, contracts, requisitions, invoices and vendor evaluation. Angular component and service test sources are also present. Prior project notes report earlier passing backend tests and Angular checks from before the PostgreSQL migration.",
"The PostgreSQL schema and sample data were loaded in the local environment. An initial backend attempt reached PostgreSQL but failed Hibernate validation because APP_USERS.ACTIVE_FLAG was CHAR(1) while the Java mapping expected VARCHAR(1). The code and schema mapping were corrected and the existing columns were altered.",
"The project owner confirms that the application works after this correction. For this report, the PostgreSQL 19 service was running and accepted connections, and the Angular production build completed successfully. The API was not running on port 8080 during the check. Maven tests could not be repeated because Maven failed to open a lock file in its local artifact repository before the tests started."
])
add("CHAPTER 7  TESTING AND EVALUATION", "Test Case Plan", [
"The following planned cases provide a compact acceptance checklist. They must be executed and their actual outcomes recorded before the project is described as fully verified. Cases should run against a known test database, with fictional records and no sensitive data.",
"Automated tests and manual browser checks complement each other. A successful compilation alone does not confirm correct authentication, database mappings, or complete user workflows.",
"After each run, the developer should update docs/TEST-REPORT.md with actual output and identify the database used."
], table=[("ID","Scenario","Expected result"),("T01","Backend starts against PostgreSQL","Startup completes and schema validation passes"),("T02","Valid session login","Profile returned and protected view opens"),("T03","Invalid login","401 response; no authenticated session"),("T04","Create valid contract","Created response and record appears"),("T05","Invalid contract value/date","Request rejected; no invalid row stored"),("T06","Create requisition with item","Header and line item persist"),("T07","Evaluation score outside 0–100","Request rejected"),("T08","Create invoice and payment","Both records link to expected parent"),("T09","Mutation without CSRF","Request rejected"),("T10","Unauthenticated module request","Request rejected")])
add("CHAPTER 7  TESTING AND EVALUATION", "Acceptance Criteria", [
"The project owner confirms that the local application is working. For a repeatable presentation, PostgreSQL should accept the application connection, Hibernate should validate the schema, the API health endpoint should respond, and login should succeed with a prepared local demo account. A clean startup log should be captured without including secrets.",
"Core scenarios should complete from the browser, and the resulting records should be visible through the UI or a read-only database query. Invalid values and unauthorized requests should be rejected as expected.",
"Documentation should match the actual version, the mentor should accept the PostgreSQL substitution, and the presenter should distinguish working features from future work."
])
add("CHAPTER 7  TESTING AND EVALUATION", "Evaluation Against Objectives", [
"The repository implements the main structural objectives: an Angular frontend, a Spring Boot REST backend, a normalized PostgreSQL schema and modules for contracts, procurement requests, vendor evaluations, invoices and payments. Documentation explains setup, APIs and database tables.",
"The project provides a useful educational case for relational modeling, request validation, session security, API design and integration between frontend and backend. It also demonstrates why a database migration requires validating entity types and running current integration checks.",
"The objective of a verified PostgreSQL demo remains conditional until the post-fix startup and browser flows are executed. The objective of meeting the original Oracle technology requirement is not met unless the mentor accepts PostgreSQL as a substitution."
])

add("CHAPTER 8  CONCLUSION", "Conclusion", [
"Defence Contract and Procurement Management is a full-stack academic prototype for tracking connected procurement records. It combines a browser client, REST API and relational storage to demonstrate the central workflows identified in the project brief.",
"The implementation contains meaningful domain modules and database constraints. It is suitable for explaining how an Angular application can communicate with a Spring Boot API and how relational relationships support contracts, requisitions, evaluations, invoices and payments.",
"The project owner confirms that the PostgreSQL version is working locally. The current environment check independently confirmed PostgreSQL availability and a successful Angular production build; backend automated tests could not be relaunched because Maven's local artifact lock was unavailable. The system is not a production defence information system."
])
add("CHAPTER 8  CONCLUSION", "Future Enhancements", [
"Near-term work should verify clean PostgreSQL startup, run current backend and frontend checks, and complete the primary browser workflows. The project should add screenshots and actual test evidence after observing the application in its current state.",
"Functional extensions could include user administration, enforced roles and permissions, configurable approval transitions, audit history, document attachments, advanced filters, CSV/PDF export, notifications and vendor comparison criteria.",
"Operational extensions would require secure deployment, transport encryption, centralized secrets, monitoring, backup and recovery, formal security review, accessibility evaluation and performance testing. Each should be planned with mentor and stakeholder approval."
])
add("CHAPTER 8  CONCLUSION", "Learning Outcomes", [
"The project brings together relational design, foreign keys and constraints, REST endpoint design, Java service layering, Angular components, session-based authentication and Git-based collaboration. It also provides a concrete example of how configuration and schema differences can break application startup.",
"The migration to PostgreSQL emphasizes the value of repeatable SQL scripts and explicit validation. It also shows why old test results must be labeled with their environment and database rather than reused as evidence for a new configuration.",
"A polished academic submission pairs the implementation with truthful documentation, a repeatable demo procedure and a clear explanation of completed work and remaining limits."
])

add("CHAPTER 9  REFERENCES", "Project and Technology References", [
"The following project files were consulted to describe the current implementation. Repository content is the source of truth for module scope and local setup as reviewed for this report.",
"Technology references identify the frameworks used by the source. Consult the matching documentation versions when implementing future changes because framework behavior and support status can change over time.",
"The report does not reproduce the GreenGrid reference PDF's project content. That PDF was used only to guide the academic report structure and typography."
], bullets=["Project README.md — stack, PostgreSQL setup and local run instructions.","docs/API.md — endpoint paths, security behavior and API limitations.","docs/DATABASE.md — table descriptions, relationships and integrity rules.","docs/TEST-REPORT.md — migration history and verification status.","Spring Boot reference documentation: https://docs.spring.io/spring-boot/.","Angular documentation: https://angular.dev/.","PostgreSQL documentation: https://www.postgresql.org/docs/.","Jakarta Persistence specification and Spring Data JPA reference documentation."])
add("APPENDIX A", "Local Demonstration Checklist", [
"Use this checklist shortly before the presentation. It describes the repository's local development arrangement and does not require a public deployment. Complete the PostgreSQL check first; if the backend fails, show the actual error rather than presenting an unverified screen as a live PostgreSQL demo.",
"Open separate PowerShell windows for backend and frontend. Keep PostgreSQL running as a Windows service. Use a prepared demo password locally; do not paste it into Git, the report, or a screenshot.",
"After the demo, stop the application servers with Ctrl+C. The PostgreSQL service may remain running according to the machine's normal settings."
], bullets=["Start or confirm the PostgreSQL service is running.","Confirm the j14_app database has schema and fictional seed data.","Set DB_URL, DB_USERNAME and DB_PASSWORD in the backend terminal.","From the project root, run: mvn.cmd -f backend/pom.xml spring-boot:run.","In another terminal, enter frontend and run: npm.cmd start.","Open http://localhost:4200 and sign in with the prepared demo account.","Check the API and browser workflows; capture clean, current screenshots.","Keep credentials and database administration tools out of presentation capture."])
add("APPENDIX B", "REST Endpoint Summary", [
"All routes use /api. The following inventory summarizes the REST surface documented in docs/API.md. Except for health, CSRF and login, the endpoints require an authenticated session. State-changing calls require a CSRF token.",
"The list is intentionally limited to implemented operations. There is no sign-up, user administration, delete endpoint, approval engine, upload or advanced search endpoint documented for the current version.",
"Use the API documentation in the repository for request fields and response details."
], table=[("Area","Methods and route patterns"),("Authentication","GET /health, GET /auth/csrf, POST /auth/login, GET /auth/me, POST /auth/logout"),("Contracts","GET /contracts, GET /contracts/{id}, GET /contracts/options, POST /contracts, PUT /contracts/{id}, PATCH /contracts/{id}/status"),("Requisitions","GET /requisitions, GET /requisitions/{id}, GET /requisitions/options, POST /requisitions, PUT /requisitions/{id}, PATCH /requisitions/{id}/status"),("Items","POST /requisitions/{id}/items, PUT /requisitions/{id}/items/{itemId}"),("Evaluations","GET /vendor-evaluations, GET /vendor-evaluations/options, POST /vendor-evaluations, PUT /vendor-evaluations/{id}"),("Invoices","GET /invoices, GET /invoices/options, POST /invoices, PATCH /invoices/{id}/status, POST /invoices/{id}/payments")])
add("APPENDIX C", "Database Relationship Summary", [
"The relational design centers on contracts and procurement transactions. Each relationship is enforced by database foreign keys where applicable. This compact summary supplements the entity relationship description in Chapter 4 and the schema in database/schema.sql.",
"The sample data is fictional. It is appropriate for coursework and demonstration only. Database account credentials are separate from application login credentials.",
"The schema uses PostgreSQL identity columns, standard relational constraints, numeric types for money and date fields for business dates."
], table=[("Parent","Child","Relationship purpose"),("APP_USERS","APP_USER_ROLES","User role assignments"),("APP_ROLES","APP_USER_ROLES","Role membership"),("VENDOR_CATEGORIES","VENDORS","Vendor classification"),("VENDORS","CONTRACTS","Contract supplier"),("APP_USERS","PROCUREMENT_REQUISITIONS","Request owner"),("PROCUREMENT_REQUISITIONS","REQUISITION_ITEMS","Requested line items"),("PROCUREMENT_REQUISITIONS + VENDORS","VENDOR_EVALUATIONS","Assessment per request and vendor"),("CONTRACTS","INVOICES","Invoice against contract"),("INVOICES","PAYMENTS","One invoice may have payment rows")])
add("APPENDIX D", "Glossary", [
"The terms below are used consistently throughout the report. They describe the project prototype and should not be interpreted as a formal defence procurement policy glossary.",
"In this application, a record may be stored with a status without being approved under a real organizational delegation. Users should distinguish software state from legal or operational authorization.",
"The glossary is included to make the report easier to review for readers who are new to full-stack application development."
], table=[("Term","Meaning in this project"),("API","HTTP interface used by Angular to communicate with Spring Boot"),("Contract","Record of an agreement with vendor, value, dates and status"),("CSRF","Protection against forged state-changing browser requests"),("JPA","Java persistence mapping between objects and relational tables"),("PostgreSQL","Relational database selected for this implementation"),("Requisition","Request record with one or more requested items"),("REST","HTTP-oriented API design using resources and methods"),("Session","Server-recognized signed-in browser state"),("Vendor evaluation","Score and recommendation recorded for a vendor and request")])
add("APPENDIX E", "Requirement and Module Traceability", [
"This matrix provides a quick review path from the project brief to the application areas. Verification evidence must be added from a current PostgreSQL run before marking an item fully demonstrated.",
"The modules are present in the repository, but functionality is not equivalent to complete enterprise workflow support. The notes in this table reflect the narrower implemented scope.",
"Use the table during mentor review to identify both what the project demonstrates and what is intentionally deferred."
], table=[("Brief objective","Project component","Current boundary"),("Contract repository","Contract API and screens","CRUD-like create, read, update and status; no delete or approval history"),("Procurement planning","Requisition API and items","No automated approval chain or vendor selection"),("Vendor selection","Vendor evaluation","Records score/recommendation; no automatic award"),("Invoice processing","Invoice API","Tracks invoice and status; no tax or accounting integration"),("Payment processing","Payment records","Records payments; no bank transfer"),("Database","PostgreSQL schema","Course brief originally named Oracle; mentor confirmation needed"),("Security","Session and CSRF","No role-specific module authorization"),("Testing","Owner confirms local operation; current DB and frontend checks pass","Maven suite could not be relaunched in this shell")])

# Keep the report within the requested page range while retaining the full topic
# coverage: closely related prose-only topics in a chapter share a page.
while len(pages) > 49:
    merged = False
    for i in range(len(pages)-1):
        a, b = pages[i], pages[i+1]
        if a['chapter'] == b['chapter'] and ' and ' not in a['title'] and not a['table'] and not b['table']:
            a['title'] = a['title'] + ' and ' + b['title']
            a['paragraphs'] += b['paragraphs']
            a['bullets'] += b['bullets']
            pages.pop(i+1)
            merged = True
            break
    if not merged:
        raise RuntimeError(f"Cannot reduce report to 49 body pages; remaining {len(pages)}")

# Match the reference report's eight-chapter organization. Move the database
# structure to GUI and API/deployment material to Coding, where the reference
# places those topics.
original=pages
intro=[x for x in original if x['chapter'].startswith('CHAPTER 1')]
feasibility=[x for x in original if x['chapter'].startswith('CHAPTER 2')]
requirements=[x for x in original if x['chapter'].startswith('CHAPTER 3')]
design=[x for x in original if x['chapter'].startswith('CHAPTER 4')]
ui=[x for x in original if x['chapter'].startswith('CHAPTER 5')]
implementation=[x for x in original if x['chapter'].startswith('CHAPTER 6')]
testing=[x for x in original if x['chapter'].startswith('CHAPTER 7')]
conclusion=[x for x in original if x['chapter'].startswith('CHAPTER 8')]
references=[x for x in original if x['chapter'].startswith('CHAPTER 9')]
appendices=[x for x in original if x['chapter'].startswith('APPENDIX')]
database_structure=next(x for x in design if x['title']=='Database Tables')
design.remove(database_structure)
api_deployment=next(x for x in design if 'API Design Principles' in x['title'])
design.remove(api_deployment)
pages=intro+feasibility+requirements+design+[database_structure]+ui+[api_deployment]+implementation+testing+conclusion+references+appendices
database_structure['chapter']='CHAPTER 5  USER INTERFACE'
api_deployment['chapter']='CHAPTER 6  IMPLEMENTATION'

chapter_labels={
    'CHAPTER 1  INTRODUCTION':'1. INTRODUCTION',
    'CHAPTER 2  FEASIBILITY STUDY':'2. FEASIBILITY STUDY',
    'CHAPTER 3  REQUIREMENTS':'3. REQUIREMENTS',
    'CHAPTER 4  SYSTEM DESIGN':'4. DESIGN',
    'CHAPTER 5  USER INTERFACE':'5. GUI',
    'CHAPTER 6  IMPLEMENTATION':'6. CODING',
    'CHAPTER 7  TESTING AND EVALUATION':'6. CODING',
    'CHAPTER 8  CONCLUSION':'7. CONCLUSION AND FUTURE SCOPE',
    'CHAPTER 9  REFERENCES':'8. REFERENCES',
}
numbered_titles={
    'Project Background and Problem Statement':'1.1 Project Background and Need',
    'Project Objectives and Scope and Boundaries':'1.2 Objectives and Scope',
    'Intended Users and Development Approach':'1.3 Users and Development Approach',
    'Technology Overview and Report Organization':'1.4 Technology Overview',
    'Technical Feasibility and Operational Feasibility':'2.1 Technical and Operational Feasibility',
    'Economic Feasibility and Schedule and Resource Feasibility':'2.2 Economic and Schedule Feasibility',
    'Risk Analysis and Feasibility Conclusion':'2.3 Risk Analysis and Conclusion',
    'Hardware and Software Requirements':'3.1 Hardware and Software Requirements',
    'Stakeholders and User Classes':'3.2 Stakeholders and User Classes',
    'Functional Requirements and Data Validation Requirements':'3.3 Functional and Data Validation Requirements',
    'Non-Functional Requirements and Security Requirements and Limits':'3.4 Non-Functional and Security Requirements',
    'Use Case Model':'3.5 Use Cases',
    'Requirement Traceability':'3.6 Requirement Traceability',
    'System Architecture and Context and Data Flow':'4.1 System Architecture and Data Flow',
    'Module Decomposition and Authentication Sequence':'4.2 Modules and Authentication Sequence',
    'Contract Workflow Design and Requisition Workflow Design':'4.3 Contract and Requisition Workflows',
    'Vendor Evaluation Workflow and Invoice and Payment Workflow':'4.4 Vendor Evaluation and Payment Workflows',
    'Entity Relationship Design and Normalization and Integrity':'4.5 ER Diagram and Database Normalization',
    'Database Tables':'5.1 Database Table Structure',
    'Interface Overview and Login Screen':'5.2 Login and Interface Modules',
    'Dashboard and Contract Screens':'5.3 Dashboard and Contract Screens',
    'Requisition Screens and Vendor Evaluation Screen':'5.4 Requisition and Evaluation Screens',
    'Invoice and Payment Screens':'5.5 Invoice and Payment Screens',
    'Accessibility and Usability Notes':'5.6 Usability and Accessibility',
    'API Design Principles and Deployment Design':'6.1 REST API and Deployment Design',
    'Backend Structure and Frontend Structure':'6.2 Backend and Frontend Structure',
    'PostgreSQL Connection':'6.3 PostgreSQL Connection',
    'Schema Creation and Seed Data':'6.4 Schema and Seed Data',
    'Input Validation and Errors':'6.5 Input Validation and Errors',
    'Authentication Implementation':'6.6 Authentication and Security',
    'Sample API Request Flow':'6.7 Sample API Request Flow',
    'Selected Data Integrity Rules':'6.8 Data Integrity Rules',
    'Source Control and Team Workflow':'6.9 Source Control and Team Workflow',
    'Local Startup Configuration':'6.10 Local Startup Configuration',
    'Implementation Limitations':'6.11 Implementation Limitations',
    'Verification Strategy':'6.12 Verification Strategy',
    'Current Test Evidence':'6.13 Current Test Evidence',
    'Test Case Plan':'6.14 Test Cases and Validation Results',
    'Acceptance Criteria':'6.15 Acceptance Criteria',
    'Evaluation Against Objectives':'6.16 Evaluation Against Objectives',
    'Conclusion':'7.1 Conclusion',
    'Future Enhancements':'7.2 Future Scope',
    'Learning Outcomes':'7.3 Learning Outcomes',
    'Project and Technology References':'8.1 Project and Technology References',
}
for item in pages:
    item['chapter']=chapter_labels.get(item['chapter'],'APPENDICES')
    item['title']=numbered_titles.get(item['title'],item['title'])

figure_specs = [
    ('System Architecture', 'Three-tier system architecture', '[Browser: Angular UI]  ->  [Spring Boot REST API]  ->  [PostgreSQL database]'),
    ('Authentication Sequence', 'Authentication and request flow', 'Browser -- CSRF token --> API -- login/session --> Browser -- authenticated request --> API'),
    ('ER Diagram', 'Contract and procurement data relationships', 'USER -> REQUISITION -> ITEMS  |  REQUISITION + VENDOR -> EVALUATION  |  VENDOR -> CONTRACT -> INVOICE -> PAYMENT'),
    ('Deployment Design', 'Local development deployment topology', '[PostgreSQL :5432]  <- JDBC ->  [Spring Boot :8080]  <- /api proxy ->  [Angular :4200]  <- HTTP -> Browser'),
]
for item in pages:
    for marker, caption, drawing in figure_specs:
        if marker in item['title']:
            item['figure'] = (caption, drawing)
            break
last_chapter=None
for item in pages:
    item['chapter_start']=item['chapter'] != last_chapter
    last_chapter=item['chapter']

def page_for_title(prefix):
    return next(i+1 for i,item in enumerate(pages) if item['title'].startswith(prefix))
def page_for_chapter(label):
    return next(i+1 for i,item in enumerate(pages) if item['chapter']==label)

toc_rows=[
    ('1.','Introduction',page_for_chapter('1. INTRODUCTION'),True),
    ('','1.1 Project Background and Need',page_for_title('1.1'),False),
    ('','1.2 Objectives and Scope',page_for_title('1.2'),False),
    ('2.','Feasibility Study',page_for_chapter('2. FEASIBILITY STUDY'),True),
    ('','2.1 Technical and Operational Feasibility',page_for_title('2.1'),False),
    ('','2.2 Economic and Schedule Feasibility',page_for_title('2.2'),False),
    ('','2.3 Risk Analysis and Conclusion',page_for_title('2.3'),False),
    ('3.','Requirements (Hardware / Software / Functional / Non-Functional)',page_for_chapter('3. REQUIREMENTS'),True),
    ('','3.1 Hardware Requirements',page_for_title('3.1'),False),
    ('','3.2 Software Requirements',page_for_title('3.1'),False),
    ('','3.2.1 Frontend',page_for_title('3.1'),False),
    ('','3.2.2 Backend and Database',page_for_title('3.1'),False),
    ('','3.3 Functional Requirements',page_for_title('3.3'),False),
    ('','3.4 Non-Functional Requirements',page_for_title('3.4'),False),
    ('4.','Design',page_for_chapter('4. DESIGN'),True),
    ('','4.1 System Architecture',page_for_title('4.1'),False),
    ('','4.2 Data Flow and Sequence',page_for_title('4.2'),False),
    ('','4.3 Use Cases and Procurement Workflows',page_for_title('4.3'),False),
    ('','4.4 ER-Diagram and Normalization',page_for_title('4.5'),False),
    ('5.','GUI',page_for_chapter('5. GUI'),True),
    ('','5.1 Database Table Structure',page_for_title('5.1'),False),
    ('','5.2 Modules and Screens',page_for_title('5.2'),False),
    ('6.','Coding',page_for_chapter('6. CODING'),True),
    ('','6.1 Test Cases and Validation Results',page_for_title('6.14'),False),
    ('7.','Conclusion and Future Scope',page_for_chapter('7. CONCLUSION AND FUTURE SCOPE'),True),
    ('8.','References',page_for_chapter('8. REFERENCES'),True),
    ('','Appendices A–E',page_for_chapter('APPENDICES'),True),
]

# Contents page entries point to the fixed page plan below. Page numbers are physical
# page positions so the static contents stays correct for the generated deliverable.
front_titles = [("Student Declaration","i"), ("Certificate","ii"), ("Acknowledgement","iii"), ("Abstract","iv"), ("List of Tables","vi"), ("List of Figures","vii"), ("Abbreviations and Symbols","viii")]

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def add_field(paragraph, name):
    r = paragraph.add_run(); begin=OxmlElement('w:fldChar'); begin.set(qn('w:fldCharType'),'begin')
    instr=OxmlElement('w:instrText'); instr.set(qn('xml:space'),'preserve'); instr.text=f' {name} '
    sep=OxmlElement('w:fldChar'); sep.set(qn('w:fldCharType'),'separate'); txt=OxmlElement('w:t'); txt.text='1'
    end=OxmlElement('w:fldChar'); end.set(qn('w:fldCharType'),'end')
    for e in (begin,instr,sep,txt,end): r._r.append(e)

def set_page_numbering(section, fmt, start):
    sectPr=section._sectPr
    node=sectPr.find(qn('w:pgNumType'))
    if node is None:
        node=OxmlElement('w:pgNumType'); sectPr.append(node)
    node.set(qn('w:fmt'),fmt); node.set(qn('w:start'),str(start))

def set_font(run, name='Times New Roman', size=12, bold=None, italic=None):
    run.font.name=name; run._element.rPr.rFonts.set(qn('w:eastAsia'),name); run.font.size=Pt(size)
    if bold is not None: run.bold=bold
    if italic is not None: run.italic=italic

doc=Document(); sec=doc.sections[0]
sec.page_width=Inches(8.27); sec.page_height=Inches(11.69)
sec.top_margin=Inches(1); sec.bottom_margin=Inches(1); sec.left_margin=Inches(1); sec.right_margin=Inches(1)
normal=doc.styles['Normal']; normal.font.name='Times New Roman'; normal._element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman'); normal.font.size=Pt(12)
normal.paragraph_format.line_spacing=1.5; normal.paragraph_format.space_after=Pt(6); normal.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
for s in ['Title','Heading 1','Heading 2']:
    st=doc.styles[s]; st.font.name='Times New Roman'; st._element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman'); st.font.color.rgb=RGBColor(0,0,0)
doc.styles['Heading 1'].font.size=Pt(16); doc.styles['Heading 1'].font.bold=True
doc.styles['Heading 2'].font.size=Pt(13); doc.styles['Heading 2'].font.bold=True
sec.different_first_page_header_footer=True
sec.first_page_footer.paragraphs[0].text=''

def center(text, size=12, bold=False, after=10):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(after)
    r=p.add_run(text); set_font(r,size=size,bold=bold); return p
def pagebreak(): doc.add_page_break()
table_captions = {
    'Hardware and Software Requirements': 'Hardware and software requirements',
    'Requirement Traceability': 'Requirement traceability',
    'Database Table Structure': 'Database table structure',
    'Test Cases and Validation Results': 'Test cases and validation results',
    'REST Endpoint Summary': 'REST endpoint summary',
    'Database Relationship Summary': 'Database relationship summary',
    'Glossary': 'Glossary',
    'Requirement and Module Traceability': 'Requirement and module traceability',
}
table_counter = 0
figure_counter = 0
def body_page(item):
    global table_counter, figure_counter
    if item['chapter_start']:
        p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.LEFT; p.paragraph_format.space_after=Pt(12)
        set_font(p.add_run(item['chapter']),size=16,bold=True)
    h=doc.add_paragraph(); h.alignment=WD_ALIGN_PARAGRAPH.LEFT; h.paragraph_format.space_after=Pt(12)
    set_font(h.add_run(item['title']),size=13,bold=True)
    for text in item['paragraphs']:
        p=doc.add_paragraph(text); p.paragraph_format.first_line_indent=Inches(0)
    if item.get('figure'):
        figure_counter += 1
        caption, drawing = item['figure']
        p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(5); p.paragraph_format.space_after=Pt(3)
        set_font(p.add_run(f'Figure {figure_counter}. {caption}'),size=9,bold=True)
        p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.line_spacing=1.0; p.paragraph_format.space_after=Pt(6)
        set_font(p.add_run(drawing),name='Consolas',size=8)
    for text in item['bullets']:
        p=doc.add_paragraph(style='List Bullet'); p.paragraph_format.left_indent=Inches(.35); p.paragraph_format.first_line_indent=Inches(-.18); p.add_run(text)
    if item['table']:
        table_counter += 1
        caption = next((v for k,v in table_captions.items() if k.lower() in item['title'].lower()), item['title'])
        p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(6); p.paragraph_format.space_after=Pt(4)
        set_font(p.add_run(f'Table {table_counter}. {caption}'),size=10,bold=True)
        rows=item['table']; t=doc.add_table(rows=0, cols=len(rows[0])); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style='Table Grid'
        for ri,row in enumerate(rows):
            cells=t.add_row().cells
            for ci,val in enumerate(row):
                cells[ci].text=str(val); cells[ci].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
                for p in cells[ci].paragraphs:
                    p.paragraph_format.line_spacing=1.05; p.paragraph_format.space_after=Pt(2)
                    for r in p.runs: set_font(r,size=9,bold=(ri==0))
                if ri==0: shade(cells[ci],'1F4E78')
                if ri==0:
                    for r in cells[ci].paragraphs[0].runs: r.font.color.rgb=RGBColor(255,255,255)

# Cover page follows the reference report's order and centered academic layout.
center('PROJECT REPORT',16,True,14); center('ON',12,False,10)
center('Defence Contract and Procurement Management',18,True,26)
center('Submitted to the Department of Computer Applications',12,False,8)
center('In partial fulfilment of the requirements for the degree of',12,False,8)
center('MASTER OF COMPUTER APPLICATIONS (MCA)',14,True,10)
center('Mini Project',12,False,20)
center('Submitted by',12,False,4); center('Shivendra',14,True,2); center('2500320140138',12,False,18)
center('Under the guidance of',12,False,4); center('Mr. Chirag Jain',13,True,5); center('Project Mentor',11,False,22)
center('Department of Computer Applications',12,False,4)
center('ABES Engineering College, Ghaziabad (032) – U.P.',12,False,4)
center('(Autonomous)',11,False,3)
center('Affiliated to Dr. A.P.J. Abdul Kalam Technical University, Lucknow',10,False,18)
center('Academic Session: 2026–2027',12,False,8)
center('December 2026',11,False,0)
front_sec=doc.add_section(WD_SECTION.NEW_PAGE); front_sec.footer.is_linked_to_previous=False; front_sec.different_first_page_header_footer=False
front_sec.page_width=Inches(8.27); front_sec.page_height=Inches(11.69); front_sec.top_margin=Inches(1); front_sec.bottom_margin=Inches(1); front_sec.left_margin=Inches(1); front_sec.right_margin=Inches(1)
set_page_numbering(front_sec,'lowerRoman',1)
footer=front_sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
add_field(footer,'PAGE \\* roman')

center('STUDENT DECLARATION',15,True,28)
for t in [
"I hereby declare that the project report entitled “Defence Contract and Procurement Management” is a record of the project work prepared by me for academic submission. The application and report are presented for learning and demonstration purposes.",
"The implementation described in this report uses Angular, Java Spring Boot and PostgreSQL. The original project brief specified Oracle Database; PostgreSQL was selected during development. I will confirm with my project guide that this change is acceptable for the course requirements.",
"The application uses fictional demonstration data and is not designed or approved for classified, sensitive or production defence information. The report distinguishes owner-confirmed operation from checks repeated during report preparation."
]:
    p=doc.add_paragraph(t); p.paragraph_format.first_line_indent=Inches(.3)
doc.add_paragraph('\n\n'); doc.add_paragraph('Place: ____________________'); doc.add_paragraph('Date: ____________________'); doc.add_paragraph('\nSignature of Student: ______________________________')
pagebreak()
center('CERTIFICATE',15,True,28)
doc.add_paragraph('This is to certify that the project report entitled “Defence Contract and Procurement Management” has been prepared by Shivendra, 2500320140138, under the guidance of Mr. Chirag Jain in partial fulfilment of the academic requirements for the Master of Computer Applications programme at ABES Engineering College.')
doc.add_paragraph('The report describes a learning prototype comprising an Angular web client, a Spring Boot REST API and a PostgreSQL database. The work and verification status are recorded as represented in the submitted project repository.')
doc.add_paragraph('\n\n\n'); doc.add_paragraph('Project Guide: __________________________'); doc.add_paragraph('\nHead of Department: _____________________'); doc.add_paragraph('\nDate: __________________   Place: __________________')
pagebreak()
center('ACKNOWLEDGEMENT',15,True,28)
for t in [
"I would like to express my gratitude to my project guide for guidance and feedback during the development of this project. The advice helped me organize the application into database, backend and frontend components.",
"I thank the faculty and staff of the School of Computer Applications at ABES Engineering College for providing the academic environment and resources for this work.",
"I also acknowledge the developers and maintainers of Java, Spring Boot, Angular, PostgreSQL and the related open-source tools used to build this learning application.",
"Finally, I thank my family and classmates for their encouragement. The report reflects the current project files and distinguishes owner-confirmed operation from checks repeated during report preparation."
]: doc.add_paragraph(t)
doc.add_paragraph('\n\nShivendra')
pagebreak()
center('ABSTRACT',15,True,28)
doc.add_paragraph('Defence Contract and Procurement Management (J14) is a full-stack academic prototype for managing connected contract and procurement records. It provides a browser interface for contracts, requisitions and line items, vendor evaluations, invoices and payments. Its purpose is to demonstrate end-to-end application development rather than operate as a production defence system.')
doc.add_paragraph('The system uses Angular 14 and TypeScript for the user interface, Java 25 with Spring Boot 3.5 for REST services, Spring Data JPA for persistence mapping, and PostgreSQL for relational storage. Session-based login, BCrypt password hashes and CSRF protection are part of the backend design. SQL scripts define tables, constraints, indexes and fictional sample data.')
doc.add_paragraph('The database model separates lookup values and transactional records and uses keys, constraints and indexes to protect relationships and important values. The backend validates requests and exposes JSON endpoints consumed by the Angular application.')
doc.add_paragraph('The project owner confirms that the application works locally after the PostgreSQL schema correction. During report preparation, PostgreSQL accepted connections and the Angular production build completed successfully. Maven backend tests could not be relaunched in this shell because its local artifact repository lock could not be opened. The original course brief specified Oracle, so mentor acceptance of PostgreSQL should be confirmed.')
doc.add_paragraph('Keywords: Defence procurement, contracts, requisition, vendor evaluation, invoice, payment, Angular, Spring Boot, PostgreSQL, REST API.')
pagebreak()

# The reference uses compact, unruled index columns and Roman-numbered front matter.
def format_index_table(t, widths, font_size=10.56, line_pts=20.8):
    t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    borders=OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el=OxmlElement('w:'+edge); el.set(qn('w:val'),'nil'); borders.append(el)
    t._tbl.tblPr.append(borders)
    for row in t.rows:
        for i,c in enumerate(row.cells):
            c.width=Inches(widths[i]); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for p in c.paragraphs:
                p.paragraph_format.space_after=Pt(0); p.paragraph_format.space_before=Pt(0); p.paragraph_format.line_spacing=Pt(line_pts)
                for r in p.runs: set_font(r,size=font_size)

center('TABLE OF CONTENTS',16,True,14)
toc=doc.add_table(rows=1,cols=3); toc.style='Normal Table'
for i,h in enumerate(['Sr. No.','CONTENT','PAGE NO.']): toc.rows[0].cells[i].text=h
for serial,label,page_no,is_main in toc_rows:
    cells=toc.add_row().cells; cells[0].text=serial; cells[1].text=label; cells[2].text=str(page_no)
format_index_table(toc,[.8,4.55,.95])
for i,c in enumerate(toc.rows[0].cells):
    for r in c.paragraphs[0].runs: r.bold=True
for row,(serial,label,page_no,is_main) in zip(toc.rows[1:],toc_rows):
    row.cells[2].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
    for r in row.cells[0].paragraphs[0].runs+row.cells[1].paragraphs[0].runs+row.cells[2].paragraphs[0].runs:
        if is_main: r.bold=True
    if label.startswith('3.2.'):
        row.cells[1].paragraphs[0].paragraph_format.left_indent=Inches(.2)
pagebreak()

def add_index_page(title, headers, rows, widths=(.8,4.55,.95)):
    center(title,16,True,14)
    t=doc.add_table(rows=1,cols=3); t.style='Normal Table'
    for i,h in enumerate(headers): t.rows[0].cells[i].text=h
    for no,desc,pageno in rows:
        cells=t.add_row().cells; cells[0].text=str(no); cells[1].text=desc; cells[2].text=str(pageno)
    format_index_table(t,widths)
    for r in t.rows[0].cells[0].paragraphs[0].runs+t.rows[0].cells[1].paragraphs[0].runs+t.rows[0].cells[2].paragraphs[0].runs: r.bold=True
    for row in t.rows[1:]: row.cells[2].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER

table_rows=[]
for n,item in enumerate([x for x in pages if x['table']],1):
    caption=next((v for k,v in table_captions.items() if k.lower() in item['title'].lower()),item['title'])
    table_rows.append((f'Table-{n}',caption,next(i+1 for i,x in enumerate(pages) if x is item)))
add_index_page('LIST OF TABLES',['S. No.','DESCRIPTION','PAGE NO.'],table_rows)
pagebreak()
figure_rows=[]
for n,(_,caption,_) in enumerate(figure_specs,1):
    item=next(x for x in pages if x.get('figure') and x['figure'][0]==caption)
    figure_rows.append((f'Figure-{n}',caption,next(i+1 for i,x in enumerate(pages) if x is item)))
add_index_page('LIST OF FIGURES',['S. No.','DESCRIPTION','PAGE NO.'],figure_rows)
pagebreak()
center('LIST OF ABBREVIATIONS AND SYMBOLS',16,True,14)
abbr=[('API','Application Programming Interface'),('BCrypt','Password hashing algorithm'),('CSRF','Cross-Site Request Forgery'),('CSS','Cascading Style Sheets'),('DBMS','Database Management System'),('HTML','HyperText Markup Language'),('HTTP','Hypertext Transfer Protocol'),('INR','Indian Rupee'),('JPA','Jakarta Persistence API'),('JSON','JavaScript Object Notation'),('MCA','Master of Computer Applications'),('ORM','Object-Relational Mapping'),('REST','Representational State Transfer'),('SQL','Structured Query Language'),('UI','User Interface'),('URL','Uniform Resource Locator'),('—','Not implemented in current scope')]
at=doc.add_table(rows=1,cols=2); at.style='Normal Table'; at.rows[0].cells[0].text='Abbreviation / Symbol'; at.rows[0].cells[1].text='Full form / Meaning'
for a,b in abbr:
    c=at.add_row().cells; c[0].text=a; c[1].text=b
format_index_table(at,[1.7,4.6],10.56,19.0)
for r in at.rows[0].cells[0].paragraphs[0].runs+at.rows[0].cells[1].paragraphs[0].runs: r.bold=True

body_sec=doc.add_section(WD_SECTION.NEW_PAGE); body_sec.footer.is_linked_to_previous=False; body_sec.different_first_page_header_footer=False
body_sec.page_width=Inches(8.27); body_sec.page_height=Inches(11.69); body_sec.top_margin=Inches(1); body_sec.bottom_margin=Inches(1); body_sec.left_margin=Inches(1); body_sec.right_margin=Inches(1)
set_page_numbering(body_sec,'decimal',1)
footer=body_sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
add_field(footer,'PAGE')
for idx,item in enumerate(pages):
    if idx: pagebreak()
    body_page(item)

doc.core_properties.title='Defence Contract and Procurement Management'
doc.core_properties.subject='Academic project report for the J14 procurement management application'
doc.core_properties.author='Shivendra'
doc.core_properties.keywords='Defence procurement, Angular, Spring Boot, PostgreSQL'
doc.save(DOCX)

# Matching, printable PDF generated from the same content model.
fontdir=Path('C:/Windows/Fonts')
for key,path in [('Times','times.ttf'),('Times-Bold','timesbd.ttf'),('Times-Italic','timesi.ttf')]:
    try: pdfmetrics.registerFont(TTFont(key,str(fontdir/path)))
    except Exception: pass
styles=getSampleStyleSheet()
st_body=ParagraphStyle('BodyCustom',parent=styles['BodyText'],fontName='Times',fontSize=12,leading=20.8,alignment=TA_JUSTIFY,spaceAfter=8,firstLineIndent=0)
st_head=ParagraphStyle('HeadCustom',parent=styles['Heading1'],fontName='Times-Bold',fontSize=15.96,leading=20,alignment=TA_CENTER,spaceAfter=15,textColor=colors.black)
st_ch=ParagraphStyle('ChCustom',parent=st_head,fontSize=15.96,leading=20,alignment=TA_LEFT,spaceAfter=13)
st_sub=ParagraphStyle('SubCustom',parent=st_body,fontName='Times-Bold',fontSize=13,leading=18,alignment=TA_LEFT,spaceAfter=12,firstLineIndent=0)
st_small=ParagraphStyle('SmallCustom',parent=st_body,fontSize=10.56,leading=20.8,firstLineIndent=0,spaceAfter=0)
st_table=ParagraphStyle('TableCell',parent=st_body,fontSize=9,leading=12.5,firstLineIndent=0,spaceAfter=0)
st_center=ParagraphStyle('CenterCustom',parent=st_head,fontSize=12,leading=16,spaceAfter=12)
story=[]
def para(txt,style=st_body): story.append(Paragraph(escape(txt).replace('\n','<br/>'),style))
for txt,size in [('PROJECT REPORT',16),('ON',12),('Defence Contract and Procurement Management',18),('Submitted to the Department of Computer Applications',12),('In partial fulfilment of the requirements for the degree of',12),('MASTER OF COMPUTER APPLICATIONS (MCA)',14),('Mini Project',12),('Submitted by',12),('Shivendra',14),('2500320140138',12),('Under the guidance of',12),('Mr. Chirag Jain',13),('Project Mentor',11),('Department of Computer Applications',12),('ABES Engineering College, Ghaziabad (032) – U.P.',12),('(Autonomous)',11),('Affiliated to Dr. A.P.J. Abdul Kalam Technical University, Lucknow',10),('Academic Session: 2026–2027',12),('December 2026',11)]:
    story.append(Spacer(1,14 if size>=16 else 6)); story.append(Paragraph(escape(txt),ParagraphStyle('c'+str(size),parent=st_center,fontSize=size,leading=size+4,fontName='Times-Bold' if size in [13,14,16,18] else 'Times')))
story.append(PageBreak())
for title,paras in [('STUDENT DECLARATION',["I hereby declare that the project report entitled “Defence Contract and Procurement Management” is a record of the project work prepared by me for academic submission. The application and report are presented for learning and demonstration purposes.","The implementation described in this report uses Angular, Java Spring Boot and PostgreSQL. The original project brief specified Oracle Database; PostgreSQL was selected during development. I will confirm with my project guide that this change is acceptable for the course requirements.","The application uses fictional demonstration data and is not designed or approved for classified, sensitive or production defence information. Any limitations and pending verification are stated in the report.","Place: ____________________    Date: ____________________","Signature of Student: ______________________________"]),('CERTIFICATE',["This is to certify that the project report entitled “Defence Contract and Procurement Management” has been prepared by [Student Name], [Roll Number / Enrollment Number], under the guidance of [Project Guide Name] in partial fulfilment of the academic requirements for the Master of Computer Applications programme at ABES Engineering College.","The report describes a learning prototype comprising an Angular web client, a Spring Boot REST API and a PostgreSQL database. The work and verification status are recorded as represented in the submitted project repository.","Project Guide: __________________________","Head of Department: _____________________","Date: __________________   Place: __________________"]),('ACKNOWLEDGEMENT',["I would like to express my gratitude to my project guide for guidance and feedback during the development of this project. The advice helped me organize the application into database, backend and frontend components.","I thank the faculty and staff of the School of Computer Applications at ABES Engineering College for providing the academic environment and resources for this work.","I also acknowledge the developers and maintainers of Java, Spring Boot, Angular, PostgreSQL and the related open-source tools used to build this learning application.","Finally, I thank my family and classmates for their encouragement. The report reflects the current project files and records pending PostgreSQL verification where it has not yet been confirmed.","[Student Name]"]),('ABSTRACT',["Defence Contract and Procurement Management (J14) is a full-stack academic prototype for managing connected contract and procurement records. It provides a browser interface for contracts, requisitions and line items, vendor evaluations, invoices and payments. Its purpose is to demonstrate end-to-end application development rather than operate as a production defence system.","The system uses Angular 14 and TypeScript for the user interface, Java 25 with Spring Boot 3.5 for REST services, Spring Data JPA for persistence mapping, and PostgreSQL for relational storage. Session-based login, BCrypt password hashes and CSRF protection are part of the backend design. SQL scripts define tables, constraints, indexes and fictional sample data.","The database model separates lookup values and transactional records and uses keys, constraints and indexes to protect relationships and important values. The backend validates requests and exposes JSON endpoints consumed by the Angular application.","The PostgreSQL schema and sample data were loaded during the migration. A type mismatch was found between APP_USERS.ACTIVE_FLAG and its Java mapping and was corrected. A successful backend startup after that correction has not been confirmed in the current test-status record; therefore PostgreSQL integration verification remains pending. The original course brief specified Oracle, so mentor acceptance of PostgreSQL should be confirmed.","Keywords: Defence procurement, contracts, requisition, vendor evaluation, invoice, payment, Angular, Spring Boot, PostgreSQL, REST API."])]:
    for old,new in [('[Student Name]','Shivendra'),('[Roll Number / Enrollment Number]','2500320140138'),('[Project Guide Name]','Mr. Chirag Jain'),('[Academic Session]','2026–2027')]:
        paras=[x.replace(old,new) for x in paras]
    paras=[x.replace('Any limitations and pending verification are stated in the report.','The report distinguishes owner-confirmed operation from checks repeated during report preparation.') for x in paras]
    paras=[x.replace('The report reflects the current project files and records pending PostgreSQL verification where it has not yet been confirmed.','The report distinguishes owner-confirmed operation from checks repeated during report preparation.') for x in paras]
    paras=[x.replace('A successful backend startup after that correction has not been confirmed in the current test-status record; therefore PostgreSQL integration verification remains pending.','The project owner confirms that the application works locally after this correction. During report preparation, PostgreSQL accepted connections and the Angular production build completed successfully. Maven backend tests could not be relaunched because its local artifact repository lock could not be opened.') for x in paras]
    story.append(Paragraph(title,st_head)); [para(x) for x in paras]; story.append(PageBreak())
story.append(Paragraph('TABLE OF CONTENTS',st_head))
toc_style=ParagraphStyle('TOCColumn',fontName='Times',fontSize=10.56,leading=20.8,spaceAfter=0)
toc_bold=ParagraphStyle('TOCColumnBold',parent=toc_style,fontName='Times-Bold')
toc_data=[[Paragraph('Sr. No.',toc_bold),Paragraph('CONTENT',toc_bold),Paragraph('PAGE NO.',toc_bold)]]
for serial,label,page_no,is_main in toc_rows:
    style=toc_bold if is_main else toc_style
    indent='&nbsp;&nbsp;&nbsp;&nbsp;' if label.startswith('3.2.') else ''
    toc_data.append([Paragraph(escape(serial),style),Paragraph(indent+escape(label),style),Paragraph(str(page_no),ParagraphStyle('TOCPage',parent=style,alignment=TA_CENTER))])
toc_table=Table(toc_data,colWidths=[57,329,65],hAlign='LEFT')
toc_table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),5.5),('RIGHTPADDING',(0,0),(-1,-1),2),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
story.append(toc_table)
story.append(PageBreak())

def add_pdf_index(title, headers, rows, widths=(57,329,65)):
    story.append(Paragraph(title,st_head))
    data=[[Paragraph(h,toc_bold) for h in headers]]
    for no,desc,page_no in rows:
        data.append([Paragraph(escape(str(no)),toc_style),Paragraph(escape(str(desc)),toc_style),Paragraph(str(page_no),ParagraphStyle('IndexPage',parent=toc_style,alignment=TA_CENTER))])
    table=Table(data,colWidths=list(widths),hAlign='LEFT')
    table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5.5),('RIGHTPADDING',(0,0),(-1,-1),2),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
    story.append(table)

add_pdf_index('LIST OF TABLES',['S. NO.','DESCRIPTION','PAGE NO.'],table_rows)
story.append(PageBreak())
add_pdf_index('LIST OF FIGURES',['S. No.','DESCRIPTION','PAGE NO.'],figure_rows)
story.append(PageBreak())
story.append(Paragraph('LIST OF ABBREVIATIONS AND SYMBOLS',st_head))
abbr_data=[[Paragraph('Abbreviation / Symbol',toc_bold),Paragraph('Full form / Meaning',toc_bold)]]
abbr_data += [[Paragraph(escape(a),toc_style),Paragraph(escape(b),toc_style)] for a,b in abbr]
abbr_table=Table(abbr_data,colWidths=[125,326],hAlign='LEFT')
abbr_table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5.5),('RIGHTPADDING',(0,0),(-1,-1),2),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
story.append(abbr_table)
story.append(PageBreak())
pdf_table_counter=0
pdf_figure_counter=0
for item in pages:
    if item['chapter_start']:
        story.append(Paragraph(escape(item['chapter']),st_ch))
    story.append(Paragraph(escape(item['title']),st_sub))
    for txt in item['paragraphs']: para(txt)
    for txt in item['bullets']: story.append(Paragraph('• '+escape(txt),st_body))
    if item.get('figure'):
        pdf_figure_counter += 1
        caption,drawing=item['figure']
        story.append(Paragraph(f'Figure {pdf_figure_counter}. {escape(caption)}',st_small))
        story.append(Paragraph(f'<font name="Courier">{escape(drawing)}</font>',st_small))
    if item['table']:
        pdf_table_counter += 1
        caption = next((v for k,v in table_captions.items() if k.lower() in item['title'].lower()), item['title'])
        story.append(Paragraph(f'Table {pdf_table_counter}. {escape(caption)}',st_small))
        dat=[[Paragraph(escape(str(c)),st_table) for c in row] for row in item['table']]
        tbl=Table(dat,repeatRows=1,hAlign='CENTER',colWidths=None)
        tbl.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1F4E78')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),.4,colors.HexColor('#D9D9D9')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F3F6FA')]),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)])); story.append(Spacer(1,6)); story.append(tbl)
    story.append(PageBreak())
def page_num(canvas,doc):
    if doc.page == 1:
        return
    def roman(n):
        values=[(10,'x'),(9,'ix'),(5,'v'),(4,'iv'),(1,'i')]; out=''
        for value,symbol in values:
            while n>=value: out+=symbol; n-=value
        return out
    shown=roman(doc.page-1) if doc.page<=9 else str(doc.page-9)
    canvas.saveState(); canvas.setFont('Times',11); canvas.drawCentredString(A4[0]/2,34.7,shown); canvas.restoreState()
pdfdoc=SimpleDocTemplate(str(PDF),pagesize=A4,rightMargin=72,leftMargin=72,topMargin=72,bottomMargin=72,title='Defence Contract and Procurement Management',author='Shivendra')
pdfdoc.build(story,onFirstPage=page_num,onLaterPages=page_num)
print(f'Created {DOCX} and {PDF}; report topics: {len(pages)}')
