import time
from multiprocessing import Process
from playsound import playsound

CLEAR = "\033[2J"
CLEAR_AND_RETURN = "\033[H"


def play_sound():
    """Plays the alarm sound."""
    playsound("coldplay paradise slowed reverb lyrics.mp3")


def countdown(total_seconds):
    """Displays a countdown timer for the given number of seconds."""
    time_elapsed = 0
    print(CLEAR)
    while time_elapsed < total_seconds:
        try:
            time.sleep(1)
            time_elapsed += 1

            time_left = total_seconds - time_elapsed
            minutes_left = time_left // 60
            seconds_left = time_left % 60

            print(
                f"{CLEAR_AND_RETURN}Alarm will sound in: {minutes_left:02d}:{seconds_left:02d}",
                end="",
                flush=True,
            )
        except KeyboardInterrupt:
            print("\nCountdown cancelled.")
            return False  # Indicate that the countdown was cancelled
    print()  # For a new line after the countdown
    return True  # Indicate that the countdown completed


if __name__ == "__main__":
    sound_process = None
    try:
        minutes = int(input("How many minutes to wait: "))
        seconds = int(input("How many seconds to wait: "))
        total_seconds = minutes * 60 + seconds

        if countdown(total_seconds):
            print("Starting alarm...")
            sound_process = Process(target=play_sound)
            sound_process.start()
            print("Alarm is playing. Press Ctrl+C to stop.")
            sound_process.join()

    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
    finally:
        if sound_process and sound_process.is_alive():
            print("Stopping the alarm...")
            sound_process.terminate()
            sound_process.join()
            print("Alarm stopped.")
        print("Exiting.")