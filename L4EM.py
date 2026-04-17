# -*- coding: utf-8 -*-
"""
Created on Fri Feb  6 10:43:24 2026

@author: emtak
"""
# ========================================
# Name: Emmanuel Mtakula
# Program: L4EM.py
#
# Purpose: To [ractice and improve coding skills
# I pledge that no AI has been used in this assignment.
# ========================================

# PART A

# Input altitude
# Input speed
# Input battery
# Input mode

# If altitude is less than 0
   # Print error and stop program
# Else If speed is less than or equal to 0
   # Print error and stop program
# Else If battery is less than 0 or battery is greater than 100
   # Print error and stop program
# Else If mode is not 'survey' and mode is not 'emergency'
   # Print error and stop program
   
# Else
    # If mode is survey
    #   set range of altitude 20-120
    #   set max speed as 15
    #   set min battery as 30
    # Else
    #   set range of altitude 10-150
    #   set max speed as 25
    #   set min battery as 15
    # make error empty
    
    # if altitude not in range 
    #    add altitude error
    # if speed too high
    #     add speed error
    # if battery too low
    #    add battery error
    # if there are no errors:
    #    print the errors
    # Else
    #  Print payload denied and specify reasons
       
       # Finished

# PART B

altitude = float(input("enter the altitude in meters: "))
speed = float(input("enter the speed in meters per second: "))
battery = int(input("enter the battery level percentage: "))
mode = input("Is the mission mode a survey or emergency?: ").lower()


if altitude <= 0:
    print('Error: altitude must be greater than 0')
elif speed < 0:
    print('Error: speed must be greater or equal to 0')  
elif battery < 0 or battery > 100:
    print('Error: battery percentage must be within 0 to 100')
elif mode != 'survey' and mode != 'emergency':
    print('Error: mode must be survey or emergency')
    
    
else:
    
    
    
    if mode == 'survey' :
        min_alti = 20
        max_alti = 120
        max_speed = 15
        min_battery = 30
    else:
        min_alti = 10
        max_alti = 150
        max_speed = 25
        min_battery = 15
        
    error = ''
        
        
        
    if altitude < min_alti or altitude > max_alti:
        error += 'Altitude out of range. '
       
        
    if speed > max_speed:
        error += "Speed is too fast. "
        
    if battery < min_battery:
        error += "Battery level is too low. "
        
        
    if error == '':
        print('Payload release approved.')
    else:
        print('Payload release denied:', error)
      
        
# PART C

#  Alt   Speed   Battery   Mode    Result
    # 10    10      56       survey    Error: Altitude out of range
    # 45    18      56       survey    Error: Speed too fast 
    # 67    10      89       survey    Payload release approved
    # 45    18      10       emergency Error: Battery too low 
    # 140   40      78       emergency Error: Speed too fast
    # 45    18      70       emergency Payload release approved
        
       
    
        