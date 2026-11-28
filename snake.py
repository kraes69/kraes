import random
import curses


def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.keypad(True)

    height, width = stdscr.getmaxyx()
    if height < 10 or width < 20:
        raise SystemExit("Окно терминала слишком маленькое (минимум 20x10)")

    board = stdscr.subwin(height - 1, width, 0, 0)
    board.nodelay(True)
    board.keypad(True)
    board.timeout(120)

    snake = [(height // 2, width // 2)]
    direction = curses.KEY_RIGHT
    food = spawn_food(snake, height - 1, width)
    score = 0

    while True:
        board.erase()
        board.border()
        board.addstr(0, 2, f" Счёт: {score} ")
        board.addch(*food, "*")

        for y, x in snake:
            board.addch(y, x, "#")

        key = board.getch()
        if key in (curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT):
            opposite = {curses.KEY_UP: curses.KEY_DOWN,
                        curses.KEY_DOWN: curses.KEY_UP,
                        curses.KEY_LEFT: curses.KEY_RIGHT,
                        curses.KEY_RIGHT: curses.KEY_LEFT}
            if key != opposite[direction]:
                direction = key
        elif key in (ord("q"), ord("Q")):
            break

        head_y, head_x = snake[0]
        moves = {curses.KEY_UP: (-1, 0), curses.KEY_DOWN: (1, 0),
                 curses.KEY_LEFT: (0, -1), curses.KEY_RIGHT: (0, 1)}
        dy, dx = moves[direction]
        new_head = (head_y + dy, head_x + dx)

        hy, hx = new_head
        if (hy in (0, height - 2) or hx in (0, width - 1)
                or new_head in snake):
            game_over(board, score)
            break

        snake.insert(0, new_head)
        if new_head == food:
            score += 1
            food = spawn_food(snake, height - 1, width)
        else:
            snake.pop()


def spawn_food(snake, max_y, max_x):
    while True:
        pos = (random.randint(1, max_y - 2), random.randint(1, max_x - 2))
        if pos not in snake:
            return pos


def game_over(board, score):
    max_y, max_x = board.getmaxyx()
    msg = f" ИГРА ОКОНЧЕНА! Счёт: {score} "
    board.addstr(max_y // 2, max(1, (max_x - len(msg)) // 2), msg)
    board.refresh()
    curses.napms(1500)


if __name__ == "__main__":
    curses.wrapper(main)
