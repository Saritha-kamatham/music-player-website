package com.musicplayer.service;

import com.musicplayer.entity.Song;
import java.util.List;

public interface SongService {
    List<Song> getAllSongs();
    Song getSongById(Long id);
    Song saveSong(Song song);
    Song updateSong(Long id, Song songDetails);
    void deleteSong(Long id);
    List<Song> searchSongs(String query);
    List<Song> getSongsByCategory(Long categoryId);
    List<Song> getSongsByArtist(Long artistId);
    List<Song> getSongsByAlbum(Long albumId);
    long getTotalSongsCount();
}
