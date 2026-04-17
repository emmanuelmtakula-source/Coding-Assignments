# -*- coding: utf-8 -*-
"""
Created on Fri Jan 30 11:18:07 2026

@author: emtak
"""

print("Structural Load Path Classification System.")
print("\nDoes this component have a:")

count = 0
bottom = input(str("A) bottom load-bearing surface (y/n)? "))
top = input(str("B) top load-bearing surface (y/n)? "))
left = input(str("C) left load-bearing surface (y/n)? "))
if left == "y" :
   right = input(str("and a right load-bearing surface (y/n)? "))
front_back = input(str("D) front and back load-bearing surfaces (y/n)? "))





if bottom == "y" :
    count += 1
    surface = "B"
elif bottom == "n" :
    surface = " "
if top == "y" :
    count += 1
    surface = surface + " T"
elif top == "n" :
     surface = surface + " "   
if left == "y" :
    count += 1
    surface = surface + "L"
    if right == "y" :
        count += 1
        surface = surface +  " R"
    elif right == "n" :
         surface = surface + " "
elif left == "n" :
     surface = surface + " "
    
if front_back == "y" :
    count += 2
    surface = surface + " F&B"
elif front_back == "n" :
    surface = surface + " "


    


if bottom == "Y" and count == 1:
    print("\nYour component has", count, "load bearing surface:",surface)
    print("\nYou have a base support!")
elif bottom == "Y" and top == "Y" and count == 2:
    print("\nYour component has", count, "load bearing surfaces:",surface)
    print("\nYou have a base dual-support component!")
elif bottom == "Y" and left == "Y" and right == "Y" and count == 3:
        print("\nYour component has", count, "load bearing surfaces:",surface)
        print("\nYou have a base tri-support component!")
elif bottom == "Y"  and top == "Y" and left == "Y" and right == "Y" and count == 4:
        print("\nYour component has", count, "load bearing surfaces:",surface)
        print("\nYou have a quad-support component!!")
elif bottom == "Y"  and left == "Y" and right == "Y" and front_back == "Y" and count == 5:
        print("\nYour component has", count, "load bearing surfaces:",surface)
        print("\nYou have a enclosed shell!")
elif bottom == "Y"  and top == "Y" and left == "Y" and right == "Y" and front_back == "Y" and count == 6:
        print("\nYour component has", count, "load bearing surfaces:",surface)
        print("\nYou have a fully-constrained block!")
elif left == "Y" and right == "Y" and count == 2:
    print("\nYour component has", count, "load bearing surfaces:",surface)
    print("\nYour component does not fit any category.")
    print("Perhaps the component is incorrectly oriented.")
elif bottom == "Y" and front_back == "Y" and count == 3:
    print("\nYour component has", count, "load bearing surfaces:",surface)
    print("\nYour component does not fit any category.")
    print("Perhaps the component is incorrectly oriented.")
else:
    if count == 1:
        
        print("\nYour component has", count, "load bearing surface:",surface)
        print("\nYour component does not fit any category.")
        print("Perhaps the component is incorrectly oriented.")
    else:
        print("\nYour component has", count, "load bearing surfaces:",surface)
        print("\nYour component does not fit any category.")
        print("Perhaps the component is incorrectly oriented.")

    
    
    