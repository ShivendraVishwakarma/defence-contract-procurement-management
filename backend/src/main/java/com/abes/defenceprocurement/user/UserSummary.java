package com.abes.defenceprocurement.user;

import java.time.LocalDateTime;
import java.util.List;

public record UserSummary(
        Long id,
        String username,
        String displayName,
        String email,
        boolean active,
        List<String> roles,
        LocalDateTime createdAt
) {
    public static UserSummary from(AppUser user) {
        List<String> roleCodes = user.getRoles().stream().map(AppRole::getCode).sorted().toList();
        return new UserSummary(
                user.getId(),
                user.getUsername(),
                user.getDisplayName(),
                user.getEmail(),
                user.isActive(),
                roleCodes,
                user.getCreatedAt()
        );
    }
}
