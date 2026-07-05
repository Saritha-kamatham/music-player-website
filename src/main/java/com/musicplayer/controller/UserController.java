package com.musicplayer.controller;

import com.musicplayer.entity.User;
import com.musicplayer.service.UserService;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.ResponseBody;

@Controller
public class UserController {

    @Autowired
    private UserService userService;

    @Autowired
    private com.musicplayer.repository.UserRepository userRepo;
    @Autowired
    private com.musicplayer.repository.SongRepository songRepo;
    @Autowired
    private com.musicplayer.repository.ArtistRepository artistRepo;
    @Autowired
    private com.musicplayer.repository.AlbumRepository albumRepo;
    @Autowired
    private com.musicplayer.repository.CategoryRepository categoryRepo;

    @GetMapping("/login/debug")
    @ResponseBody
    public Object debugUsers() {
        return userService.getAllUsers();
    }

    @GetMapping("/login/debug/db")
    @ResponseBody
    public Object debugDatabase() {
        java.util.Map<String, Object> stats = new java.util.HashMap<>();
        try {
            stats.put("usersCount", userRepo.count());
            stats.put("songsCount", songRepo.count());
            stats.put("artistsCount", artistRepo.count());
            stats.put("albumsCount", albumRepo.count());
            stats.put("categoriesCount", categoryRepo.count());
        } catch (Exception e) {
            stats.put("error", e.getMessage());
        }
        return stats;
    }

    @GetMapping("/login")
    public String showLoginPage(HttpSession session, Model model, @RequestParam(required = false) String error) {
        if (session.getAttribute("loggedInUser") != null) {
            return "redirect:/";
        }
        if (error != null) {
            model.addAttribute("error", error);
        }
        return "login";
    }

    @PostMapping("/login")
    public String login(@RequestParam String username, @RequestParam String password, HttpSession session, Model model) {
        try {
            User user = userService.loginUser(username, password);
            session.setAttribute("loggedInUser", user);
            return "redirect:/";
        } catch (IllegalArgumentException e) {
            model.addAttribute("error", e.getMessage());
            return "login";
        }
    }

    @GetMapping("/register")
    public String showRegisterPage(HttpSession session) {
        if (session.getAttribute("loggedInUser") != null) {
            return "redirect:/";
        }
        return "register";
    }

    @PostMapping("/register")
    public String register(@ModelAttribute User user, Model model) {
        try {
            // Assign default avatar and role
            user.setAvatar("avatar-default");
            user.setRole("USER");
            userService.registerUser(user);
            return "redirect:/login?success=Registration successful! Please log in.";
        } catch (IllegalArgumentException e) {
            model.addAttribute("error", e.getMessage());
            return "register";
        }
    }

    @GetMapping("/logout")
    public String logout(HttpSession session) {
        session.removeAttribute("loggedInUser");
        session.invalidate();
        return "redirect:/login?logout=Successfully logged out";
    }

    @GetMapping("/profile")
    public String showProfilePage(HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        // Reload user from db to get fresh data
        User user = userService.getUserById(loggedInUser.getId());
        model.addAttribute("user", user);
        return "profile";
    }

    @PostMapping("/profile/edit")
    public String editProfile(@ModelAttribute User userDetails, HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        try {
            User updatedUser = userService.updateUserProfile(loggedInUser.getId(), userDetails);
            session.setAttribute("loggedInUser", updatedUser);
            return "redirect:/profile?success=Profile updated successfully";
        } catch (IllegalArgumentException e) {
            model.addAttribute("error", e.getMessage());
            model.addAttribute("user", userDetails);
            return "profile";
        }
    }
}
