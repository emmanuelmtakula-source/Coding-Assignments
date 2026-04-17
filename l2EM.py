# -*- coding: utf-8 -*-
"""
Created on Fri Jan 23 11:21:22 2026

@author: emtak
"""
# ========================================
# Name: Emmanuel Mtakula
# Program: L2EM.py
#
# Purpose: To practice coding skills
# ========================================

# TASK 1
student_name = 'Emmanuel'
num_courses = 6
GPA = 3.77
student_name2 = 'EMMANUEL'
print( "My name is", student_name)
# <class, 'str'>
print( "I have", num_courses, "classes")
# <class, 'int'>
print("My GPA is", GPA)
# <class, 'float'>
print(student_name2)

# TASK 2
mass_kg = float(input("enter the mass in kg:"))
accel = float(input("enter the acceleration:"))
print(mass_kg)
print(accel)
F = (accel) * (mass_kg)
print("The force acting on the object is",F, "Newtons.")
print(type(F))

# TASK 3
X = float(input("Input a positive number:"))
import math
print(type(X))
from math import sin
LOG = (math.log(X))
SQRT = (math.sqrt(X))
SIN = sin(X* 3.14159265359/180)
print("the natural log of this number is", LOG)
print("The class type of this is", type(LOG))
print("the square root of this number is", SQRT)
print("The class type of this is",type(SQRT))
print("sine of this number is", SIN)
print("The class type of this is",type(SIN))

# TASK 4
distance_km = float(input("Enter the distance in kilometers:"))
days_num = int(input("Enter the number of commuting days per week:"))
fuel_eff = float(input("Enter the fuel efficiency of the automobile in terms of litres per 100 kilometers:"))
gas_price = float(input("Enter the price of gas in dollars:"))
Weekly_dis = distance_km * days_num * 2
net_fuel = (Weekly_dis * fuel_eff)/100
net_price = gas_price * net_fuel
print("The weekly distance is", Weekly_dis, "kms.")
print("The class type of this is", type(Weekly_dis))
print("The total amount of used fuel is", net_fuel, "litres.")
print("The class type of this is", type(net_fuel))
print("The total price for your gas is", net_price, "dollars.")
print("The class type of this is", type(net_price))

# TASK 5

ID_num = int(input("Enter your id number from 1 to 9:"))
engg_dev = str(input("Enter an engineering device:"))
city = str(input("Enter the city of the engineering device:"))
mat = str(input("Enter the material that will be used:"))
unit = str(input("Enter the units of measurement:"))


print("System Status Report for Unit", ID_num)
print("The engineering device",engg_dev, "located in",city, "has completed ")
print("its daily automated inspection cycle.")
print("During the scan, the sensor detected elevated readings in the")
print("primary",mat,"interface.")
print("Recommended action:")
print("- Verify calibration of Unit", ID_num)
print("- Record all measurements in", unit)
print("- Run diagnostic routine D-",ID_num)
print("")
print("")

print("End of report.")

# TASK 6
import random
nominal_strength_mpa = float(input("Enter the nominal tensile strength in MPa:"))
dev = random.randint(-8, 8)

actual = nominal_strength_mpa * (1+ (0.01 * dev))
print("The real strength of this rod is", actual, "MPa")
print("The class type of this is", type(actual))
