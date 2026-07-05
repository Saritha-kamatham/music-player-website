package com.musicplayer.service.impl;

import com.musicplayer.entity.Album;
import com.musicplayer.repository.AlbumRepository;
import com.musicplayer.service.AlbumService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class AlbumServiceImpl implements AlbumService {

    @Autowired
    private AlbumRepository albumRepository;

    @Override
    public List<Album> getAllAlbums() {
        return albumRepository.findAll();
    }

    @Override
    public Album getAlbumById(Long id) {
        return albumRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Album not found with id: " + id));
    }

    @Override
    public Album saveAlbum(Album album) {
        return albumRepository.save(album);
    }

    @Override
    public Album updateAlbum(Long id, Album albumDetails) {
        Album album = getAlbumById(id);
        album.setName(albumDetails.getName());
        album.setArtist(albumDetails.getArtist());
        album.setReleaseYear(albumDetails.getReleaseYear());
        if (albumDetails.getCoverPath() != null && !albumDetails.getCoverPath().isEmpty()) {
            album.setCoverPath(albumDetails.getCoverPath());
        }
        return albumRepository.save(album);
    }

    @Override
    public void deleteAlbum(Long id) {
        Album album = getAlbumById(id);
        albumRepository.delete(album);
    }

    @Override
    public List<Album> getAlbumsByArtist(Long artistId) {
        return albumRepository.findByArtistId(artistId);
    }

    @Override
    public long getTotalAlbumsCount() {
        return albumRepository.count();
    }
}
