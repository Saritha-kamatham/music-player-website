package com.musicplayer.service.impl;

import com.musicplayer.entity.Playlist;
import com.musicplayer.entity.Song;
import com.musicplayer.entity.User;
import com.musicplayer.repository.PlaylistRepository;
import com.musicplayer.repository.SongRepository;
import com.musicplayer.repository.UserRepository;
import com.musicplayer.service.PlaylistService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class PlaylistServiceImpl implements PlaylistService {

    @Autowired
    private PlaylistRepository playlistRepository;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private SongRepository songRepository;

    @Override
    public List<Playlist> getPlaylistsByUser(Long userId) {
        return playlistRepository.findByUserId(userId);
    }

    @Override
    public Playlist getPlaylistById(Long id) {
        return playlistRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Playlist not found with id: " + id));
    }

    @Override
    public Playlist createPlaylist(String name, Long userId) {
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new IllegalArgumentException("User not found with id: " + userId));
        Playlist playlist = new Playlist();
        playlist.setName(name);
        playlist.setUser(user);
        playlist.setCoverPath("/images/default-playlist.jpg");
        return playlistRepository.save(playlist);
    }

    @Override
    public Playlist renamePlaylist(Long playlistId, String newName) {
        Playlist playlist = getPlaylistById(playlistId);
        playlist.setName(newName);
        return playlistRepository.save(playlist);
    }

    @Override
    public void deletePlaylist(Long id) {
        Playlist playlist = getPlaylistById(id);
        playlistRepository.delete(playlist);
    }

    @Override
    public Playlist addSongToPlaylist(Long playlistId, Long songId) {
        Playlist playlist = getPlaylistById(playlistId);
        Song song = songRepository.findById(songId)
                .orElseThrow(() -> new IllegalArgumentException("Song not found with id: " + songId));
        
        if (!playlist.getSongs().contains(song)) {
            playlist.getSongs().add(song);
            // Update playlist cover with the song's cover if it has one and playlist still has the default cover
            if (song.getImagePath() != null && !song.getImagePath().isEmpty() && 
                "/images/default-playlist.jpg".equals(playlist.getCoverPath())) {
                playlist.setCoverPath(song.getImagePath());
            }
            playlist = playlistRepository.save(playlist);
        }
        return playlist;
    }

    @Override
    public Playlist removeSongFromPlaylist(Long playlistId, Long songId) {
        Playlist playlist = getPlaylistById(playlistId);
        Song song = songRepository.findById(songId)
                .orElseThrow(() -> new IllegalArgumentException("Song not found with id: " + songId));
        
        playlist.getSongs().remove(song);
        // If empty, set back to default cover
        if (playlist.getSongs().isEmpty()) {
            playlist.setCoverPath("/images/default-playlist.jpg");
        } else {
            // Update cover with the first song's cover
            Song firstSong = playlist.getSongs().get(0);
            if (firstSong.getImagePath() != null && !firstSong.getImagePath().isEmpty()) {
                playlist.setCoverPath(firstSong.getImagePath());
            }
        }
        return playlistRepository.save(playlist);
    }

    @Override
    public long getTotalPlaylistsCount() {
        return playlistRepository.count();
    }
}
