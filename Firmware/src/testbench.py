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

#Local Modules
from poll_sensors.poll_ultrasonic import poll_ultrasonic
from poll_sensors.estimate_depth import estimate_depth
from poll_sensors.poll_camera import poll_camera
from set_flags import set_flags
from archive_data import archive_data

ultrasonic = poll_ultrasonic()
print(ultrasonic)

depth, error = estimate_depth(0, ultrasonic)
print(depth+error)

poll_camera("test")

flood_flag, wakeup_interval = set_flags(depth)
print("flood flag: %d" %flood_flag)

#Save measurement timestamp (ex. 01/15/2027 at 06:30:04pm CST)
timestamp = strftime("%m/%d/%Y at %I:%M%p %Z")