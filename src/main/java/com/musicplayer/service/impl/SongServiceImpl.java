package com.musicplayer.service.impl;

import com.musicplayer.entity.Song;
import com.musicplayer.repository.SongRepository;
import com.musicplayer.service.SongService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class SongServiceImpl implements SongService {

    @Autowired
    private SongRepository songRepository;

    @Override
    public List<Song> getAllSongs() {
        return songRepository.findAllWithRelations();
    }

    @Override
    public Song getSongById(Long id) {
        return songRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Song not found with id: " + id));
    }

    @Override
    public Song saveSong(Song song) {
        return songRepository.save(song);
    }

    @Override
    public Song updateSong(Long id, Song songDetails) {
        Song song = getSongById(id);
        song.setTitle(songDetails.getTitle());
        song.setArtist(songDetails.getArtist());
        song.setAlbum(songDetails.getAlbum());
        song.setCategory(songDetails.getCategory());
        song.setDuration(songDetails.getDuration());
        if (songDetails.getFilePath() != null && !songDetails.getFilePath().isEmpty()) {
            song.setFilePath(songDetails.getFilePath());
        }
        if (songDetails.getImagePath() != null && !songDetails.getImagePath().isEmpty()) {
            song.setImagePath(songDetails.getImagePath());
        }
        if (songDetails.getLyrics() != null) {
            song.setLyrics(songDetails.getLyrics());
        }
        return songRepository.save(song);
    }

    @Override
    public void deleteSong(Long id) {
        Song song = getSongById(id);
        songRepository.delete(song);
    }

    @Override
    public List<Song> searchSongs(String query) {
        if (query == null || query.trim().isEmpty()) {
            return getAllSongs();
        }
        return songRepository.searchSongs(query);
    }

    @Override
    public List<Song> getSongsByCategory(Long categoryId) {
        return songRepository.findByCategoryId(categoryId);
    }

    @Override
    public List<Song> getSongsByArtist(Long artistId) {
        return songRepository.findByArtistId(artistId);
    }

    @Override
    public List<Song> getSongsByAlbum(Long albumId) {
        return songRepository.findByAlbumId(albumId);
    }

    @Override
    public long getTotalSongsCount() {
        return songRepository.count();
    }
}
