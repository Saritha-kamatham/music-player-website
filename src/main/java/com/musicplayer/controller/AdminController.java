package com.musicplayer.controller;

import com.musicplayer.entity.*;
import com.musicplayer.service.*;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@Controller
@RequestMapping("/admin")
public class AdminController {

    @Autowired
    private UserService userService;

    @Autowired
    private SongService songService;

    @Autowired
    private ArtistService artistService;

    @Autowired
    private AlbumService albumService;

    @Autowired
    private CategoryService categoryService;

    @Autowired
    private PlaylistService playlistService;

    @Autowired
    private FavoriteService favoriteService;

    @GetMapping
    public String showDashboard(HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        
        // Gather stats
        long totalUsers = userService.getTotalUsersCount();
        long totalSongs = songService.getTotalSongsCount();
        long totalArtists = artistService.getTotalArtistsCount();
        long totalAlbums = albumService.getTotalAlbumsCount();
        long totalPlaylists = playlistService.getTotalPlaylistsCount();
        long totalFavorites = favoriteService.getTotalFavoritesCount();

        model.addAttribute("totalUsers", totalUsers);
        model.addAttribute("totalSongs", totalSongs);
        model.addAttribute("totalArtists", totalArtists);
        model.addAttribute("totalAlbums", totalAlbums);
        model.addAttribute("totalPlaylists", totalPlaylists);
        model.addAttribute("totalFavorites", totalFavorites);

        // List registered users
        List<User> users = userService.getAllUsers();
        model.addAttribute("users", users);
        model.addAttribute("user", loggedInUser);

        return "admin/dashboard";
    }

    // --- SONGS CRUD ---
    @GetMapping("/songs")
    public String listSongs(HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        model.addAttribute("songs", songService.getAllSongs());
        model.addAttribute("artists", artistService.getAllArtists());
        model.addAttribute("albums", albumService.getAllAlbums());
        model.addAttribute("categories", categoryService.getAllCategories());
        model.addAttribute("user", loggedInUser);
        return "admin/songs";
    }

    @PostMapping("/songs/add")
    public String addSong(@RequestParam String title,
                          @RequestParam Long artistId,
                          @RequestParam(required = false) Long albumId,
                          @RequestParam(required = false) Long categoryId,
                          @RequestParam Integer duration,
                          @RequestParam String filePath,
                          @RequestParam(required = false) String imagePath,
                          @RequestParam(required = false) String lyrics) {
        Song song = new Song();
        song.setTitle(title);
        song.setArtist(artistService.getArtistById(artistId));
        if (albumId != null) song.setAlbum(albumService.getAlbumById(albumId));
        if (categoryId != null) song.setCategory(categoryService.getCategoryById(categoryId));
        song.setDuration(duration);
        song.setFilePath(filePath);
        song.setImagePath(imagePath != null && !imagePath.isEmpty() ? imagePath : "/images/default-cover.jpg");
        song.setLyrics(lyrics);
        songService.saveSong(song);
        return "redirect:/admin/songs?success=Song added successfully";
    }

    @PostMapping("/songs/update/{id}")
    public String updateSong(@PathVariable Long id,
                             @RequestParam String title,
                             @RequestParam Long artistId,
                             @RequestParam(required = false) Long albumId,
                             @RequestParam(required = false) Long categoryId,
                             @RequestParam Integer duration,
                             @RequestParam String filePath,
                             @RequestParam(required = false) String imagePath,
                             @RequestParam(required = false) String lyrics) {
        Song songDetails = new Song();
        songDetails.setTitle(title);
        songDetails.setArtist(artistService.getArtistById(artistId));
        if (albumId != null) songDetails.setAlbum(albumService.getAlbumById(albumId));
        if (categoryId != null) songDetails.setCategory(categoryService.getCategoryById(categoryId));
        songDetails.setDuration(duration);
        songDetails.setFilePath(filePath);
        songDetails.setImagePath(imagePath);
        songDetails.setLyrics(lyrics);
        songService.updateSong(id, songDetails);
        return "redirect:/admin/songs?success=Song updated successfully";
    }

    @PostMapping("/songs/delete/{id}")
    public String deleteSong(@PathVariable Long id) {
        songService.deleteSong(id);
        return "redirect:/admin/songs?success=Song deleted successfully";
    }

    // --- ALBUMS CRUD ---
    @GetMapping("/albums")
    public String listAlbums(HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        model.addAttribute("albums", albumService.getAllAlbums());
        model.addAttribute("artists", artistService.getAllArtists());
        model.addAttribute("user", loggedInUser);
        return "admin/albums";
    }

    @PostMapping("/albums/add")
    public String addAlbum(@RequestParam String name,
                           @RequestParam Long artistId,
                           @RequestParam Integer releaseYear,
                           @RequestParam(required = false) String coverPath) {
        Album album = new Album();
        album.setName(name);
        album.setArtist(artistService.getArtistById(artistId));
        album.setReleaseYear(releaseYear);
        album.setCoverPath(coverPath != null && !coverPath.isEmpty() ? coverPath : "/images/default-album.jpg");
        albumService.saveAlbum(album);
        return "redirect:/admin/albums?success=Album added successfully";
    }

    @PostMapping("/albums/update/{id}")
    public String updateAlbum(@PathVariable Long id,
                              @RequestParam String name,
                              @RequestParam Long artistId,
                              @RequestParam Integer releaseYear,
                              @RequestParam(required = false) String coverPath) {
        Album albumDetails = new Album();
        albumDetails.setName(name);
        albumDetails.setArtist(artistService.getArtistById(artistId));
        albumDetails.setReleaseYear(releaseYear);
        albumDetails.setCoverPath(coverPath);
        albumService.updateAlbum(id, albumDetails);
        return "redirect:/admin/albums?success=Album updated successfully";
    }

    @PostMapping("/albums/delete/{id}")
    public String deleteAlbum(@PathVariable Long id) {
        albumService.deleteAlbum(id);
        return "redirect:/admin/albums?success=Album deleted successfully";
    }

    // --- ARTISTS CRUD ---
    @GetMapping("/artists")
    public String listArtists(HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        model.addAttribute("artists", artistService.getAllArtists());
        model.addAttribute("user", loggedInUser);
        return "admin/artists";
    }

    @PostMapping("/artists/add")
    public String addArtist(@RequestParam String name,
                            @RequestParam(required = false) String biography,
                            @RequestParam(required = false) String imagePath) {
        Artist artist = new Artist();
        artist.setName(name);
        artist.setBiography(biography);
        artist.setImagePath(imagePath != null && !imagePath.isEmpty() ? imagePath : "/images/default-artist.jpg");
        artistService.saveArtist(artist);
        return "redirect:/admin/artists?success=Artist added successfully";
    }

    @PostMapping("/artists/update/{id}")
    public String updateArtist(@PathVariable Long id,
                               @RequestParam String name,
                               @RequestParam(required = false) String biography,
                               @RequestParam(required = false) String imagePath) {
        Artist artistDetails = new Artist();
        artistDetails.setName(name);
        artistDetails.setBiography(biography);
        artistDetails.setImagePath(imagePath);
        artistService.updateArtist(id, artistDetails);
        return "redirect:/admin/artists?success=Artist updated successfully";
    }

    @PostMapping("/artists/delete/{id}")
    public String deleteArtist(@PathVariable Long id) {
        artistService.deleteArtist(id);
        return "redirect:/admin/artists?success=Artist deleted successfully";
    }

    // --- CATEGORIES CRUD ---
    @GetMapping("/categories")
    public String listCategories(HttpSession session, Model model) {
        User loggedInUser = (User) session.getAttribute("loggedInUser");
        model.addAttribute("categories", categoryService.getAllCategories());
        model.addAttribute("user", loggedInUser);
        return "admin/categories";
    }

    @PostMapping("/categories/add")
    public String addCategory(@RequestParam String name,
                              @RequestParam(required = false) String description) {
        try {
            Category category = new Category();
            category.setName(name);
            category.setDescription(description);
            categoryService.saveCategory(category);
            return "redirect:/admin/categories?success=Category added successfully";
        } catch (IllegalArgumentException e) {
            return "redirect:/admin/categories?error=" + e.getMessage();
        }
    }

    @PostMapping("/categories/update/{id}")
    public String updateCategory(@PathVariable Long id,
                                 @RequestParam String name,
                                 @RequestParam(required = false) String description) {
        try {
            Category categoryDetails = new Category();
            categoryDetails.setName(name);
            categoryDetails.setDescription(description);
            categoryService.updateCategory(id, categoryDetails);
            return "redirect:/admin/categories?success=Category updated successfully";
        } catch (IllegalArgumentException e) {
            return "redirect:/admin/categories?error=" + e.getMessage();
        }
    }

    @PostMapping("/categories/delete/{id}")
    public String deleteCategory(@PathVariable Long id) {
        categoryService.deleteCategory(id);
        return "redirect:/admin/categories?success=Category deleted successfully";
    }
}
