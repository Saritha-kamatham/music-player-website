package com.musicplayer.util;

import com.musicplayer.entity.*;
import com.musicplayer.repository.*;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.List;

@Component
public class DatabaseSeeder implements CommandLineRunner {

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private CategoryRepository categoryRepository;

    @Autowired
    private ArtistRepository artistRepository;

    @Autowired
    private AlbumRepository albumRepository;

    @Autowired
    private SongRepository songRepository;

    @Override
    public void run(String... args) throws Exception {
        // Trigger a clean catalog re-seed if we detect seeded albums are duplicated
        // or if artist image paths are still using the old static local placeholder
        boolean cleanSeedNeeded = false;
        if (albumRepository.count() > 0) {
            long uniqueNamesCount = albumRepository.findAll().stream().map(Album::getName).distinct().count();
            if (uniqueNamesCount < albumRepository.count()) {
                cleanSeedNeeded = true;
            }
        }
        if (!cleanSeedNeeded && artistRepository.count() > 0) {
            boolean hasOldAvatars = artistRepository.findAll().stream()
                    .anyMatch(a -> a.getImagePath() == null || a.getImagePath().contains("avatar-default") || a.getImagePath().contains("artist1.jpg"));
            if (hasOldAvatars) {
                cleanSeedNeeded = true;
            }
        }

        // Clean user table if they are using simple breached passwords like 'admin' or 'password'
        boolean insecureUsersDetected = false;
        if (userRepository.count() > 0) {
            java.util.Optional<User> uOpt = userRepository.findByUsername("user");
            if (uOpt.isPresent() && uOpt.get().getPassword().equals(hashPassword("password"))) {
                insecureUsersDetected = true;
            }
        }

        if (insecureUsersDetected) {
            System.out.println("Insecure/breached default passwords detected! Resetting user credentials...");
            userRepository.deleteAll();
        }

        if (cleanSeedNeeded) {
            System.out.println("Duplicate albums or stub avatars detected! Cleaning database tables for fresh catalog seed...");
            songRepository.deleteAll();
            albumRepository.deleteAll();
            artistRepository.deleteAll();
            categoryRepository.deleteAll();
        }

        // 1. Seed Users if not present
        if (userRepository.count() == 0) {
            seedUsers();
        }

        // 2. Seed Catalog from CSV if not present
        if (songRepository.count() == 0) {
            seedCatalogFromCsv();
        }
    }

    private void seedUsers() {
        User admin = new User();
        admin.setUsername("admin");
        admin.setPassword(hashPassword("SaregamaAdmin@2026"));
        admin.setEmail("admin@musicplayer.com");
        admin.setFullName("System Administrator");
        admin.setRole("ADMIN");
        admin.setBio("System Administrator for Saregama Music");
        admin.setAvatar("/images/avatar-admin.jpg");
        userRepository.save(admin);

        User user = new User();
        user.setUsername("user");
        user.setPassword(hashPassword("SaregamaUser@2026"));
        user.setEmail("user@musicplayer.com");
        user.setFullName("John Doe");
        user.setRole("USER");
        user.setBio("Music lover, vinyl collector, and playlist curator.");
        user.setAvatar("/images/avatar-default.jpg");
        userRepository.save(user);
    }

    private void seedCatalogFromCsv() {
        try {
            InputStream is = getClass().getResourceAsStream("/songs.csv");
            if (is == null) {
                System.out.println("Warning: /songs.csv not found in classpath. Seeding skipped.");
                return;
            }
            BufferedReader reader = new BufferedReader(new InputStreamReader(is, StandardCharsets.UTF_8));
            String line;
            int count = 1;
            String[] categories = {"Melody", "Mass Beat", "Folk", "Romantic", "Dance"};

            while ((line = reader.readLine()) != null) {
                if (line.trim().isEmpty() || line.startsWith("id,title,")) {
                    continue;
                }

                // Split CSV safely (accounting for potential double-quoted comma values like URLs)
                String[] parts = line.split(",(?=([^\"]*\"[^\"]*\")*[^\"]*$)");
                if (parts.length < 8) {
                    continue;
                }

                String songId = parts[0].replace("\"", "").trim();
                String title = parts[1].replace("\"", "").trim();
                String albumName = parts[2].replace("\"", "").trim();
                String yearStr = parts[3].replace("\"", "").trim();
                String imagePath = parts[4].replace("\"", "").trim();
                String artistName = parts[5].replace("\"", "").trim();
                String url = parts[6].replace("\"", "").trim();
                String durationStr = parts[7].replace("\"", "").trim();

                int duration = 180;
                try {
                    duration = Integer.parseInt(durationStr);
                } catch (NumberFormatException e) {
                    // fallback
                }

                // Determine Category
                String titleLower = title.toLowerCase();
                String categoryName = "Melody";
                if (titleLower.contains("mass") || titleLower.contains("jalsa") || titleLower.contains("kurchi") || 
                    titleLower.contains("tillu") || titleLower.contains("beat") || titleLower.contains("dj")) {
                    categoryName = "Mass Beat";
                } else if (titleLower.contains("theme") || titleLower.contains("anthem") || titleLower.contains("trance")) {
                    categoryName = "Folk";
                } else if (titleLower.contains("prema") || titleLower.contains("chiru") || titleLower.contains("andam") || 
                           titleLower.contains("sita") || titleLower.contains("love") || titleLower.contains("priya") || 
                           titleLower.contains("neeli") || titleLower.contains("roja") || titleLower.contains("manas")) {
                    categoryName = "Romantic";
                } else {
                    categoryName = categories[count % categories.length];
                }

                // Use the actual JioSaavn webpage URL as the filePath
                String filePath = url;

                // Generate matching timed Telugu lyrics for the player screen
                StringBuilder lyricsBuilder = new StringBuilder();
                lyricsBuilder.append("[00:00] (Intro - ").append(title).append(")\n");
                lyricsBuilder.append("[00:04] Album: ").append(albumName).append(" (").append(yearStr).append(")\n");
                lyricsBuilder.append("[00:08] Artist: ").append(artistName).append("\n");

                if (categoryName.equals("Melody")) {
                    lyricsBuilder.append("[00:12] Ee andhamaina telugu melody ni aashwadhinchandi...\n");
                    lyricsBuilder.append("[00:16] ").append(title).append(" humming sweetly in the breeze...\n");
                    lyricsBuilder.append("[00:20] Naa gundello neeve cheliya premana...\n");
                } else if (categoryName.equals("Mass Beat")) {
                    lyricsBuilder.append("[00:12] Energy level rising, get ready to dance...\n");
                    lyricsBuilder.append("[00:16] ").append(title).append(" mass beats pumping high...\n");
                    lyricsBuilder.append("[00:20] Commercial mass overload on floor...\n");
                } else if (categoryName.equals("Romantic")) {
                    lyricsBuilder.append("[00:12] Fall in love with this beautiful melody...\n");
                    lyricsBuilder.append("[00:16] ").append(title).append(" touching deep into the soul...\n");
                    lyricsBuilder.append("[00:20] True romance lives forever in these lines...\n");
                } else {
                    lyricsBuilder.append("[00:12] Feel the rhythm of ").append(title).append("...\n");
                    lyricsBuilder.append("[00:16] Telugu music vibes spreading all around...\n");
                    lyricsBuilder.append("[00:20] Play it loud and enjoy the music...\n");
                }

                lyricsBuilder.append("[00:24] Playing the hit song: ").append(title).append("\n");
                lyricsBuilder.append("[00:28] (Outro - ").append(title).append(" Fade Out)");

                // Save Category
                final String finalCatName = categoryName;
                Category category = categoryRepository.findByNameIgnoreCase(categoryName)
                        .orElseGet(() -> {
                            Category newCat = new Category();
                            newCat.setName(finalCatName);
                            newCat.setDescription("Best of " + finalCatName + " music.");
                            return categoryRepository.save(newCat);
                        });

                // Save Artist
                final String finalArtistName = artistName;
                Artist artist = artistRepository.findByNameContainingIgnoreCase(artistName).stream().findFirst()
                        .orElseGet(() -> {
                            Artist newArtist = new Artist();
                            newArtist.setName(finalArtistName);
                            newArtist.setBiography(finalArtistName + " is an acclaimed music artist with popular Telugu tracks.");
                            newArtist.setImagePath(getArtistImage(finalArtistName));
                            return artistRepository.save(newArtist);
                        });

                // Save Album
                final String finalAlbumName = albumName;
                final String finalImagePath = imagePath;
                Album album = albumRepository.findByNameContainingIgnoreCase(finalAlbumName).stream()
                        .filter(a -> a.getName().equalsIgnoreCase(finalAlbumName))
                        .findFirst()
                        .orElseGet(() -> {
                            Album newAlbum = new Album();
                            newAlbum.setName(finalAlbumName);
                            newAlbum.setArtist(artist);
                            try {
                                newAlbum.setReleaseYear(Integer.parseInt(yearStr));
                            } catch (Exception e) {
                                newAlbum.setReleaseYear(2024);
                            }
                            newAlbum.setCoverPath(finalImagePath);
                            return albumRepository.save(newAlbum);
                        });

                // Save Song
                Song song = new Song();
                song.setTitle(title);
                song.setArtist(artist);
                song.setAlbum(album);
                song.setCategory(category);
                song.setDuration(duration);
                song.setFilePath(filePath);
                song.setImagePath(imagePath);
                song.setLyrics(lyricsBuilder.toString());
                songRepository.save(song);

                count++;
            }
            System.out.println("Successfully seeded " + (count - 1) + " Telugu songs from CSV!");
        } catch (Exception e) {
            throw new RuntimeException("Failed to seed catalog from CSV", e);
        }
    }

    private String hashPassword(String password) {
        try {
            MessageDigest digest = MessageDigest.getInstance("SHA-256");
            byte[] hash = digest.digest(password.getBytes(StandardCharsets.UTF_8));
            StringBuilder hexString = new StringBuilder();
            for (byte b : hash) {
                String hex = Integer.toHexString(0xff & b);
                if (hex.length() == 1) hexString.append('0');
                hexString.append(hex);
            }
            return hexString.toString();
        } catch (NoSuchAlgorithmException e) {
            throw new RuntimeException("Error hashing password", e);
        }
    }

    private String getArtistImage(String name) {
        String cleanName = name.toLowerCase().trim();
        if (cleanName.contains("arijit")) {
            return "https://c.saavncdn.com/artists/Arijit_Singh_002_20230327170438_500x500.jpg";
        } else if (cleanName.contains("sid sriram")) {
            return "https://c.saavncdn.com/artists/Sid_Sriram_004_20230327171444_500x500.jpg";
        } else if (cleanName.contains("anirudh")) {
            return "https://c.saavncdn.com/artists/Anirudh_Ravichander_004_20230327170857_500x500.jpg";
        } else if (cleanName.contains("ram miriyala")) {
            return "https://c.saavncdn.com/artists/Ram_Miriyala_002_20230403134811_500x500.jpg";
        } else if (cleanName.contains("anurag kulkarni")) {
            return "https://c.saavncdn.com/artists/Anurag_Kulkarni_001_20230426170603_500x500.jpg";
        } else if (cleanName.contains("devi sri prasad") || cleanName.contains("dsp")) {
            return "https://c.saavncdn.com/artists/Devi_Sri_Prasad_002_20230403140810_500x500.jpg";
        } else if (cleanName.contains("thaman")) {
            return "https://c.saavncdn.com/artists/Thaman_S_002_20230403140722_500x500.jpg";
        } else if (cleanName.contains("santhosh narayanan")) {
            return "https://c.saavncdn.com/artists/Santhosh_Narayanan_001_20230403143716_500x500.jpg";
        } else if (cleanName.contains("armaan malik")) {
            return "https://c.saavncdn.com/artists/Armaan_Malik_002_20230327170923_500x500.jpg";
        } else if (cleanName.contains("karthik")) {
            return "https://c.saavncdn.com/artists/Karthik_003_20230403140801_500x500.jpg";
        } else if (cleanName.contains("shweta mohan")) {
            return "https://c.saavncdn.com/artists/Shweta_Mohan_002_20230403143702_500x500.jpg";
        } else if (cleanName.contains("mangli")) {
            return "https://c.saavncdn.com/artists/Mangli_001_20230526131448_500x500.jpg";
        } else if (cleanName.contains("spb") || cleanName.contains("balasubrahmanyam")) {
            return "https://c.saavncdn.com/artists/S_P_Balasubrahmanyam_002_20230403140742_500x500.jpg";
        } else if (cleanName.contains("chandra") || cleanName.contains("sreerama")) {
            return "https://c.saavncdn.com/artists/Sreerama_Chandra_001_20230427142416_500x500.jpg";
        } else if (cleanName.contains("haricharan")) {
            return "https://c.saavncdn.com/artists/Haricharan_002_20230403143734_500x500.jpg";
        } else if (cleanName.contains("shreya ghoshal")) {
            return "https://c.saavncdn.com/artists/Shreya_Ghoshal_003_20230327170451_500x500.jpg";
        } else if (cleanName.contains("geetha madhuri")) {
            return "https://c.saavncdn.com/artists/Geetha_Madhuri_002_20230403140925_500x500.jpg";
        } else if (cleanName.contains("sunitha")) {
            return "https://c.saavncdn.com/artists/Sunitha_001_20230403140939_500x500.jpg";
        }
        
        try {
            return "https://ui-avatars.com/api/?name=" + java.net.URLEncoder.encode(name, "UTF-8") + "&size=300&background=8a2be2&color=fff&bold=true";
        } catch (Exception e) {
            return "https://ui-avatars.com/api/?name=" + name.substring(0, 1) + "&size=300&background=8a2be2&color=fff&bold=true";
        }
    }
}
