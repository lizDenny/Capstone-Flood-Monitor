# Third party modules
import subprocess, time

# Local modules
from const import WITTY_PI_LIB

def shutdown():
    #Calculate next wakeup time and convert to input sting
    shutdown_time = time.localtime(time.time() + 5)
    input_time = f"{shutdown_time[2]:0>2} {shutdown_time[3]:0>2}:{shutdown_time[4]:0>2}:{shutdown_time[5]:0>2}"
            
    #Schedule the next wakeup at calculated time
    subprocess.run(
    ["sudo", "bash", "-c", WITTY_PI_LIB], 
     input="4\n"+input_time+"\n13\n", text=True, check=True)
    print(input_time)
