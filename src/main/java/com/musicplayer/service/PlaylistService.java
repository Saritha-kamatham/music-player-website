package com.musicplayer.service;

import com.musicplayer.entity.Playlist;
import java.util.List;

public interface PlaylistService {
    List<Playlist> getPlaylistsByUser(Long userId);
    Playlist getPlaylistById(Long id);
    Playlist createPlaylist(String name, Long userId);
    Playlist renamePlaylist(Long playlistId, String newName);
    void deletePlaylist(Long id);
    Playlist addSongToPlaylist(Long playlistId, Long songId);
    Playlist removeSongFromPlaylist(Long playlistId, Long songId);
    long getTotalPlaylistsCount();
}
