package com.musicplayer.service;

import com.musicplayer.entity.Song;
import java.util.List;

public interface FavoriteService {
    List<Song> getFavoritesByUser(Long userId);
    boolean isFavorite(Long userId, Long songId);
    boolean toggleFavorite(Long userId, Long songId);
    long getTotalFavoritesCount();
}
