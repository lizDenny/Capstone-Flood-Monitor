# Third party modules
import subprocess

# Local modules
from const import WITTY_PI_LIB

def sync_rtc():
    #Sync time from rtc to the system
    subprocess.run(
     ["sudo", "bash", WITTY_PI_LIB],
     input="2\n3\n13\n", text=True, check=True)
