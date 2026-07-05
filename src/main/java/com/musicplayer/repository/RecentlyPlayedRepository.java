package com.musicplayer.repository;

import com.musicplayer.entity.RecentlyPlayed;
import com.musicplayer.entity.Song;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.stereotype.Repository;
import java.util.List;
import java.util.Optional;

@Repository
public interface RecentlyPlayedRepository extends JpaRepository<RecentlyPlayed, Long> {
    List<RecentlyPlayed> findTop10ByUserIdOrderByPlayedAtDesc(Long userId);
    Optional<RecentlyPlayed> findFirstByUserIdOrderByPlayedAtDesc(Long userId);
    Optional<RecentlyPlayed> findByUserIdAndSongId(Long userId, Long songId);

    @Query("SELECT rp.song FROM RecentlyPlayed rp GROUP BY rp.song ORDER BY COUNT(rp) DESC, rp.song.id DESC")
    List<Song> findTopTrendingSongs(Pageable pageable);
}
