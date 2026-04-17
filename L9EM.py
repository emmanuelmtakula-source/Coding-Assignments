# -*- coding: utf-8 -*-
"""
Created on Thu Apr  2 20:13:58 2026

@author: emtak
"""

# ========================================
# Name: Emmanuel Mtakula
# Program: L9EM.py
# Id: 3145163
# Purpose: This program practices the use of arrays to simplify math and the plotting of velocity, distance, and acceleration graphs.
# I pledge that academic integrity has been practiced during this lab.
# ========================================

# Original lists
time = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
velocity = [0, 2, 4, 7, 11, 16, 22, 29, 37, 46, 56]
# importing numpy
import numpy as np

# Numpy turns these lists into arrays
t_array = np.array(time)
v_array = np.array(velocity)
# Arrays are shown here
print('time (s):', t_array)
print('velocity (m/s):',v_array)

# Computes the maximum velocity in the array
print('Max velocity:', np.max(v_array), 'm/s')

# Computes the minimum velocity in the array
print('Min velocity:', np.min(v_array), 'm/s')

# Computes the average velocity in the array
print('Avg velocity:', np.mean(v_array),'m/s')

# Computes the change in velocity in 1 second increments for the whole array
print('Change in velocity every second:')
for i in range (len(v_array) - 1):
    delta_v = (v_array[i + 1] - v_array[i])
    print (delta_v, 'm/s')
 # Computes the average acceleration   
avg_acc = np.diff(v_array)/np.diff(t_array)
print('Avg Acceleration:', np.mean(avg_acc), 'm/s^2')

# Importing matplotlib so we can plot graphs
import matplotlib.pyplot as plt


# Plotting the velocity graph with respect to time
plt.plot(t_array, v_array, marker = 'o')

# Labels and grid
plt.title("Velocity vs Time Graph")
plt.xlabel("Time (s)")
plt.ylabel("Velocity (m/s)")
plt.grid(color='gray', linestyle='-', linewidth=0.5)

# Plotting the graph
plt.show()

# Finding the acceleration and time midpoint array to plot the acceleration graph with respect to time
acceleration = np.diff(v_array) / np.diff(t_array)
t_mid = (t_array[:-1] + t_array[1:]) / 2

# Plotting the acceleration graph with respect to time
plt.plot(t_mid, acceleration, marker = 'o')
# Labels and grid
plt.title("Acceleration vs Time Graph")
plt.xlabel("Time (s)")
plt.ylabel("Acceleration (m/s^2)")
plt.grid(color='gray', linestyle='-', linewidth=0.5)

plt.show()

# Finding the distance array to plot the distance graph with respect to time, distance starts at 0
distance = [0]

for i in range(len(v_array) - 1):
    # Change in time
    dt = t_array[i + 1] - t_array[i]
    # Distance travelled during that change
    dx = v_array[i] * dt  
    # Added to total distance
    distance.append(distance[-1] + dx)


# Plotting the distance graph with respect to time
plt.plot(t_array, distance, marker='o')
# Labels and grid
plt.title("Distance vs Time Graph")
plt.xlabel("Time (s)")
plt.ylabel("Distance (m)")
plt.grid(color='gray', linestyle='-', linewidth=0.5)

plt.show()