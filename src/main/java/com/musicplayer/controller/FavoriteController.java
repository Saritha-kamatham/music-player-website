package com.musicplayer.controller;

import com.musicplayer.entity.Playlist;
import com.musicplayer.entity.Song;
import com.musicplayer.entity.User;
import com.musicplayer.service.FavoriteService;
import com.musicplayer.service.PlaylistService;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.stream.Collectors;

@Controller
@RequestMapping("/favorites")
public class FavoriteController {

    @Autowired
    private FavoriteService favoriteService;

    @Autowired
    private PlaylistService playlistService;

    @GetMapping
    public String showFavoritesPage(HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        
        List<Song> favoriteSongs = favoriteService.getFavoritesByUser(loggedInUser.getId());
        List<Playlist> playlists = playlistService.getPlaylistsByUser(loggedInUser.getId());
        
        Set<Long> favoriteSongIds = favoriteSongs.stream().map(Song::getId).collect(Collectors.toSet());

        model.addAttribute("songs", favoriteSongs);
        model.addAttribute("playlists", playlists);
        model.addAttribute("favoriteSongIds", favoriteSongIds);
        model.addAttribute("user", loggedInUser);
        
        return "favorites";
    }

    @PostMapping("/toggle")
    @ResponseBody
    public ResponseEntity<Map<String, Object>> toggleFavorite(@RequestParam Long songId, HttpSession session) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        Map<String, Object> response = new HashMap<>();
        
        if (loggedInUser == null) {
            response.put("success", false);
            response.put("message", "User not logged in");
            return ResponseEntity.status(401).body(response);
        }

        try {
            boolean isFav = favoriteService.toggleFavorite(loggedInUser.getId(), songId);
            response.put("success", true);
            response.put("isFavorite", isFav);
            response.put("message", isFav ? "Added to Favorites" : "Removed from Favorites");
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            response.put("success", false);
            response.put("message", e.getMessage());
            return ResponseEntity.badRequest().body(response);
        }
    }
}
