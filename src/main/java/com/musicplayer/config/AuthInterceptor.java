package com.musicplayer.config;

import com.musicplayer.entity.User;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;
import org.springframework.stereotype.Component;
import org.springframework.web.servlet.HandlerInterceptor;

@Component
public class AuthInterceptor implements HandlerInterceptor {

    @Override
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) throws Exception {
        HttpSession session = request.getSession(false);
        User loggedInUser = (session != null) ? (User) session.getAttribute("loggedInUser") : null;

        String uri = request.getRequestURI();
        request.setAttribute("currentUri", uri);

        // Admin paths require ADMIN role
        if (uri.startsWith("/admin")) {
            if (loggedInUser == null) {
                response.sendRedirect("/login?error=Please log in to access this page");
                return false;
            }
            if (!"ADMIN".equals(loggedInUser.getRole())) {
                response.sendError(HttpServletResponse.SC_FORBIDDEN, "Access Denied: Admin role required");
                return false;
            }
        }

        // General secure paths require login
        if (loggedInUser == null) {
            if ("/".equals(uri) || "/home".equals(uri)) {
                response.sendRedirect("/login");
            } else {
                response.sendRedirect("/login?error=Please log in to continue");
            }
            return false;
        }

        return true;
    }
}
