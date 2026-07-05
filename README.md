# Antigravity Music Player - Java Full-Stack Project

A modern, responsive, and fully functional Music Streaming web application built with **Spring Boot, Spring MVC, Spring Data JPA, Hibernate, Thymeleaf, Bootstrap 5, and MySQL**.

## Features

- **User Authentication**: Secure custom session management using Spring Boot Sessions. Registration, login, logout, and profile updates.
- **Unified Catalog**: Live browsing of Songs, Albums, Artists, and Category filters (Lo-Fi, Pop, EDM, Ambient, Rock, Hip-Hop, Classical, Jazz).
- **Professional Music Player**: Play, Pause, Stop, Previous, Next, Seekbar seeking/dragging, Volume slider with muting, Shuffle, and Repeat Mode Cycles.
- **Dynamic Timed Lyrics**: Decodes LRC lyrics, highlights the active lyric, and scrolls the active line smoothly to the center of the panel.
- **State Persistence**: Caches theme preferences, volume level, shuffle/repeat modes, and last played song in browser Local Storage.
- **Interactive Playlists & Favorites**: Create, rename, delete playlists; add or remove songs asynchronously via AJAX without interrupting playback.
- **Equalizer Animations**: CSS-driven equalizer bars that pulse when playing and freeze when paused.
- **Admin Dashboard**: Visual overview of platform statistics (registered users, songs, playlists, favorites, etc.) and full CRUD capabilities for Songs, Albums, Artists, and Categories.
- **Web Audio API Synth Fallback**: Automatically synthesizes musical note waveforms in real-time if local audio files fail to load.

---

## Prerequisites

1. **Java 21 JDK** or newer installed.
2. **Maven 3.8+** installed.
3. **MySQL Server** running.

---

## Getting Started

### Step 1: Initialize the MySQL Database
Log into your MySQL command line or client and create a new schema:
```sql
CREATE DATABASE musicplayer_db;
```

### Step 2: Configure Database Credentials
Open `src/main/resources/application.properties` and verify your database details:
```properties
spring.datasource.username=root
spring.datasource.password=your_password
```
*(By default, the project assumes username `root` with no password).*

### Step 3: Set Up Local Media Assets
The project utilizes the sample audio tracks from the previous frontend-only project. Run the setup script to copy the audio files and generate placeholder images:
```bash
python setup_assets.py
```

### Step 4: Compile and Run the App
Launch the application using Maven:
```bash
mvn spring-boot:run
```
The server will start on [http://localhost:8080](http://localhost:8080).

---

## Test Accounts

The application automatically seeds the database on startup with two test accounts:

1. **Regular User**:
   - Username: `user`
   - Password: `password`
2. **Administrator**:
   - Username: `admin`
   - Password: `admin`

---

## Folder Structure

```
MusicPlayer/
│
├── src/main/java/com/musicplayer/
│   ├── config/               # Auth Interceptor & Web Resource Configurations
│   ├── controller/           # Spring MVC Web & REST Controllers
│   ├── entity/               # JPA Domain Models (User, Song, Artist, Album, Category, Playlist, Favorite, RecentlyPlayed)
│   ├── exception/            # Global Exception Handling mapping
│   ├── repository/           # Spring Data JPA Repository interfaces
│   ├── service/              # Service interfaces
│   │   └── impl/             # Service implementation classes
│   ├── util/                 # Database seeding & password hashing utilities
│   └── MusicPlayerApplication.java
│
├── src/main/resources/
│   ├── static/               # Static assets
│   │   ├── css/              # Outfits, glassmorphism design tokens
│   │   ├── js/               # Audio play, seeking, synced lyrics, AJAX hearts
│   │   ├── images/           # Album cover images & avatars
│   │   └── music/            # Local MP3 files
│   ├── templates/            # Thymeleaf HTML Templates
│   │   ├── admin/            # CRUD management pages & dashboard
│   │   ├── fragments/        # Modular components (navbar, sidebar, player, footer)
│   │   ├── home.html         # Main workspace dashboard
│   │   ├── login.html        # Authentication sign-in
│   │   ├── register.html     # User registration
│   │   └── profile.html      # Profile customization & biography
│   └── application.properties # Spring Boot context settings
│
├── setup_assets.py           # Helper script to copy files & prepare folders
└── pom.xml                   # Maven dependencies config
```
