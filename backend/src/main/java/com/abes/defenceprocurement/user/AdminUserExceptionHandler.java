package com.abes.defenceprocurement.user;

import com.abes.defenceprocurement.auth.ApiMessage;
import org.springframework.core.Ordered;
import org.springframework.core.annotation.Order;
import org.springframework.http.ResponseEntity;
import org.springframework.http.converter.HttpMessageNotReadableException;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice(assignableTypes = AdminUserController.class)
@Order(Ordered.HIGHEST_PRECEDENCE)
public class AdminUserExceptionHandler {
    @ExceptionHandler(UserNotFoundException.class)
    public ResponseEntity<ApiMessage> notFound(UserNotFoundException ex) {
        return ResponseEntity.status(404).body(new ApiMessage(ex.getMessage()));
    }

    @ExceptionHandler({
            InvalidUserRequestException.class,
            MethodArgumentNotValidException.class,
            HttpMessageNotReadableException.class
    })
    public ResponseEntity<ApiMessage> badRequest(Exception ex) {
        String msg = ex instanceof InvalidUserRequestException ? ex.getMessage() : "User request is invalid";
        return ResponseEntity.badRequest().body(new ApiMessage(msg));
    }
}
