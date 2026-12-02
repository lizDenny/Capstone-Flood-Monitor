# Third party modules
import subprocess

# Local modules
from const import WITTY_LIB

def sync_rtc():
    #Sync time from rtc to the system
    subprocess.run(
    ["sudo", "bash", "-c",
     "source " + WITTY_LIB + "/utilities.sh && rtc_to_system"],
    check=True)
    
    #If connected to wifi, overwrites both the system and rtc time with the network time, otherwise does nothing
    subprocess.run(
    ["sudo", "bash", "-c",
     "source " + WITTY_LIB + "/wittyPi.sh && synchronize_with_network_time"],
    check=True)