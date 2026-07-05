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
@RequestMapping("/playlists")
public class PlaylistController {

    @Autowired
    private PlaylistService playlistService;

    @Autowired
    private FavoriteService favoriteService;

    @GetMapping
    public String showPlaylistsPage(HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        List<Playlist> playlists = playlistService.getPlaylistsByUser(loggedInUser.getId());
        model.addAttribute("playlists", playlists);
        model.addAttribute("user", loggedInUser);
        return "playlist";
    }

    @GetMapping("/{id}")
    public String showPlaylistDetail(@PathVariable Long id, HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        Playlist playlist = playlistService.getPlaylistById(id);
        
        // Verify owner
        if (!playlist.getUser().getId().equals(loggedInUser.getId())) {
            return "redirect:/playlists?error=Access Denied";
        }

        List<Playlist> playlists = playlistService.getPlaylistsByUser(loggedInUser.getId());
        List<Song> favoriteSongs = favoriteService.getFavoritesByUser(loggedInUser.getId());
        Set<Long> favoriteSongIds = favoriteSongs.stream().map(Song::getId).collect(Collectors.toSet());

        model.addAttribute("playlist", playlist);
        model.addAttribute("playlists", playlists);
        model.addAttribute("songs", playlist.getSongs());
        model.addAttribute("favoriteSongIds", favoriteSongIds);
        model.addAttribute("user", loggedInUser);

        return "playlist"; // Reuse the playlist template but show details if detail is present
    }

    @PostMapping("/create")
    @ResponseBody
    public ResponseEntity<Map<String, Object>> createPlaylist(@RequestParam String name, HttpSession session) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        Map<String, Object> response = new HashMap<>();
        
        if (name == null || name.trim().isEmpty()) {
            response.put("success", false);
            response.put("message", "Playlist name cannot be empty");
            return ResponseEntity.badRequest().body(response);
        }

        try {
            Playlist playlist = playlistService.createPlaylist(name.trim(), loggedInUser.getId());
            response.put("success", true);
            response.put("playlistId", playlist.getId());
            response.put("playlistName", playlist.getName());
            response.put("message", "Playlist created successfully!");
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            response.put("success", false);
            response.put("message", e.getMessage());
            return ResponseEntity.badRequest().body(response);
        }
    }

    @PostMapping("/{id}/rename")
    @ResponseBody
    public ResponseEntity<Map<String, Object>> renamePlaylist(@PathVariable Long id, @RequestParam String newName, HttpSession session) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        Map<String, Object> response = new HashMap<>();
        
        try {
            Playlist playlist = playlistService.getPlaylistById(id);
            if (!playlist.getUser().getId().equals(loggedInUser.getId())) {
                response.put("success", false);
                response.put("message", "Unauthorized action");
                return ResponseEntity.status(403).body(response);
            }

            playlistService.renamePlaylist(id, newName.trim());
            response.put("success", true);
            response.put("message", "Playlist renamed successfully!");
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            response.put("success", false);
            response.put("message", e.getMessage());
            return ResponseEntity.badRequest().body(response);
        }
    }

    @PostMapping("/{id}/delete")
    public String deletePlaylist(@PathVariable Long id, HttpSession session) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        Playlist playlist = playlistService.getPlaylistById(id);
        
        if (playlist.getUser().getId().equals(loggedInUser.getId())) {
            playlistService.deletePlaylist(id);
        }
        return "redirect:/playlists";
    }

    @PostMapping("/{id}/add-song")
    @ResponseBody
    public ResponseEntity<Map<String, Object>> addSong(@PathVariable Long id, @RequestParam Long songId, HttpSession session) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        Map<String, Object> response = new HashMap<>();
        
        try {
            Playlist playlist = playlistService.getPlaylistById(id);
            if (!playlist.getUser().getId().equals(loggedInUser.getId())) {
                response.put("success", false);
                response.put("message", "Unauthorized action");
                return ResponseEntity.status(403).body(response);
            }

            playlistService.addSongToPlaylist(id, songId);
            response.put("success", true);
            response.put("message", "Song added to playlist '" + playlist.getName() + "'!");
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            response.put("success", false);
            response.put("message", e.getMessage());
            return ResponseEntity.badRequest().body(response);
        }
    }

    @PostMapping("/{id}/remove-song")
    @ResponseBody
    public ResponseEntity<Map<String, Object>> removeSong(@PathVariable Long id, @RequestParam Long songId, HttpSession session) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        Map<String, Object> response = new HashMap<>();
        
        try {
            Playlist playlist = playlistService.getPlaylistById(id);
            if (!playlist.getUser().getId().equals(loggedInUser.getId())) {
                response.put("success", false);
                response.put("message", "Unauthorized action");
                return ResponseEntity.status(403).body(response);
            }

            playlistService.removeSongFromPlaylist(id, songId);
            response.put("success", true);
            response.put("message", "Song removed from playlist!");
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            response.put("success", false);
            response.put("message", e.getMessage());
            return ResponseEntity.badRequest().body(response);
        }
    }
}
