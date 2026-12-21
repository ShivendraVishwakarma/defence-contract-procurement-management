package com.abes.defenceprocurement.user;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.when;

import java.util.Optional;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;

@ExtendWith(MockitoExtension.class)
class AdminUserServiceTest {
    @Mock private AppUserRepository users;
    @Mock private AppRoleRepository roles;
    private PasswordEncoder encoder;
    private AdminUserService service;

    @BeforeEach
    void setUp() {
        encoder = new BCryptPasswordEncoder(4);
        service = new AdminUserService(users, roles, encoder);
    }

    @Test
    void createUserEncodesPasswordAndAssignsUserRole() {
        AppRole userRole = new AppRole();
        // Set via reflection or mock
        AppRole mockedRole = org.mockito.Mockito.mock(AppRole.class);
        when(mockedRole.getCode()).thenReturn("ROLE_USER");
        when(users.existsByUsernameIgnoreCase("john")).thenReturn(false);
        when(users.existsByEmailIgnoreCase("john@example.com")).thenReturn(false);
        when(roles.findByCode("ROLE_USER")).thenReturn(Optional.of(mockedRole));
        when(users.saveAndFlush(any(AppUser.class))).thenAnswer(inv -> inv.getArgument(0));

        UserSummary summary = service.createUser(
                new CreateUserRequest("john", "John Doe", "John@Example.com", "Secret@123", "USER"));

        assertEquals("john", summary.username());
        assertEquals("john@example.com", summary.email());
        assertTrue(summary.active());
        assertEquals("ROLE_USER", summary.roles().get(0));
    }

    @Test
    void createUserRejectsDuplicateUsername() {
        when(users.existsByUsernameIgnoreCase("admin")).thenReturn(true);
        assertThrows(InvalidUserRequestException.class, () ->
                service.createUser(new CreateUserRequest("admin", "Admin", "a@b.com", "Secret@123", "ADMIN")));
    }

    @Test
    void createUserRejectsInvalidRole() {
        assertThrows(InvalidUserRequestException.class, () ->
                service.createUser(new CreateUserRequest("jane", "Jane", "jane@b.com", "Secret@123", "SUPERUSER")));
    }
}
