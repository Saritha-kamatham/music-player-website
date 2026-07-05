package com.musicplayer.controller;

import com.musicplayer.entity.Song;
import com.musicplayer.repository.SongRepository;
import com.musicplayer.service.JioSaavnService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.util.HashMap;
import java.util.Map;

@RestController
@RequestMapping("/api/songs")
public class JioSaavnController {

    @Autowired
    private SongRepository songRepository;

    @Autowired
    private JioSaavnService jioSaavnService;

    @GetMapping("/stream")
    public ResponseEntity<Map<String, Object>> getStreamUrl(@RequestParam("songId") Long songId) {
        Map<String, Object> response = new HashMap<>();
        try {
            Song song = songRepository.findById(songId).orElse(null);
            if (song == null) {
                response.put("success", false);
                response.put("message", "Song not found");
                return ResponseEntity.status(404).body(response);
            }

            String file = song.getFilePath();
            String streamUrl = file;

            // If it is a JioSaavn URL, resolve the direct stream link
            if (file != null && (file.contains("jiosaavn.com") || file.contains("saavn"))) {
                String resolved = jioSaavnService.resolveStreamUrl(file);
                if (resolved != null && !resolved.trim().isEmpty()) {
                    streamUrl = resolved;
                }
            }

            response.put("success", true);
            response.put("streamUrl", streamUrl);
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            response.put("success", false);
            response.put("message", "Error resolving stream: " + e.getMessage());
            return ResponseEntity.status(500).body(response);
        }
    }

    @GetMapping("/lyrics")
    public ResponseEntity<Map<String, Object>> getLyrics(@RequestParam("songId") Long songId) {
        Map<String, Object> response = new HashMap<>();
        try {
            Song song = songRepository.findById(songId).orElse(null);
            if (song == null) {
                response.put("success", false);
                response.put("message", "Song not found");
                return ResponseEntity.status(404).body(response);
            }

            String file = song.getFilePath();
            String lyrics = song.getLyrics();

            // Try to resolve live official lyrics from JioSaavn first
            if (file != null && (file.contains("jiosaavn.com") || file.contains("saavn"))) {
                String liveLyrics = jioSaavnService.resolveLyrics(file);
                if (liveLyrics != null && !liveLyrics.trim().isEmpty()) {
                    // Convert raw lyrics to plain LRC format if not already timed
                    lyrics = convertToLrc(liveLyrics, song.getTitle());
                }
            }

            response.put("success", true);
            response.put("lyrics", lyrics);
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            response.put("success", false);
            response.put("message", "Error fetching lyrics: " + e.getMessage());
            return ResponseEntity.status(500).body(response);
        }
    }

    private String convertToLrc(String rawLyrics, String title) {
        // Since JioSaavn returns plain text paragraphs, we space them out into
        // standard time brackets so they scroll nicely over the course of the song.
        String[] lines = rawLyrics.split("\n");
        StringBuilder lrc = new StringBuilder();
        lrc.append("[00:00] (Music Intro - ").append(title).append(")\n");
        
        int interval = 8; // seconds per line
        int currentTime = 4;
        
        for (String line : lines) {
            String trimmed = line.trim();
            if (trimmed.isEmpty()) continue;
            
            int min = currentTime / 60;
            int sec = currentTime % 60;
            lrc.append(String.format("[%02d:%02d] %s\n", min, sec, trimmed));
            currentTime += interval;
        }
        
        lrc.append(String.format("[%02d:%02d] (Outro - End of Song)\n", currentTime / 60, currentTime % 60));
        return lrc.toString();
    }
}
