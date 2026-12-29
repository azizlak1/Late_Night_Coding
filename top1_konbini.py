"""
File: trucspref.py
Author: Aziz Kouyate
Date: Someday at 02 AM
Section: 32
E-mail: azizlakl@umbc.edu
Description: Inspired from Konbini's Top 1
"""

import random
import math

questions = ["artist", "music album", "anime character", "hero", "animal",
             "video game", "food", "actor/actress", "city", "destination", 
             "application", "anime", "show", "sport", "movie", 
             "cloth", "athlete", "object", "book", "color", 
             "hobby", "subject at school"]

quarts = []
demis= []
finale = []

def asker_helper(l0=questions, l1=quarts):
    random.shuffle(l0)
    ans=""
    
    for i in range(8):
        ans= input(f"\nWhat is your favorite {questions[i]}?\n")
        
        while ans=="" or ans==" ":
            print("Invalid Input\nPlease don't try to break my code, I might cry :(\n" )
            ans= input(f"What is your favorite {questions[i]}?\n")
            
        l1.append(ans)
        
    
        
def quarts_helper(l1=quarts, l2=demis):
    choice = "-1"
    i=0
    
    for i in range(0,8,2):
        choice = input(f"Do you prefer:\n1. {l1[i]} \n2. {l1[i+1]}\n")
        
        if choice != "0":
            while choice != "1" and choice != "2" and choice != "0" and choice != l1[i] and choice != l1[i+1]:
                print("Invalid Input\nPlease don't try to break my code, I might cry :(\n" )
                choice = input(f"Do you prefer:\n1. {l1[i]} \n2. {l1[i+1]}\n")
            
            if choice == "1":
                l2.append(l1[i])
            elif choice == "2":
                l2.append(l1[i+1])
            else:
                l2.append(choice)
        
        else:
            return

def demis_helper(l2=demis, l3=finale):
    choice = "-1"
    
    for i in range(0,4,2):
        choice = input(f"Do you prefer:\n1. {l2[i]} \n2. {l2[i+1]}\n")
        if choice != "0":
            while choice != "1" and choice != "2" and choice != "0" and choice != l2[i] and choice != l2[i+1]:
                print("Invalid Input\nPlease don't try to break my code, I might cry :(\n" )
                choice = input(f"Do you prefer:\n1. {l2[i]} \n2. {l2[i+1]}\n")
            
            if choice == "1":
                l3.append(l2[i])
            elif choice == "2":
                l3.append(l2[i+1])
            else:
                l3.append(choice)
        
        else:
            return

def final_helper(l3=finale):
    str0 = ""
    choice = "-1"
    
    for i in range(0,2,2):
        choice = input(f"Do you prefer:\n1. {l3[i]} \n2. {l3[i+1]}\n")
        if choice != "0":
            while choice != "1" and choice != "2" and choice != "0" and choice != l3[i] and choice != l3[i+1]:
                print("Invalid Input\nPlease don't try to break my code, I might cry :(\n" )
                choice = input(f"Do you prefer:\n1. {l3[i]} \n2. {l3[i+1]}\n")
            
            if choice == "1":
                str0 = l3[i]
            elif choice == "2":
                str0 = l3[i+1]
            else:
                str0 = choice
        
        else:
            return
        
    return str0
    
        
        

if __name__ == '__main__':

    print("Let's find your Top1 ever") 
    
    asker_helper()
    
    print("\nThe quarter-finals of your Top1 start now!!\n")
    
    quarts_helper()
    
    print("\nThe demi-finals of your Top1 start now!!\n")
    
    demis_helper()
    
    print("\nNow the finals!!!\n")
    
    gagnant = final_helper()
    
    print(f"\nYour Top1 is {gagnant}!!!\n")
    

#Fais un truc avec des stats. Genre 100% des fois
# que le hobby prefere etait demande, c'est arrive en final

#Essai de fit tt les fonctions en une seul avec une seule liste. Et utilise %2 pour les choix


