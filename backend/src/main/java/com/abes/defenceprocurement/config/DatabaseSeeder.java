package com.abes.defenceprocurement.config;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

/**
 * Automatically seeds the two roles (ADMIN, USER), the prepopulated admin account,
 * lookup statuses, and fictional sample data on an empty PostgreSQL database.
 * Safe and idempotent across restarts.
 */
@Component
@ConditionalOnProperty(name = "app.seed.enabled", havingValue = "true", matchIfMissing = true)
public class DatabaseSeeder implements ApplicationRunner {
    private static final Logger log = LoggerFactory.getLogger(DatabaseSeeder.class);
    private final JdbcTemplate jdbc;
    private final PasswordEncoder passwordEncoder;
    private final String adminPassword;
    private final String userPassword;

    public DatabaseSeeder(
            ObjectProvider<JdbcTemplate> jdbcProvider,
            PasswordEncoder passwordEncoder,
            @Value("${app.seed.admin-password:Admin@123}") String adminPassword,
            @Value("${app.seed.user-password:User@123}") String userPassword) {
        this.jdbc = jdbcProvider.getIfAvailable();
        this.passwordEncoder = passwordEncoder;
        this.adminPassword = adminPassword;
        this.userPassword = userPassword;
    }

    @Override
    @Transactional
    public void run(ApplicationArguments args) {
        if (jdbc == null) {
            return;
        }
        seedRolesAndUsers();
        seedLookupTables();
        seedSampleRecords();
        log.info("DatabaseSeeder completed: ADMIN/USER roles and sample data verified.");
    }

    private void seedRolesAndUsers() {
        jdbc.update("""
                INSERT INTO APP_ROLES (ROLE_CODE, ROLE_NAME, DESCRIPTION)
                VALUES ('ROLE_ADMIN', 'Admin', 'Administrator with user management and full module access.')
                ON CONFLICT (ROLE_CODE) DO NOTHING
                """);
        jdbc.update("""
                INSERT INTO APP_ROLES (ROLE_CODE, ROLE_NAME, DESCRIPTION)
                VALUES ('ROLE_USER', 'User', 'Standard user with access to procurement modules.')
                ON CONFLICT (ROLE_CODE) DO NOTHING
                """);

        // Prepopulated Admin account (insert or sync password if placeholder/mismatched)
        var existingAdminHashes = jdbc.queryForList(
                "SELECT PASSWORD_HASH FROM APP_USERS WHERE LOWER(USERNAME) = 'admin'", String.class);
        if (existingAdminHashes.isEmpty()) {
            jdbc.update("""
                    INSERT INTO APP_USERS (USERNAME, DISPLAY_NAME, EMAIL, PASSWORD_HASH, ACTIVE_FLAG)
                    VALUES ('admin', 'System Admin', 'admin@j14.local', ?, 'Y')
                    ON CONFLICT (USERNAME) DO NOTHING
                    """, passwordEncoder.encode(adminPassword));
        } else {
            String currentHash = existingAdminHashes.get(0);
            if (currentHash == null || !passwordEncoder.matches(adminPassword, currentHash)) {
                jdbc.update("""
                        UPDATE APP_USERS SET PASSWORD_HASH = ?, ACTIVE_FLAG = 'Y'
                        WHERE LOWER(USERNAME) = 'admin'
                        """, passwordEncoder.encode(adminPassword));
            }
        }
        jdbc.update("""
                INSERT INTO APP_USER_ROLES (USER_ID, ROLE_ID)
                SELECT u.USER_ID, r.ROLE_ID
                FROM APP_USERS u, APP_ROLES r
                WHERE LOWER(u.USERNAME) = 'admin' AND r.ROLE_CODE = 'ROLE_ADMIN'
                ON CONFLICT (USER_ID, ROLE_ID) DO NOTHING
                """);

        // Demo standard User account
        var existingUserHashes = jdbc.queryForList(
                "SELECT PASSWORD_HASH FROM APP_USERS WHERE LOWER(USERNAME) = 'user'", String.class);
        if (existingUserHashes.isEmpty()) {
            jdbc.update("""
                    INSERT INTO APP_USERS (USERNAME, DISPLAY_NAME, EMAIL, PASSWORD_HASH, ACTIVE_FLAG)
                    VALUES ('user', 'Demo User', 'user@j14.local', ?, 'Y')
                    ON CONFLICT (USERNAME) DO NOTHING
                    """, passwordEncoder.encode(userPassword));
        } else {
            String currentHash = existingUserHashes.get(0);
            if (currentHash == null || !passwordEncoder.matches(userPassword, currentHash)) {
                jdbc.update("""
                        UPDATE APP_USERS SET PASSWORD_HASH = ?, ACTIVE_FLAG = 'Y'
                        WHERE LOWER(USERNAME) = 'user'
                        """, passwordEncoder.encode(userPassword));
            }
        }
        jdbc.update("""
                INSERT INTO APP_USER_ROLES (USER_ID, ROLE_ID)
                SELECT u.USER_ID, r.ROLE_ID
                FROM APP_USERS u, APP_ROLES r
                WHERE LOWER(u.USERNAME) = 'user' AND r.ROLE_CODE = 'ROLE_USER'
                ON CONFLICT (USER_ID, ROLE_ID) DO NOTHING
                """);
    }

    private void seedLookupTables() {
        jdbc.update("INSERT INTO VENDOR_CATEGORIES (CATEGORY_CODE, CATEGORY_NAME) VALUES ('AERO-COMP', 'Aerospace Components') ON CONFLICT (CATEGORY_CODE) DO NOTHING");
        jdbc.update("INSERT INTO VENDOR_CATEGORIES (CATEGORY_CODE, CATEGORY_NAME) VALUES ('ELECTRONICS', 'Electronics and Instrumentation') ON CONFLICT (CATEGORY_CODE) DO NOTHING");
        jdbc.update("INSERT INTO VENDOR_CATEGORIES (CATEGORY_CODE, CATEGORY_NAME) VALUES ('LOGISTICS', 'Logistics and Support') ON CONFLICT (CATEGORY_CODE) DO NOTHING");

        jdbc.update("INSERT INTO CONTRACT_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('DRAFT', 'Draft') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO CONTRACT_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('ACTIVE', 'Active') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO CONTRACT_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('COMPLETED', 'Completed') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO CONTRACT_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('EXPIRED', 'Expired') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO CONTRACT_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('CANCELLED', 'Cancelled') ON CONFLICT (STATUS_CODE) DO NOTHING");

        jdbc.update("INSERT INTO REQUISITION_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('DRAFT', 'Draft') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO REQUISITION_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('SUBMITTED', 'Submitted') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO REQUISITION_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('UNDER_REVIEW', 'Under review') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO REQUISITION_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('APPROVED', 'Approved') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO REQUISITION_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('REJECTED', 'Rejected') ON CONFLICT (STATUS_CODE) DO NOTHING");

        jdbc.update("INSERT INTO INVOICE_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('RECEIVED', 'Received') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO INVOICE_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('UNDER_REVIEW', 'Under review') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO INVOICE_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('PARTIALLY_PAID', 'Partially paid') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO INVOICE_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('PAID', 'Paid') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO INVOICE_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('DISPUTED', 'Disputed') ON CONFLICT (STATUS_CODE) DO NOTHING");

        jdbc.update("INSERT INTO PAYMENT_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('PENDING', 'Pending') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO PAYMENT_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('PROCESSED', 'Processed') ON CONFLICT (STATUS_CODE) DO NOTHING");
        jdbc.update("INSERT INTO PAYMENT_STATUSES (STATUS_CODE, STATUS_NAME) VALUES ('FAILED', 'Failed') ON CONFLICT (STATUS_CODE) DO NOTHING");
    }

    private void seedSampleRecords() {
        Integer vendorCount = jdbc.queryForObject("SELECT COUNT(*) FROM VENDORS", Integer.class);
        if (vendorCount == null || vendorCount == 0) {
            jdbc.update("""
                    INSERT INTO VENDORS (VENDOR_CODE, VENDOR_NAME, CATEGORY_ID, CITY, STATE_NAME, PHONE, CONTACT_EMAIL, ACTIVE_FLAG)
                    SELECT 'VND-001', 'AstraForge Components (Fictional)', CATEGORY_ID, 'Bengaluru', 'Karnataka', '9876501201', 'contact1@example.invalid', 'Y'
                    FROM VENDOR_CATEGORIES WHERE CATEGORY_CODE = 'AERO-COMP' ON CONFLICT (VENDOR_CODE) DO NOTHING
                    """);
            jdbc.update("""
                    INSERT INTO VENDORS (VENDOR_CODE, VENDOR_NAME, CATEGORY_ID, CITY, STATE_NAME, PHONE, CONTACT_EMAIL, ACTIVE_FLAG)
                    SELECT 'VND-002', 'BlueKite Instrumentation (Fictional)', CATEGORY_ID, 'Pune', 'Maharashtra', '9876501202', 'contact2@example.invalid', 'Y'
                    FROM VENDOR_CATEGORIES WHERE CATEGORY_CODE = 'ELECTRONICS' ON CONFLICT (VENDOR_CODE) DO NOTHING
                    """);
            jdbc.update("""
                    INSERT INTO VENDORS (VENDOR_CODE, VENDOR_NAME, CATEGORY_ID, CITY, STATE_NAME, PHONE, CONTACT_EMAIL, ACTIVE_FLAG)
                    SELECT 'VND-003', 'Deccan Field Logistics (Fictional)', CATEGORY_ID, 'Hyderabad', 'Telangana', '9876501203', 'contact3@example.invalid', 'Y'
                    FROM VENDOR_CATEGORIES WHERE CATEGORY_CODE = 'LOGISTICS' ON CONFLICT (VENDOR_CODE) DO NOTHING
                    """);
        }

        Integer contractCount = jdbc.queryForObject("SELECT COUNT(*) FROM CONTRACTS", Integer.class);
        if (contractCount == null || contractCount == 0) {
            jdbc.update("""
                    INSERT INTO CONTRACTS (CONTRACT_NUMBER, TITLE, VENDOR_ID, CONTRACT_STATUS_ID, START_DATE, END_DATE, CONTRACT_VALUE, SUMMARY)
                    SELECT 'J14-CN-2024-001', 'Fictional airframe fastener supply', v.VENDOR_ID, s.CONTRACT_STATUS_ID,
                           DATE '2024-04-01', DATE '2025-03-31', 1850000.00,
                           'Fictional training record for standard component supply.'
                    FROM VENDORS v, CONTRACT_STATUSES s WHERE v.VENDOR_CODE = 'VND-001' AND s.STATUS_CODE = 'COMPLETED'
                    ON CONFLICT (CONTRACT_NUMBER) DO NOTHING
                    """);
            jdbc.update("""
                    INSERT INTO CONTRACTS (CONTRACT_NUMBER, TITLE, VENDOR_ID, CONTRACT_STATUS_ID, START_DATE, END_DATE, CONTRACT_VALUE, SUMMARY)
                    SELECT 'J14-CN-2025-004', 'Fictional sensor calibration support', v.VENDOR_ID, s.CONTRACT_STATUS_ID,
                           DATE '2025-06-15', DATE '2026-06-14', 740000.00,
                           'Fictional support agreement for classroom demonstrations.'
                    FROM VENDORS v, CONTRACT_STATUSES s WHERE v.VENDOR_CODE = 'VND-002' AND s.STATUS_CODE = 'ACTIVE'
                    ON CONFLICT (CONTRACT_NUMBER) DO NOTHING
                    """);
        }

        Integer reqCount = jdbc.queryForObject("SELECT COUNT(*) FROM PROCUREMENT_REQUISITIONS", Integer.class);
        if (reqCount == null || reqCount == 0) {
            jdbc.update("""
                    INSERT INTO PROCUREMENT_REQUISITIONS (REQUISITION_NUMBER, REQUESTED_BY_USER_ID, REQUISITION_STATUS_ID, TITLE, JUSTIFICATION, NEEDED_BY_DATE)
                    SELECT 'J14-PR-2025-011', u.USER_ID, s.REQUISITION_STATUS_ID, 'Fictional calibration kit',
                           'Training request for non-operational demonstration equipment.', DATE '2025-08-15'
                    FROM APP_USERS u, REQUISITION_STATUSES s WHERE LOWER(u.USERNAME) = 'admin' AND s.STATUS_CODE = 'SUBMITTED'
                    ON CONFLICT (REQUISITION_NUMBER) DO NOTHING
                    """);
            jdbc.update("""
                    INSERT INTO REQUISITION_ITEMS (REQUISITION_ID, LINE_NUMBER, ITEM_DESCRIPTION, QUANTITY, UNIT_OF_MEASURE, ESTIMATED_UNIT_COST)
                    SELECT REQUISITION_ID, 1, 'Fictional calibration accessory', 2, 'piece', 12500.00
                    FROM PROCUREMENT_REQUISITIONS WHERE REQUISITION_NUMBER = 'J14-PR-2025-011'
                    ON CONFLICT (REQUISITION_ID, LINE_NUMBER) DO NOTHING
                    """);
        }

        Integer evalCount = jdbc.queryForObject("SELECT COUNT(*) FROM VENDOR_EVALUATIONS", Integer.class);
        if (evalCount == null || evalCount == 0) {
            jdbc.update("""
                    INSERT INTO VENDOR_EVALUATIONS (REQUISITION_ID, VENDOR_ID, EVALUATED_BY_USER_ID, SCORE, RECOMMENDATION)
                    SELECT r.REQUISITION_ID, v.VENDOR_ID, u.USER_ID, 86.50, 'Fictional sample assessment; verify documentation before award.'
                    FROM PROCUREMENT_REQUISITIONS r, VENDORS v, APP_USERS u
                    WHERE r.REQUISITION_NUMBER = 'J14-PR-2025-011' AND v.VENDOR_CODE = 'VND-001' AND LOWER(u.USERNAME) = 'admin'
                    ON CONFLICT (REQUISITION_ID, VENDOR_ID) DO NOTHING
                    """);
        }

        Integer invCount = jdbc.queryForObject("SELECT COUNT(*) FROM INVOICES", Integer.class);
        if (invCount == null || invCount == 0) {
            jdbc.update("""
                    INSERT INTO INVOICES (INVOICE_NUMBER, CONTRACT_ID, INVOICE_STATUS_ID, INVOICE_DATE, DUE_DATE, TOTAL_AMOUNT)
                    SELECT 'J14-INV-2025-030', c.CONTRACT_ID, s.INVOICE_STATUS_ID, DATE '2025-09-01', DATE '2025-09-30', 12500.00
                    FROM CONTRACTS c, INVOICE_STATUSES s WHERE c.CONTRACT_NUMBER = 'J14-CN-2025-004' AND s.STATUS_CODE = 'PARTIALLY_PAID'
                    ON CONFLICT (INVOICE_NUMBER) DO NOTHING
                    """);
            jdbc.update("""
                    INSERT INTO PAYMENTS (INVOICE_ID, PAYMENT_STATUS_ID, PAYMENT_REFERENCE, PAYMENT_DATE, AMOUNT, PAYMENT_METHOD)
                    SELECT i.INVOICE_ID, s.PAYMENT_STATUS_ID, 'J14-PAY-2025-012', DATE '2025-09-12', 5000.00, 'NEFT'
                    FROM INVOICES i, PAYMENT_STATUSES s WHERE i.INVOICE_NUMBER = 'J14-INV-2025-030' AND s.STATUS_CODE = 'PROCESSED'
                    ON CONFLICT (PAYMENT_REFERENCE) DO NOTHING
                    """);
        }
    }
}
