package com.musicplayer.service.impl;

import com.musicplayer.entity.RecentlyPlayed;
import com.musicplayer.entity.Song;
import com.musicplayer.entity.User;
import com.musicplayer.repository.RecentlyPlayedRepository;
import com.musicplayer.repository.SongRepository;
import com.musicplayer.repository.UserRepository;
import com.musicplayer.service.RecentlyPlayedService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.time.LocalDateTime;
import java.util.List;
import java.util.Optional;
import java.util.stream.Collectors;

@Service
@Transactional
public class RecentlyPlayedServiceImpl implements RecentlyPlayedService {

    @Autowired
    private RecentlyPlayedRepository recentlyPlayedRepository;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private SongRepository songRepository;

    @Override
    public List<Song> getRecentlyPlayed(Long userId) {
        return recentlyPlayedRepository.findTop10ByUserIdOrderByPlayedAtDesc(userId).stream()
                .map(RecentlyPlayed::getSong)
                .collect(Collectors.toList());
    }

    @Override
    public RecentlyPlayed logPlay(Long userId, Long songId) {
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new IllegalArgumentException("User not found with id: " + userId));
        Song song = songRepository.findById(songId)
                .orElseThrow(() -> new IllegalArgumentException("Song not found with id: " + songId));

        Optional<RecentlyPlayed> existingPlay = recentlyPlayedRepository.findByUserIdAndSongId(userId, songId);
        
        RecentlyPlayed playRecord;
        if (existingPlay.isPresent()) {
            playRecord = existingPlay.get();
            playRecord.setPlayedAt(LocalDateTime.now());
        } else {
            playRecord = new RecentlyPlayed();
            playRecord.setUser(user);
            playRecord.setSong(song);
            playRecord.setPlayedAt(LocalDateTime.now());
        }
        
        return recentlyPlayedRepository.save(playRecord);
    }

    @Override
    public RecentlyPlayed getLastPlayed(Long userId) {
        return recentlyPlayedRepository.findFirstByUserIdOrderByPlayedAtDesc(userId).orElse(null);
    }
}
