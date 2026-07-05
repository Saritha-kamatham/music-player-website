package com.musicplayer.service;

import com.musicplayer.entity.Album;
import java.util.List;

public interface AlbumService {
    List<Album> getAllAlbums();
    Album getAlbumById(Long id);
    Album saveAlbum(Album album);
    Album updateAlbum(Long id, Album albumDetails);
    void deleteAlbum(Long id);
    List<Album> getAlbumsByArtist(Long artistId);
    long getTotalAlbumsCount();
}
