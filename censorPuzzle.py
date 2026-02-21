import random

#subset to clear out squares
score = open("saveFile.txt","r")
score = score.readlines()
score = int(score[0])

dif = random.randint(5,score)

board = open("board.txt","r")
board = board.readlines()
board = [list(x[:9]) for x in board]

while dif > 0:
    pos = [random.randint(0,8),random.randint(0,8)]
    if board[pos[0]][pos[1]] != "*":
        board[pos[0]][pos[1]] = "*"
        dif -= 1

file = open("board.txt","w")
for x in board:
    buffer = "".join([y for y in x])
    buffer += "\n"
    file.writelines(buffer)

file.close()

file = open("boardOrg.txt","w")
for x in board:
    buffer = "".join([y for y in x])
    buffer += "\n"
    file.writelines(buffer)

file.close()