# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 21:30:24 2026

@author: emtak
"""
# ========================================
# Name: Emmanuel Mtakula
# Program: L7EM.py
# Id: 3145163
# Purpose: This program practices the use of lists with a scoring program that adds bonus points
# I pledge that academic integrity has been practiced during this lab.
# ========================================

# Selects the tasks from the following choices and displays them
tasks = ['Line following', 'Object pickup', 'Ramp climbing']

# Shows the user tasks and allows them to select one
def view_task(tasks):
    for i in range (len(tasks)):
        print(i, tasks[i])
    task_choice = int(input("Enter a value (0 to " + str(len(tasks)-1) + "): "))
    while task_choice < 0 or task_choice >= len(tasks):
        print('Invalid Choice!')
        task_choice = int(input('Select Task: '))
    print("Selected task:", tasks[task_choice])
    
# Assigns the points earned based on a random number
def assign_points(tasks):
    import random
    max_score = 5 * len(tasks)
    
    points = []
    for i in range (len(tasks)):
        score = random.randint(5, max_score)
        points.append(score)
    
    print("Task Scores:")
    print(points)
    return(points)
   
# Determine if the results call for a bonus to be added
def update_bonus(tasks, points):
    max_score = 5 * len(tasks)
    score_limit = 0.8 * max_score
    bonus_total = 0
    status_list = []
    for i in range(len(points)):
        if points[i] >= score_limit:
            points[i] += 10
            bonus_total += 10
            status_list.append("bonus applied")
        elif points[i] < 10:
            points[i] += 5
            status_list.append("penalty applied")
        else:
            status_list.append("no change")

    return points, bonus_total, status_list
            
  
# Calculates the total with the bonus number of points added
def calc_bonus_total(points):
    total = 0
    for s in points:
       
        total += s
    print("You have earned", total, ' points in total.')
    return (total)
# The main function which calls for everything
def robot_competition(tasks):
    print("Original task list:")
    print(tasks)
    view_task(tasks)
    
    points = assign_points(tasks)
    pre_bonus = 0
    for s in points:
       
        pre_bonus += s
        
    # Final summary of points
    print("You have earned", pre_bonus, ' points before the bonus.')
    
    points, bonus_total, status_list = update_bonus(tasks, points)
    for i in range(len(tasks)):
        print(str(i) + ".", tasks[i], points[i], "points (" + status_list[i] + ")")
    print("Total bonus points awarded:", bonus_total)
    calc_bonus_total(points)
    
    return (pre_bonus)



# Runs the code
robot_competition(tasks)



