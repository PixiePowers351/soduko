from colorama import Fore, Style
import copy
import keyboard
import time
import os

board = open("board.txt","r")
board = board.readlines()
board = [list(x) for x in board]
boardOrg = open("boardOrg.txt","r")
boardOrg = boardOrg.readlines()
boardOrg = [list(x) for x in boardOrg]

userPos = [0,0]
def display():
    os.system('cls')
    for x in range(0,9):
        buffer = ""
        for y in range(0,9):
            #user select
            if [x,y] == userPos:
                buffer = f"{buffer} {Fore.YELLOW}{Style.BRIGHT}{board[x][y]}{Style.RESET_ALL} "
            
            #not filled
            elif board[x][y] == "*":
                buffer = f"{buffer} {Fore.BLACK}{Style.DIM}{board[x][y]}{Style.RESET_ALL} "

            #filled
            elif boardOrg[x][y] == "*":
                buffer = f"{buffer} {Style.DIM}{board[x][y]}{Style.RESET_ALL} "

            else:
                buffer = f"{buffer} {board[x][y]} "

            if (y+1)%3 == 0 and y!=8:
                buffer = f"{buffer}|"
        
        print(buffer)
        if (x+1)%3 == 0 and x!=8:
            print(" ———————————————————————————")

display()

while True:
    if boardOrg[userPos[0]][userPos[1]] == "*" and keyboard.is_pressed("enter"):
        if board[userPos[0]][userPos[1]] == "*" or board[userPos[0]][userPos[1]] == "9":
            board[userPos[0]][userPos[1]] = "1"
        else:
            board[userPos[0]][userPos[1]] = str(int(board[userPos[0]][userPos[1]])+1)
        
        display()
        time.sleep(0.15)
    
    if keyboard.is_pressed("s"):

        file = open("board.txt","w")
        for x in board:
            buffer = "".join(x)
            file.writelines(buffer)
        
        file.close()

        quit()

    if keyboard.is_pressed("right") and userPos[1] < 8:
        userPos[1] += 1
        display()
        time.sleep(0.15)

    if keyboard.is_pressed("left") and userPos[1] > 0:
        userPos[1] -= 1
        display()
        time.sleep(0.15)

    if keyboard.is_pressed("up") and userPos[0] > 0:
        userPos[0] -= 1
        display()
        time.sleep(0.15)

    if keyboard.is_pressed("down") and userPos[0] < 8:
        userPos[0] += 1
        display()
        time.sleep(0.15)
    