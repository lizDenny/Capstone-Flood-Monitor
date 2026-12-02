# Third party modules
import subprocess, time

# Local modules
from const import FLOOD_INTERVAL, NORMAL_INTERVAL, WITTY_PI_LIB

def negotiate_wakeup(flood_flag):
    #Calculate delay until next wakeup
    if flood_flag:
        delay = FLOOD_INTERVAL*60
    else:
        delay = NORMAL_INTERVAL*60
        
    #Calculate next wakeup time and convert to input sting
    next_wakeup = time.localtime(time.time() + delay)
    input_time = f"{next_wakeup[2]:0>2} {next_wakeup[3]:0>2}:{next_wakeup[4]:0>2}:{next_wakeup[5]:0>2}"
            
    #Schedule the next wakeup at calculated time
    subprocess.run(
    ["sudo", "bash", "-c", WITTY_PI_LIB], 
     input="5\n"+input_time+"\n13\n", text=True, check=True)
