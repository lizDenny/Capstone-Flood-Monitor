#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@File: testbench.py
@Brief: Alternate main script for testbench operation
@Copyright: 2026 MIT License
@Version: 1.0
"""

#Standard Library
from time import strftime
import subprocess

#Local Modules
#from sync_rtc import sync_rtc
from poll_sensors.poll_ultrasonic import poll_ultrasonic
from poll_sensors.estimate_depth import estimate_depth
from poll_sensors.poll_camera import poll_camera
from set_flags import set_flags
from archive_data import archive_data
from const import ARCHIVE_FILE
from cloud_sync import cloud_sync
#from negotiate_wakeup import negotiate_wakeup

#Sync system time
#sync_rtc()

#Collect the ultrasonic sensor data
ultrasonic = poll_ultrasonic()
print(ultrasonic)

#Evaluate estimated depth
depth, error = estimate_depth(0, ultrasonic)
print(depth+error)

#Save measurement timestamp (ex. 01/15/2027 at 06:30:04pm CST)
timestamp = strftime("%m/%d/%Y at %I:%M%p %Z")
print(timestamp)

#Take site photo
poll_camera(timestamp)

#Evaluate Flood flag
flood_flag = set_flags(depth)
print("flood flag: %d" %flood_flag)

#Append test to archive csv
archive_data(timestamp, depth, error, flood_flag)
subprocess.run(['cat', ARCHIVE_FILE])

#Upload Test
cloud_sync()

#Negotiate next wakeup with witty pi via "negotiate_wakeup.py"
#negotiate_wakeup(flood_flag)

#Shutdown the pi
subprocess.run(["sudo", "reboot", "now"])