#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@File: testbench.py
@Brief: Alternate main script for testbench operation
@Copyright: 2026 MIT License
@Version: 1.0
"""

#Local Modules
from poll_sensors.poll_ultrasonic import poll_ultrasonic
from poll_sensors.poll_camera import poll_camera

ultrasonic = poll_ultrasonic()
print(ultrasonic)
poll_camera("test")