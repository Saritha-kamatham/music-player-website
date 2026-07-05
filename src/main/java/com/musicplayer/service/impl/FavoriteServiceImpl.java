package com.musicplayer.service.impl;

import com.musicplayer.entity.Favorite;
import com.musicplayer.entity.Song;
import com.musicplayer.entity.User;
import com.musicplayer.repository.FavoriteRepository;
import com.musicplayer.repository.SongRepository;
import com.musicplayer.repository.UserRepository;
import com.musicplayer.service.FavoriteService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.util.List;
import java.util.Optional;
import java.util.stream.Collectors;

@Service
@Transactional
public class FavoriteServiceImpl implements FavoriteService {

    @Autowired
    private FavoriteRepository favoriteRepository;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private SongRepository songRepository;

    @Override
    public List<Song> getFavoritesByUser(Long userId) {
        return favoriteRepository.findByUserId(userId).stream()
                .map(Favorite::getSong)
                .collect(Collectors.toList());
    }

    @Override
    public boolean isFavorite(Long userId, Long songId) {
        if (userId == null || songId == null) {
            return false;
        }
        return favoriteRepository.existsByUserIdAndSongId(userId, songId);
    }

    @Override
    public boolean toggleFavorite(Long userId, Long songId) {
        Optional<Favorite> favoriteOpt = favoriteRepository.findByUserIdAndSongId(userId, songId);
        if (favoriteOpt.isPresent()) {
            favoriteRepository.delete(favoriteOpt.get());
            return false; // Now unfavorited
        } else {
            User user = userRepository.findById(userId)
                    .orElseThrow(() -> new IllegalArgumentException("User not found with id: " + userId));
            Song song = songRepository.findById(songId)
                    .orElseThrow(() -> new IllegalArgumentException("Song not found with id: " + songId));
            
            Favorite favorite = new Favorite();
            favorite.setUser(user);
            favorite.setSong(song);
            favoriteRepository.save(favorite);
            return true; // Now favorited
        }
    }

    @Override
    public long getTotalFavoritesCount() {
        return favoriteRepository.count();
    }
}
