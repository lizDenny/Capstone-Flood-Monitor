# -*- coding: utf-8 -*-
#Standard library
import sys, os, time
#Add source directory to sys.path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "/home/capstone-flood-monitor/external_lib"))

from DFRobot_RaspberryPi_A02YYUW import DFRobot_A02_Distance as Board
def poll_ultrasonic():
   board = Board()
   dis_min = 0
   dis_max = 7500
   board.set_dis_range(dis_min, dis_max)
   time.sleep(.2)
   board.getDistance()
   time.sleep(0.15)
   distance = board.getDistance()
   if board.last_operate_status == board.STA_OK:
        return distance
   return -1