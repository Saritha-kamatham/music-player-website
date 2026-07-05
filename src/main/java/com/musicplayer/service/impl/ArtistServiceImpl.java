package com.musicplayer.service.impl;

import com.musicplayer.entity.Artist;
import com.musicplayer.repository.ArtistRepository;
import com.musicplayer.service.ArtistService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class ArtistServiceImpl implements ArtistService {

    @Autowired
    private ArtistRepository artistRepository;

    @Override
    public List<Artist> getAllArtists() {
        return artistRepository.findAll();
    }

    @Override
    public Artist getArtistById(Long id) {
        return artistRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Artist not found with id: " + id));
    }

    @Override
    public Artist saveArtist(Artist artist) {
        return artistRepository.save(artist);
    }

    @Override
    public Artist updateArtist(Long id, Artist artistDetails) {
        Artist artist = getArtistById(id);
        artist.setName(artistDetails.getName());
        artist.setBiography(artistDetails.getBiography());
        if (artistDetails.getImagePath() != null && !artistDetails.getImagePath().isEmpty()) {
            artist.setImagePath(artistDetails.getImagePath());
        }
        return artistRepository.save(artist);
    }

    @Override
    public void deleteArtist(Long id) {
        Artist artist = getArtistById(id);
        artistRepository.delete(artist);
    }

    @Override
    public long getTotalArtistsCount() {
        return artistRepository.count();
    }
}
