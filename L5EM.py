# -*- coding: utf-8 -*-
"""
Created on Fri Feb 13 11:56:44 2026

@author: emtak
"""
# ========================================
# Name: Emmanuel Mtakula
# Program: L5EM.py
#
# Purpose: To practice coding using while loops
# I pledge that academic integrity has been practiced during this lab.
# ========================================

interval = int(input("Please enter a number from 1-10: "))
while interval < 1 or interval > 10:
    interval = int(input("Number not in range, please enter a number from 1-10: "))
    
direction = input("\nPlease enter a trend direction. U is up, D is down: ").upper()
while direction != 'U' and direction != 'D':
    direction = input("Dierction must only be 'U or 'D': ").upper()
    
print('\nWhat is the missing reading?')

if direction == 'U':
    value = (interval * -5) + 1
    
    count = 0
    while count < 6:
        if value == 1:
            print("_",  end=' ')
        else:
            print(value,  end=' ')
        value = value + interval
        count = count + 1
else:
    value = (interval * 5) + 1
    
    count = 0
    while count < 11:
        if value == 1:
            print("_",  end=' ')
        else:
            print(value,  end=' ')
        
        value = value - interval
        count = count + 1
print()

missing_num = input("\nShow the missing number? (y/n): ").lower()
while missing_num != 'y' and missing_num != 'n':
    missing_num = input("Error, must choose 'y' or 'n' ").lower()
if missing_num == 'y':
    print("Missing number: 1")
        