# -*- coding: utf-8 -*-
"""
Created on Fri Mar  6 11:42:13 2026

@author: emtak
"""
# ========================================
# Name: Emmanuel Mtakula
# Program: L5EM.py
# Id: 3145163
# Purpose: This program models the water flow in a tank during a 60 minute time interval.
# I pledge that academic integrity has been practiced during this lab.
# ========================================

# Displays the title of the simulation
def tank_header():
    print('=== Water Tank Control Simulation ===')
# Determines the waters outflow based on the time
def get_outflow(minute):
    
        if minute <= 14:
            outflow = 80
        if 15 <= minute <= 29:
            outflow = 150
        if 30 <= minute <= 44:
            outflow = 230
        if 45 <= minute <= 59:
            outflow = 100
        return outflow

# Updates whether the pump is on or off depending on the volume, or whether it should be the same
def update_pump_status (volume, pump):
  
        if volume < 1500:
            pump = 'on'
        elif volume > 4200:
            pump = 'off'
        return pump

# Assigns a water inflow rate dependent on whether the pump is on or off
def get_inflow(pump):
  
       if pump == 'on':
           inflow = 200
       if pump == 'off':
           inflow = 0
       return inflow

# Determines the new volume of the tank every minute based on the current volume, inflow, and outflow
def update_volume (volume, outflow, inflow):
    new_vol = volume + inflow - outflow
    
    if new_vol < 0:
        new_vol = 0
    if new_vol > 5000:
        new_vol = 5000
    
    return (new_vol)
    
# A main function to call all other functions
def main ():
    
# Assigning inital values to some parameters
    volume = 3200
    pump = 'off'
    min_vol = volume
    max_vol = volume
    pump_time = 0
    pump_on = 0
    pump_off = 0
    tank_header()
    
# A for loop that loops every minute until it reaches 60
    for minute in range (60):
        outflow = get_outflow(minute)
        
        old_pump = pump
        
        
        pump = update_pump_status (volume, pump)
        
        # Counts how many times the pump was turned on and off
        if old_pump == 'off' and pump == 'on':
            pump_on += 1
        if old_pump == 'on' and pump == 'off':
            pump_off += 1
        
        inflow = get_inflow(pump)
        
        volume = update_volume (volume, outflow, inflow)
        
     
        
        # Computes the maximum volume
        if volume > max_vol:
            max_vol = volume
        # Computes the minimum volume
        if volume < min_vol:
            min_vol = volume
        # Counts how many minutes the pump was on for
        if pump == 'on':
           pump_time += 1
    
    # Displays the final summary
    print('----- Simulation Summary -----')
    print('Final tank volume: =', volume, 'L')
        
    print('Minimum volume reached:', min_vol, 'L')
    print('Maximum volume reached:', max_vol, 'L')
    print("\nPump ON for:", pump_time, 'minutes')
    print('Pump switched ON:', pump_on, 'time(s)')
    print('Pump switched OFF:', pump_off, 'time(s)')
    
        
        
   
    
    
#     Calls the main function and excecutes the program
main()