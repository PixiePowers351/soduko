import math
import random
import time

timer = time.time()

board = [[0 for y in range(0,9)] for x in range(0,9)] #create 9x9 board with only 0
rangeX = [[0,3],[3,6],[6,9]]
row = 0

#revisions test; to be deleted in finale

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

print(time.time() - timer)
#store and print
file = open("board.txt","w")
for x in board:
    buffer = "".join([str(y) for y in x])
    file.writelines(f"{buffer}\n")
    print(buffer)
file.close()