package com.musicplayer.service.impl;

import com.musicplayer.entity.Category;
import com.musicplayer.repository.CategoryRepository;
import com.musicplayer.service.CategoryService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class CategoryServiceImpl implements CategoryService {

    @Autowired
    private CategoryRepository categoryRepository;

    @Override
    public List<Category> getAllCategories() {
        return categoryRepository.findAll();
    }

    @Override
    public Category getCategoryById(Long id) {
        return categoryRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Category not found with id: " + id));
    }

    @Override
    public Category saveCategory(Category category) {
        if (categoryRepository.findByNameIgnoreCase(category.getName()).isPresent()) {
            throw new IllegalArgumentException("Category with name '" + category.getName() + "' already exists!");
        }
        return categoryRepository.save(category);
    }

    @Override
    public Category updateCategory(Long id, Category categoryDetails) {
        Category category = getCategoryById(id);
        
        // If name is changing, check for uniqueness
        if (!category.getName().equalsIgnoreCase(categoryDetails.getName())) {
            if (categoryRepository.findByNameIgnoreCase(categoryDetails.getName()).isPresent()) {
                throw new IllegalArgumentException("Category with name '" + categoryDetails.getName() + "' already exists!");
            }
            category.setName(categoryDetails.getName());
        }
        
        category.setDescription(categoryDetails.getDescription());
        return categoryRepository.save(category);
    }

    @Override
    public void deleteCategory(Long id) {
        Category category = getCategoryById(id);
        categoryRepository.delete(category);
    }

    @Override
    public long getTotalCategoriesCount() {
        return categoryRepository.count();
    }
}
