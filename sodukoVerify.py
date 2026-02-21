#import soduko file
file = open("board.txt","r")
file = file.readlines()
board = [[int(file[x][y]) for y in range(0,9)] for x in range(0,9)]
valid = True

#check solution validity
while True:
    #check for rows
    for x in range(0,9):
        co = [board[x][y] for y in range(0,9)]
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

print(valid)