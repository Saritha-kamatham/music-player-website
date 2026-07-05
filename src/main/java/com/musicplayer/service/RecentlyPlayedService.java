package com.musicplayer.service;

import com.musicplayer.entity.RecentlyPlayed;
import com.musicplayer.entity.Song;
import java.util.List;

public interface RecentlyPlayedService {
    List<Song> getRecentlyPlayed(Long userId);
    RecentlyPlayed logPlay(Long userId, Long songId);
    RecentlyPlayed getLastPlayed(Long userId);
}
