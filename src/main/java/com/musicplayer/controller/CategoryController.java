package com.musicplayer.controller;

import com.musicplayer.entity.Category;
import com.musicplayer.entity.User;
import com.musicplayer.service.CategoryService;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import java.util.List;

@Controller
@RequestMapping("/categories")
public class CategoryController {

    @Autowired
    private CategoryService categoryService;

    @GetMapping
    public String listCategories(HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        List<Category> categories = categoryService.getAllCategories();
        model.addAttribute("categories", categories);
        model.addAttribute("user", loggedInUser);
        return "redirect:/"; // Categories are shown as pills on the home page dashboard
    }

    @GetMapping("/{id}")
    public String filterByCategory(@PathVariable Long id) {
        return "redirect:/?categoryId=" + id;
    }
}
