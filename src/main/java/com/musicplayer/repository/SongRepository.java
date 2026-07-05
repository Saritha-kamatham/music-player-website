package com.musicplayer.repository;

import com.musicplayer.entity.Song;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import java.util.List;

@Repository
public interface SongRepository extends JpaRepository<Song, Long> {
    
    List<Song> findByCategoryId(Long categoryId);
    
    List<Song> findByArtistId(Long artistId);
    
    List<Song> findByAlbumId(Long albumId);

    @Query("SELECT s FROM Song s JOIN FETCH s.artist LEFT JOIN FETCH s.album LEFT JOIN FETCH s.category")
    List<Song> findAllWithRelations();

    @Query("SELECT s FROM Song s WHERE " +
           "LOWER(s.title) LIKE LOWER(CONCAT('%', :query, '%')) OR " +
           "LOWER(s.artist.name) LIKE LOWER(CONCAT('%', :query, '%')) OR " +
           "LOWER(s.album.name) LIKE LOWER(CONCAT('%', :query, '%')) OR " +
           "LOWER(s.category.name) LIKE LOWER(CONCAT('%', :query, '%'))")
    List<Song> searchSongs(@Param("query") String query);
}
