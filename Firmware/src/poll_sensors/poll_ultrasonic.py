# -*- coding: utf-8 -*-
#Standard library
import sys, time

#Local modules
from const import ULTRASONIC_LIB

#Add source directory to sys.path
sys.path.insert(0, ULTRASONIC_LIB)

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
   return distance*0.001