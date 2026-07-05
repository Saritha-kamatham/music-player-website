package com.musicplayer.controller;

import com.musicplayer.entity.RecentlyPlayed;
import com.musicplayer.entity.Song;
import com.musicplayer.entity.User;
import com.musicplayer.service.RecentlyPlayedService;
import com.musicplayer.service.SongService;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/songs")
public class SongController {

    @Autowired
    private SongService songService;

    @Autowired
    private RecentlyPlayedService recentlyPlayedService;

    @GetMapping
    public ResponseEntity<List<Song>> getAllSongs() {
        return ResponseEntity.ok(songService.getAllSongs());
    }

    @GetMapping("/search")
    public ResponseEntity<List<Song>> searchSongs(@RequestParam String query) {
        return ResponseEntity.ok(songService.searchSongs(query));
    }

    @PostMapping("/{id}/play")
    public ResponseEntity<?> logSongPlay(@PathVariable Long id, HttpSession session) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        if (loggedInUser == null) {
            return ResponseEntity.status(401).body("User not logged in");
        }
        try {
            RecentlyPlayed play = recentlyPlayedService.logPlay(loggedInUser.getId(), id);
            Map<String, Object> response = new HashMap<>();
            response.put("success", true);
            response.put("songId", id);
            response.put("playedAt", play.getPlayedAt());
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            return ResponseEntity.badRequest().body(e.getMessage());
        }
    }
}
