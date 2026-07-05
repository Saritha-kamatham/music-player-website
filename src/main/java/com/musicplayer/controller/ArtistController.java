package com.musicplayer.controller;

import com.musicplayer.entity.Artist;
import com.musicplayer.entity.Album;
import com.musicplayer.entity.Playlist;
import com.musicplayer.entity.Song;
import com.musicplayer.entity.User;
import com.musicplayer.service.ArtistService;
import com.musicplayer.service.AlbumService;
import com.musicplayer.service.SongService;
import com.musicplayer.service.PlaylistService;
import com.musicplayer.service.FavoriteService;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;

@Controller
@RequestMapping("/artists")
public class ArtistController {

    @Autowired
    private ArtistService artistService;

    @Autowired
    private AlbumService albumService;

    @Autowired
    private SongService songService;

    @Autowired
    private PlaylistService playlistService;

    @Autowired
    private FavoriteService favoriteService;

    @GetMapping
    public String listArtists(HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        List<Artist> artists = artistService.getAllArtists();
        model.addAttribute("artists", artists);
        model.addAttribute("user", loggedInUser);
        return "artists";
    }

    @GetMapping("/{id}")
    public String showArtistDetail(@PathVariable Long id, HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        
        Artist artist = artistService.getArtistById(id);
        List<Album> albums = albumService.getAlbumsByArtist(id);
        List<Song> songs = songService.getSongsByArtist(id);
        
        List<Playlist> playlists = playlistService.getPlaylistsByUser(loggedInUser.getId());
        List<Song> favoriteSongs = favoriteService.getFavoritesByUser(loggedInUser.getId());
        Set<Long> favoriteSongIds = favoriteSongs.stream().map(Song::getId).collect(Collectors.toSet());

        model.addAttribute("artist", artist);
        model.addAttribute("albums", albums);
        model.addAttribute("songs", songs);
        model.addAttribute("playlists", playlists);
        model.addAttribute("favoriteSongIds", favoriteSongIds);
        model.addAttribute("user", loggedInUser);
        
        return "artists"; // Reuse or render detail part of artists template
    }
}
