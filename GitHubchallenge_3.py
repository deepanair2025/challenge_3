# Write a Python program to play a Stone-Paper-Scissors game against the computer.
import random
sys_point  = 0
my_point   = 0
my_choice  = ""
sys_choice = ""
choice     = [""]

def fun_choice():
    global my_choice
    global sys_choice
    global choice
    choice = ["stone", "paper", "scissor"]
    print("stone, paper, scissor")
    my_choice = input("enter your choice")
    sys_choice = random.choice(choice)
    print("my choice is", my_choice)
    print("sys choice is", sys_choice)
    return

def my_point_fun():
    global my_point
    my_point += 1
    print("my point = ", my_point, "sys_point = ", sys_point)
    if my_point != 5:
        print("*******PLAY AGAIN*******")
        fun_choice()

def sys_point_fun():
    global sys_point
    sys_point += 1
    print("my point = ", my_point, "sys_point = ", sys_point)
    if sys_point != 5:
        print("*******PLAY AGAIN*******")
        fun_choice()

fun_choice()
while True:
    if my_point == 5 or sys_point == 5:
        if my_point == 5:

            print("you win")
        else:
            print("you lose")
        break
    elif my_choice == sys_choice:
        print("same choice")
        fun_choice()
    elif my_choice == choice[0] and sys_choice == choice[1]:#stone and paper
        my_point_fun()
    elif my_choice == choice[0] and sys_choice == choice[2]:#stone and scissor
        my_point_fun()
    elif my_choice == choice[1] and sys_choice == choice[0]: #paper and stone
        sys_point_fun()
    elif my_choice == choice[1] and sys_choice == choice[2]: #paper and scissor
        sys_point_fun()
    elif my_choice == choice[2] and sys_choice == choice[0]:#scissor and stone
        sys_point_fun()
    elif my_choice == choice[2] and sys_choice == choice[1]: #scissor and paper
        my_point_fun()
    else:
        print("wrong choice")
        fun_choice()












