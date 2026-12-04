W, H = 12, 8                      # board size
snake = [(5, 4), (4, 4), (3, 4)]  # head first

def draw():
    print("#" * (W + 2))
    for y in range(H):
        row = ""
        for x in range(W):
            if (x, y) == snake[0]:
                row += "@"
            elif (x, y) in snake:
                row += "o"
            else:
                row += " "
        print("#" + row + "#")
    print("#" * (W + 2))

draw()
