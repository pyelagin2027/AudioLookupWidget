import asyncio
from pathlib import Path
from shazamio import Shazam

async def rename_audio(folder_path: str):
    shazam = Shazam()
    folder = Path(folder_path)
    
    print(f"FOLDER: {folder}")

    for file_path in folder.glob("*.mp3"):
        print(f"Scanning: {file_path.name}...")
        result = await shazam.recognize(str(file_path))
        
        print(f"RESULT: {result}")

        track = result.get("track")
        
        print(f"TRACK: {track}")
        if track:
            artist = track.get("subtitle", "Unknown Artist")
            title = track.get("title", file_path.stem)
            
            print(f"ARTIST: {artist}")
            print(f"TITLE: {title}")

            # Clean invalid filename characters
            safe_name = f"{artist} - {title}.mp3".replace("/", "-")
            new_path = file_path.with_name(safe_name)

            file_path.rename(new_path)
            print(f"Renamed to: {safe_name}")
            
        else:
            print(f"Could not identify: {file_path.name}")

if __name__ == "__main__":
    print("RUNNING RENAME AUDIO SERVICE")
    
    # Set the folder path where the audio files are located and run the rename_audio function
    folder_path = "downloads"
    asyncio.run(rename_audio(folder_path))