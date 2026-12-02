# Third party modules
import subprocess, time

# Local modules
from const import FLOOD_INTERVAL, NORMAL_INTERVAL, WITTY_PI_LIB

def shutdown():
    #Calculate next wakeup time and convert to input sting
    shutdown_time = time.localtime(time.time() + 5)
    input_time = f"0{shutdown_time[2]} {shutdown_time[3]}:{shutdown_time[4]}:{shutdown_time[5]}"
            
    #Schedule the next wakeup at calculated time
    subprocess.run(
    ["sudo", "bash", "-c", WITTY_PI_LIB], 
     input="4\n"+input_time+"\n13\n", text=True, check=True)
    print(input_time)
