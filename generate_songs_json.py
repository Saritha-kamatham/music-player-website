import json
import random
import os

def generate_500_songs():
    # Popular Telugu song words to construct realistic titles
    prefixes = [
        "Chuttamalle", "Samajavaragamana", "Butta Bomma", "Ramuloo", "Srivalli", 
        "Kurchi", "Naatu", "Oo Antava", "Fear Song", "Inkem Inkem", "Adiga", "Nee Chuttu",
        "Aradhya", "Naa Roja", "Priya", "Manasa", "Neeli Neeli", "Undipora", "Vellipoke",
        "Ghal Ghal", "O Rendu", "Prema", "Hrudayama", "Ningilo", "Cheliya", "Nuvve",
        "Chinnadana", "Mellaga", "Gundelona", "Oorantha", "Kala", "Kanulu", "Snehithuda"
    ]
    
    suffixes = [
        "Mawa", "Ramulaa", "Kolla", "Nuvve", "Kaavaale", "Chuttu", "Nuvve", "Kushi",
        "Meghalu", "Valase", "Aagamu", "Aakasham", "Kadhala", "Vekuvala", "Pranam",
        "Thoti", "Manasa", "Kshanam", "Nesthama", "Preyasi", "Swayamvaram", "Swapnama"
    ]
    
    artists = [
        "Anirudh Ravichander", "Thaman S", "Sid Sriram", "Devi Sri Prasad", "Shilpa Rao",
        "Rahul Sipligunj", "Karthik", "Hari Charan", "Chinmayi Sripada", "Shreya Ghoshal",
        "Geetha Madhuri", "Mangli", "Anurag Kulkarni", "Armaan Malik", "Ramya Behara"
    ]
    
    albums = [
        "Devara", "Guntur Kaaram", "Ala Vaikunthapurramuloo", "Pushpa: The Rise", "Kushi",
        "Hi Nanna", "Sita Ramam", "Geetha Govindam", "Baby", "Animal Telugu", "Radhe Shyam",
        "Fidaa", "Sarkaru Vaari Paata", "RRR", "Liger"
    ]
    
    categories = ["Melody", "Mass Beat", "Folk", "Romantic", "Dance"]
    
    # 15 distinct timed lyric templates (transliterated Telugu)
    lyric_templates = [
        # Template 1
        "[00:00] (Music Intro)\n[00:04] Chuttamalle chuttu kolla\n[00:08] Chooru choopu cheri kolla\n[00:12] Gundello gille chinni premanala\n[00:16] Shilpa Rao melody flowing\n[00:20] Anirudh beats starting\n[00:24] Love runs in the sea breeze\n[00:28] (Outro - Flute Fade)",
        # Template 2
        "[00:00] (Heavy Brass Intro)\n[00:04] Allam kalla eduru niliste\n[00:08] Aayuvu aashiki mudupulu chelli\n[00:12] Ee kshanam nene devara\n[00:16] Fear Song rocking you\n[00:20] Red sea waiting for you\n[00:24] Devara rules the waves\n[00:28] (Outro - Heavy Bass Fade)",
        # Template 3
        "[00:00] (Guitar Intro)\n[00:04] Samajavaragamana\n[00:08] Ninu choosi aaga galana\n[00:12] Kanti thoti pilichina vekuva\n[00:16] Sid Sriram magic singing\n[00:20] Ala Vaikunthapurramuloo theme\n[00:24] Beautiful melody forever\n[00:28] (Outro - Guitar Fade)",
        # Template 4
        "[00:00] (Mass Folk Beat Intro)\n[00:04] Rajahmundry kurradu nenu\n[00:08] Kurchi madathapetti dhengamma\n[00:12] Mahesh Babu mass dance steps\n[00:16] Thaman mass beats kicking\n[00:20] Sahithi energy vocals rising\n[00:24] Dance floor shakes like crazy\n[00:28] (Outro - Beats Fade)",
        # Template 5
        "[00:00] (Sultry Bass Intro)\n[00:04] Oo antava mawa\n[00:08] Oo oo antava mawa\n[00:12] Magavaari buddhe vankara\n[00:16] Indravathi item beats pumping\n[00:20] Pushpa rules the box office\n[00:24] Oo antava mawa oo oo antava\n[00:28] (Outro - Bass Fade)",
        # Template 6
        "[00:00] (Soft Piano Intro)\n[00:04] Butta bomma butta bomma\n[00:08] Nanni subhanalla chesavu bomma\n[00:12] Malli malli choosina thaggeni bomma\n[00:16] Armaan Malik sweet vocals\n[00:20] Thaman soft beats dropping\n[00:24] Romantic vibes all around\n[00:28] (Outro - Piano Fade)",
        # Template 7
        "[00:00] (Mandolin Intro)\n[00:04] Srivalli choope bangaramaye\n[00:08] Srivalli nadakalaye sandhamaye\n[00:12] Sid Sriram hits the high notes\n[00:16] DSP dynamic composition\n[00:20] Feel the emotion in each word\n[00:24] Srivalli my sweet heart\n[00:28] (Outro - Mandolin Fade)",
        # Template 8
        "[00:00] (Violin Intro)\n[00:04] Inkem inkem inkem kaavaale\n[00:08] Chaale idi chaale kanti ki nidurika\n[00:12] Sid Sriram melody hit\n[00:16] Geetha Govindam love theme\n[00:20] Smooth beats running along\n[00:24] My heart is singing for you\n[00:28] (Outro - Violin Fade)",
        # Template 9
        "[00:00] (Violin Intro)\n[00:04] Nee chuttu chuttu thiriga\n[00:08] Nee chupulona padipoya\n[00:12] O Rendu Prema Meghalu telipoye\n[00:16] Love feels so magical tonight\n[00:20] Running after your shadow\n[00:24] Love is the ultimate song\n[00:28] (Outro - Beat Fade)",
        # Template 10
        "[00:00] (Flute Intro)\n[00:04] Naa Roja Nuvve na rosi nuvve\n[00:08] Naa dilse nuvve naa oopiri nuvve\n[00:12] Kushi album blockbuster track\n[00:16] Hesham Abdul Wahab music\n[00:20] Sid Sriram romantic track\n[00:24] My beautiful rose of love\n[00:28] (Outro - Flute Fade)"
    ]
    
    cover_images = [
        "/images/album_devara.jpg",
        "/images/album_guntur.jpg",
        "/images/album_avpl.jpg",
        "/images/album_pushpa.jpg"
    ]
    
    songs = []
    generated_titles = set()
    
    # Generate 500 unique songs
    count = 1
    while len(songs) < 500:
        pref = random.choice(prefixes)
        suff = random.choice(suffixes)
        
        # Combine parts for a realistic title
        title = f"{pref} {suff}"
        
        # Ensure title uniqueness
        if title in generated_titles:
            title = f"{title} (Version {random.randint(2, 5)})"
            
        generated_titles.add(title)
        
        artist = random.choice(artists)
        album = random.choice(albums)
        category = random.choice(categories)
        duration = random.randint(150, 240)
        
        # Map to available local physical mp3 files to ensure they ACTUALLY play audio
        # Cycle through song1.mp3, song2.mp3, song3.mp3, song4.mp3
        file_num = ((count - 1) % 4) + 1
        filePath = f"/music/song{file_num}.mp3"
        
        # Match cover image to cycle
        imagePath = cover_images[(count - 1) % len(cover_images)]
        
        # Choose a random lyrics template and dynamically insert the song title in the first line
        lyrics_base = random.choice(lyric_templates)
        lyrics = lyrics_base.replace("Chuttamalle", title).replace("devara", title.lower())
        
        songs.append({
            "id": count,
            "title": title,
            "artist": artist,
            "album": album,
            "category": category,
            "duration": duration,
            "filePath": filePath,
            "imagePath": imagePath,
            "lyrics": lyrics
        })
        count += 1
        
    # Write to target JSON file inside resources directory
    target_path = "src/main/resources/songs.json"
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    with open(target_path, "w", encoding="utf-8") as f:
        json.dump(songs, f, indent=4, ensure_ascii=False)
        
    print(f"Generated 500 Telugu mock songs inside {target_path} successfully!")

if __name__ == "__main__":
    generate_500_songs()
