import requests
import time
import pygame
import webbrowser

def check_website(url):
    try:
        response = requests.get(url)
        print(response.status_code)
        return response.status_code == 200
    except requests.ConnectionError:
        return False

def main():
    website_url = "http://tawjihi.jo/"
    # website_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    alarm_sound_path = "alarm12.mp3"  # Replace with the path to your alarm sound file


    pygame.init()
    pygame.mixer.init()
    alarm_sound = pygame.mixer.Sound(alarm_sound_path)


    while True:
        while not check_website(website_url):
            print("Website is not live. Checking again in 1 second.")
            time.sleep(1)

        print("Website is live!")
        alarm_sound.play()
        webbrowser.open(website_url)
        time.sleep(5)

if __name__ == "__main__":
    main()