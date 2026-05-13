import time
import datetime
import pygame
def set_alarm_func(alarm_time):
    print(f"Alarm set for:{alarm_time}")
    

    soundfile = "alarmsound.mp3"
    
    is_running = True

    while is_running:
        current_time =datetime.datetime.now().strftime("%H:%M:%S")
        print (current_time)
        time.sleep(1)
        
        if current_time == alarm_time:
            print('wake up!!!')

            pygame.mixer.init()
            pygame.mixer.music.load(soundfile)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                time.sleep(1)

              
            is_running= False
            break
            

        

if __name__ == "__main__":
   alarm_time = input("set alarm(HH:MM:SS): ")
   set_alarm_func(alarm_time)
 
