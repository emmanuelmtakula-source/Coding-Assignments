# -*- coding: utf-8 -*-
"""
Created on Thu Apr  2 19:21:21 2026

@author: emtak
"""
# ========================================
# Name: Emmanuel Mtakula
# Program: L8EM.py
# Id: 3145163
# Purpose: This program practices the use of dictionaries made to display the marks of students.
# I pledge that academic integrity has been practiced during this lab.
# ========================================
students = {'Billy' : 78, 'Robert' : 95, 'David' : 63}


# Shows the original dictionary
print('Original Dictionary:')
print(students)

# Shows a specific students mark
print('\nRoberts Mark:')
print(students['Robert'])

# Adds another student and their mark
students['Carl'] = 45
print('\nAfter Adding Carl:')
print(students)

# Updates someones mark
print('\nAfter Updating Davids Mark:')
students['David'] = 86

print(students)

# Removes a student drom the dictionary
students.pop('Billy')
print('\nAfter Removing Billy:')
print(students)

# Shows the final mark for all remaining students
print('\nStudents Marks:')
for name, mark in students.items():
    print(name, ':', mark )