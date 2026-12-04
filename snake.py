W, H = 12, 8                      # board size
snake = [(5, 4), (4, 4), (3, 4)]  # head first
moves = {"w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}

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

while True:
    draw()
    key = input("w/a/s/d then Enter (q quits): ").strip().lower()
    if key == "q":
        break
    if key not in moves:
        continue
    dx, dy = moves[key]
    head = (snake[0][0] + dx, snake[0][1] + dy)
    snake.insert(0, head)
    snake.pop()
