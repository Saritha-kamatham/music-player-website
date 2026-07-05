package com.musicplayer.controller;

import com.musicplayer.entity.*;
import com.musicplayer.service.*;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;

@Controller
public class HomeController {

    @Autowired
    private SongService songService;

    @Autowired
    private CategoryService categoryService;

    @Autowired
    private ArtistService artistService;

    @Autowired
    private AlbumService albumService;

    @Autowired
    private PlaylistService playlistService;

    @Autowired
    private FavoriteService favoriteService;

    @Autowired
    private RecentlyPlayedService recentlyPlayedService;

    @Autowired
    private com.musicplayer.repository.RecentlyPlayedRepository recentlyPlayedRepository;

    @GetMapping({"/", "/home"})
    public String index(HttpSession session, Model model, @RequestParam(required = false) Long categoryId) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        
        List<Song> songs;
        if (categoryId != null) {
            songs = songService.getSongsByCategory(categoryId);
            model.addAttribute("activeCategoryId", categoryId);
        } else {
            songs = songService.getAllSongs();
            model.addAttribute("activeCategoryId", "All");
        }

        List<Category> categories = categoryService.getAllCategories();
        List<Artist> artists = artistService.getAllArtists();
        List<Album> albums = albumService.getAllAlbums();
        List<Playlist> playlists = playlistService.getPlaylistsByUser(loggedInUser.getId());
        List<Song> recentlyPlayed = recentlyPlayedService.getRecentlyPlayed(loggedInUser.getId());
        
        // Fetch top 5 dynamic trending songs based on play count history
        List<Song> trendingSongs = recentlyPlayedRepository.findTopTrendingSongs(org.springframework.data.domain.PageRequest.of(0, 5));
        if (trendingSongs.isEmpty()) {
            trendingSongs = songs.stream().limit(5).collect(Collectors.toList());
        }
        
        // Fetch favorited song IDs as a set for easy lookup in Thymeleaf template
        List<Song> favoriteSongs = favoriteService.getFavoritesByUser(loggedInUser.getId());
        Set<Long> favoriteSongIds = favoriteSongs.stream().map(Song::getId).collect(Collectors.toSet());

        model.addAttribute("songs", songs);
        model.addAttribute("categories", categories);
        model.addAttribute("artists", artists);
        model.addAttribute("albums", albums);
        model.addAttribute("playlists", playlists);
        model.addAttribute("recentlyPlayed", recentlyPlayed);
        model.addAttribute("trendingSongs", trendingSongs);
        model.addAttribute("favoriteSongIds", favoriteSongIds);
        model.addAttribute("user", loggedInUser);

        return "home";
    }
}
