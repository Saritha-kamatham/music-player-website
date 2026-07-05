package com.musicplayer.service;

import com.musicplayer.entity.Artist;
import java.util.List;

public interface ArtistService {
    List<Artist> getAllArtists();
    Artist getArtistById(Long id);
    Artist saveArtist(Artist artist);
    Artist updateArtist(Long id, Artist artistDetails);
    void deleteArtist(Long id);
    long getTotalArtistsCount();
}
