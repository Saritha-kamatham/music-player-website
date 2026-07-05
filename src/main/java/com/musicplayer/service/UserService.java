package com.musicplayer.service;

import com.musicplayer.entity.User;
import java.util.List;

public interface UserService {
    User registerUser(User user);
    User loginUser(String username, String password);
    User updateUserProfile(Long id, User userDetails);
    User getUserById(Long id);
    long getTotalUsersCount();
    List<User> getAllUsers();
}
