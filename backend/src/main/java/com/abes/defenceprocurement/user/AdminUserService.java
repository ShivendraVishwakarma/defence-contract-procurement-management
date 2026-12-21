package com.abes.defenceprocurement.user;

import java.util.List;
import java.util.Locale;
import java.util.Set;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class AdminUserService {
    private final AppUserRepository users;
    private final AppRoleRepository roles;
    private final PasswordEncoder passwordEncoder;

    public AdminUserService(AppUserRepository users, AppRoleRepository roles, PasswordEncoder passwordEncoder) {
        this.users = users;
        this.roles = roles;
        this.passwordEncoder = passwordEncoder;
    }

    @Transactional(readOnly = true)
    public List<UserSummary> listUsers() {
        return users.findAllByOrderByIdAsc().stream().map(UserSummary::from).toList();
    }

    @Transactional
    public UserSummary createUser(CreateUserRequest request) {
        String username = request.username().trim();
        String email = request.email().trim().toLowerCase(Locale.ROOT);
        String displayName = request.displayName().trim();
        String roleCode = normalizeRoleCode(request.role());

        if (users.existsByUsernameIgnoreCase(username)) {
            throw new InvalidUserRequestException("Username already exists");
        }
        if (users.existsByEmailIgnoreCase(email)) {
            throw new InvalidUserRequestException("Email already exists");
        }

        AppRole role = roles.findByCode(roleCode)
                .orElseThrow(() -> new InvalidUserRequestException("Role does not exist: " + roleCode));

        AppUser created = new AppUser(
                username,
                displayName,
                email,
                passwordEncoder.encode(request.password()),
                Set.of(role)
        );

        try {
            return UserSummary.from(users.saveAndFlush(created));
        } catch (DataIntegrityViolationException ex) {
            throw new InvalidUserRequestException("User conflicts with existing records");
        }
    }

    @Transactional
    public UserSummary updateUserStatus(Long targetUserId, boolean active, Long currentAdminId) {
        if (!active && targetUserId.equals(currentAdminId)) {
            throw new InvalidUserRequestException("You cannot deactivate your own admin account");
        }
        AppUser user = users.findById(targetUserId).orElseThrow(() -> new UserNotFoundException(targetUserId));
        user.setActiveFlag(active ? "Y" : "N");
        return UserSummary.from(users.saveAndFlush(user));
    }

    private String normalizeRoleCode(String input) {
        String clean = input.trim().toUpperCase(Locale.ROOT);
        if ("ADMIN".equals(clean) || "ROLE_ADMIN".equals(clean)) {
            return "ROLE_ADMIN";
        }
        if ("USER".equals(clean) || "ROLE_USER".equals(clean)) {
            return "ROLE_USER";
        }
        throw new InvalidUserRequestException("Role must be ADMIN or USER");
    }
}
