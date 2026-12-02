# Third party modules
import subprocess, time

# Local modules
from const import FLOOD_INTERVAL, NORMAL_INTERVAL, WITTY_LIB

def sync_rtc(flood_flag):
    #Calculate delay until next wakeup
    if flood_flag:
        delay = FLOOD_INTERVAL*60
    else:
        delay = NORMAL_INTERVAL*60
        
    #Calculate next wakeup time and convert to input sting
    next_wakeup = time.localtime(time.time() + delay)
    input_time = f"{next_wakeup[2]} {next_wakeup[3]}:{next_wakeup[4]}:{next_wakeup[5]}"
            
    #Schedule the next wakeup at calculated time
    subprocess.run(
    ["sudo", "bash", "-c", 
     "source " + WITTY_LIB + "/wittyPi.sh && schedule_startup"], 
     input=input_time, check=True)
