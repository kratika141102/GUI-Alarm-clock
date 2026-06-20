from datetime import datetime
import time
import pygame


# User se alarm time lena
alarm_time = input("Enter alarm time (HH:MM:SS): ")
print("Alarm set for", alarm_time)

# Current time ko continuously check karna
while True:
    current_time = datetime.now().strftime("%H:%M:%S")
    print(current_time)

    if current_time == alarm_time:
        print("Wake up!")
        pygame.mixer.init()
        pygame.mixer.music.load("alarm.mp3")
        pygame.mixer.music.play()
        input("Press enter to stop the alarm...")
        pygame.mixer.music.stop()

        while pygame.mixer.music.get_busy():
            time.sleep(1)
        break
    time.sleep(1)