import os
import shutil

def setup():
    # Target directories
    static_music_dir = "src/main/resources/static/music"
    static_images_dir = "src/main/resources/static/images"
    
    os.makedirs(static_music_dir, exist_ok=True)
    os.makedirs(static_images_dir, exist_ok=True)
    
    # Source directories (from the frontend music-player project)
    src_music_dir = "../Music-Player/music"
    src_images_dir = "../Music-Player/images"
    
    print("Setting up static assets...")
    
    # Copy music files
    if os.path.exists(src_music_dir):
        for file in os.listdir(src_music_dir):
            if file.endswith(".mp3"):
                src_path = os.path.join(src_music_dir, file)
                dest_path = os.path.join(static_music_dir, file)
                shutil.copy2(src_path, dest_path)
                print(f"Copied audio: {file} -> {static_music_dir}")
    else:
        print("Warning: Source music directory not found. Please place song1.mp3, song2.mp3 etc. in src/main/resources/static/music/")
        
    # Copy cover images
    if os.path.exists(src_images_dir):
        for file in os.listdir(src_images_dir):
            if file.lower().endswith((".png", ".jpg", ".jpeg")):
                src_path = os.path.join(src_images_dir, file)
                dest_path = os.path.join(static_images_dir, file)
                shutil.copy2(src_path, dest_path)
                print(f"Copied image: {file} -> {static_images_dir}")
    
    # Generate default placeholder images if they don't exist
    placeholders = [
        "avatar-default.jpg", "avatar-admin.jpg", "default-playlist.jpg",
        "cover1.jpg", "cover2.jpg", "cover3.jpg", "cover4.jpg",
        "artist1.jpg", "artist2.jpg", "artist3.jpg", "artist4.jpg",
        "album_devara.jpg", "album_guntur.jpg", "album_avpl.jpg", "album_pushpa.jpg",
        "artist5.jpg", "artist6.jpg", "artist7.jpg"
    ]
    
    for filename in placeholders:
        file_path = os.path.join(static_images_dir, filename)
        if not os.path.exists(file_path):
            # Create a simple 1x1 pixel mock jpg to prevent 404s
            with open(file_path, "wb") as f:
                # 1x1 black pixel GIF container renamed to JPG works as a safe fallback
                f.write(b'GIF89a\x01\x00\x01\x00\x80\xff\x00\xff\xff\xff\x00\x00\x00!\xf9\x04\x01\x00\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;')
            print(f"Created placeholder: {filename}")
            
    print("Asset setup completed successfully!")

if __name__ == "__main__":
    setup()
