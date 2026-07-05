package com.musicplayer.controller;

import com.musicplayer.entity.Album;
import com.musicplayer.entity.Playlist;
import com.musicplayer.entity.Song;
import com.musicplayer.entity.User;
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
@RequestMapping("/albums")
public class AlbumController {

    @Autowired
    private AlbumService albumService;

    @Autowired
    private SongService songService;

    @Autowired
    private PlaylistService playlistService;

    @Autowired
    private FavoriteService favoriteService;

    @GetMapping
    public String listAlbums(HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        List<Album> albums = albumService.getAllAlbums();
        model.addAttribute("albums", albums);
        model.addAttribute("user", loggedInUser);
        return "albums";
    }

    @GetMapping("/{id}")
    public String showAlbumDetail(@PathVariable Long id, HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        
        Album album = albumService.getAlbumById(id);
        List<Song> songs = songService.getSongsByAlbum(id);
        
        List<Playlist> playlists = playlistService.getPlaylistsByUser(loggedInUser.getId());
        List<Song> favoriteSongs = favoriteService.getFavoritesByUser(loggedInUser.getId());
        Set<Long> favoriteSongIds = favoriteSongs.stream().map(Song::getId).collect(Collectors.toSet());

        model.addAttribute("album", album);
        model.addAttribute("songs", songs);
        model.addAttribute("playlists", playlists);
        model.addAttribute("favoriteSongIds", favoriteSongIds);
        model.addAttribute("user", loggedInUser);
        
        return "albums"; // Reuse or render detail part of albums template
    }
}
