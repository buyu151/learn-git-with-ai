import random

W, H = 12, 8                      # board size
snake = [(5, 4), (4, 4), (3, 4)]  # head first
food = (8, 2)
moves = {"w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}
score = 0

def draw():
    print("#" * (W + 2))
    for y in range(H):
        row = ""
        for x in range(W):
            if (x, y) == snake[0]:
                row += "@"
            elif (x, y) in snake:
                row += "o"
            elif (x, y) == food:
                row += "*"
            else:
                row += " "
        print("#" + row + "#")
    print("#" * (W + 2))
    print("Score:", score)

while True:
    draw()
    key = input("w/a/s/d then Enter (q quits): ").strip().lower()
    if key == "q":
        break
    if key not in moves:
        continue
    dx, dy = moves[key]
    head = (snake[0][0] + dx, snake[0][1] + dy)
    if not (0 <= head[0] < W and 0 <= head[1] < H) or head in snake:
        print("Game over! Score:", score)
        break
    snake.insert(0, head)
    if head == food:
        score += 1
        food = random.choice([(x, y) for x in range(W) for y in range(H) if (x, y) not in snake])
    else:
        snake.pop()
