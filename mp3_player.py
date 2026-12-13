import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
import pygame

def play_music(song, folder):
    song_path = os.path.join(folder, song)

    if not os.path.isfile(song_path):
        print(f"The song '{song}' does not exist in the folder '{folder}'.")
        return

    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()
    print(f"Playing: {song}")
    print("commands: 'P' to pause, 'R' to resume, 'S' to stop, 'Q' to quit")

    while True:
        command = input("Enter command: ").upper()
        if command == 'P':
            pygame.mixer.music.pause()
            print("Music paused.")
        elif command == 'R':
            pygame.mixer.music.unpause()
            print("Music resumed.")
        elif command == 'S':
            pygame.mixer.music.stop()
            print("Music stopped.")
            break
        elif command == 'Q':
            pygame.mixer.music.stop()
            print("Exiting the MP3 player.")
            break
        else:
            print("Invalid command. Please enter 'P', 'R', 'S', or 'Q'.")

def main():
    # Initialize pygame mixer
    try: 
        pygame.mixer.init()
    except pygame.error as e:
        print(f"Failed to initialize the mixer: {e}")
        return
    folder = "music"  # Specify the folder containing MP3 files
    if not os.path.isdir(folder):
        print(f"The folder '{folder}' does not exist.")
        return

    mp3_files = [file for file in os.listdir(folder) if file.endswith('.mp3')]
    if not mp3_files:
        print(f"No MP3 files found in the folder '{folder}'.")
        return

    while True:
        print("\n********** MP3 Player ********")
        print("my songs list:")

        for index, songs in enumerate(mp3_files, start=1):
            print(f"{index}. {songs}")
        break

    choice =(input("Enter the number of the song you want to play (or 'Q' to quit): "))
    if choice.upper() == 'Q':
        print("Exiting the MP3 player.")
        return
    

    if not choice.isdigit() or int(choice) < 1 or int(choice) > len(mp3_files):
        print("Invalid choice. Please enter a valid song number.")
        return

    choice = int(choice) - 1

    if 0 <= choice < len(mp3_files):
        play_music(mp3_files[choice], folder)
    else:
        print("Invalid choice. Please enter a valid song number.")
        

if __name__ == "__main__":
    main()
