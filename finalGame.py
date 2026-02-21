import math
import random
import time
from colorama import Fore, Style
import keyboard
import os
import copy

score = open("saveFile.txt","r")
score = score.readlines()
score = int(score[0])

while True:
    board = [[0 for y in range(0,9)] for x in range(0,9)] #create 9x9 board with only 0
    rangeX = [[0,3],[3,6],[6,9]]
    row = 0

    #iteration loop
    while row < 9:
            #fill decided column; if a place number is decided
            p = [[n for n in range(1,10)] for z in range(0,9)]
            notFilled = [z for z in range(0,9)]

            #eliminate squares
            for column in range(0,9):
                a = rangeX[math.floor(row/3)]
                b = rangeX[math.floor(column/3)]
                co = [board[z][m] for z in range(a[0],a[1]) for m in range(b[0],b[1])]

                for k in co:
                    try:
                        p[column].remove(k)
                    except:
                        ""

            #eliminate rows
            for ro in range(0,9):
                for col in range(0,9):
                    if board[ro][col] == 0:
                        break

                    else:
                        try:
                            p[col].remove(board[ro][col])
                        except:
                            ""

            #create the boolean table
            booleanP = [[False for grid in range(0,9)] for num in range(0,9)]
            #about table: row [] contains the position possibilities, column contain number possibilities

            for grid in range(0,9):
                for num in range(1,10):
                    try:
                        p[grid].remove(num)
                    except:
                        ""
                    else:
                        booleanP[grid][num-1] = True


            #while loop to continue filling until it is successfully filled (0ne true in each row and column)
            try:
                while len(notFilled) > 0:
                    position = 0
                    number = 0

                    #get number count: number of times repeated
                    numCount = [0 for z in range(0,9)]
                    for num in range(0,9):
                        c = 0
                        for grid in notFilled:
                            if booleanP[grid][num] == True:
                                c += 1
                        
                        numCount[num] = c

                    #get numbers available for each position
                    availCount = [0 for z in range(0,9)]

                    for grid in notFilled:
                        c = 0
                        for num in range(0,9):
                            if booleanP[grid][num] == True:
                                c += 1

                        availCount[grid] = c

                    #check if only one possible place for a number
                    for num in range(0,9):
                        if numCount[num] == 1:
                            for grid in notFilled:
                                if board[grid][num] == True:
                                    position = grid
                                    number = num+1
                                    break

                    #get shortest position:
                    minNum = 10
                    for grid in notFilled:
                        if availCount[grid] < minNum:
                            minNum = availCount[grid]
                            position = grid
                            possibilities = []
                            for num in range(0,9):
                                if booleanP[grid][num] == True:
                                    possibilities.append(num+1)
                            
                            random.shuffle(possibilities)
                            number = possibilities[0]

                    #fill number
                    board[row][position] = number

                    #remove from notFilled
                    notFilled.remove(position)

                    #remove number from unfilled positions
                    for grid in notFilled:
                        booleanP[grid][number-1] = False
            except:
                if row > 0:
                    row -= 1
                board[row] = [0 for z in range(0,9)]
            else:
                row += 1

    #subset to clear out squares

    dif = random.randint(score-10,score)

    while dif > 0:
        pos = [random.randint(0,8),random.randint(0,8)]
        if board[pos[0]][pos[1]] != "*":
            board[pos[0]][pos[1]] = "*"
            dif -= 1

    boardOrg = copy.deepcopy(board)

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
            if board[userPos[0]][userPos[1]] == "*":
                board[userPos[0]][userPos[1]] = 1
            elif board[userPos[0]][userPos[1]] == 9:
                board[userPos[0]][userPos[1]] = "*"
            else:
                board[userPos[0]][userPos[1]] += 1
            
            display()
            time.sleep(0.15)
        
        if keyboard.is_pressed("s"):
            valid = True

            #check solution valid
            while True:
                #check for rows
                for x in range(0,9):
                    co = [int(board[x][y]) for y in range(0,9) if board[x][y] != "*"]
                    list.sort(co)
                    if co != [z for z in range(1,10)]:
                        print(f"Row {x+1} is incorrect")
                        valid = False
                        break
                
                if valid == False:
                    break

                #check for columns
                for x in range(0,9):
                    co = [board[y][x] for y in range(0,9)]
                    list.sort(co)
                    if co != [z for z in range(1,10)]:
                        print(f"Column {x+1} is incorrect")
                        valid = False
                        break   

                if valid == False:
                    break

                #check for squares
                rangeX = [[0,3],[3,6],[6,9]]
                for x in rangeX:
                    for y in rangeX:
                        co = [board[z][m] for z in range(x[0],x[1]) for m in range(y[0],y[1])]
                        list.sort(co)
                        if co != [c for c in range(1,10)]:
                            print(f"Square {x[0]},{y[0]} is incorrect")
                            valid = False
                            break
                    if valid == False:
                        break
                    
                break

            if valid:
                if score < 81:
                    score += dif
                print("Solution is valid")
                time.sleep(0.75)

                break
            elif score > 11:
                score -= 1

            time.sleep(0.75)

            display()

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

    difNew = open("saveFile.txt","w")
    difNew.writelines(str(score))
    difNew.close()