import curses
from curses.textpad import Textbox, rectangle
from ascii_art.hexa_assistant_ascii import get_banner
from pathlib import Path

def draw_ascii(stdscr, ascii_str, start_y=1, start_x=2, attr=curses.A_NORMAL):
    max_y, max_x = stdscr.getmaxyx()
    
    for idx, line in enumerate(ascii_str.splitlines()):
        y = start_y + idx
        if y >= max_y:
            break 
        
        safe_line = line[: max(0, max_x - start_x - 1)]
        if safe_line:
            stdscr.addstr(y, start_x, safe_line, attr)

def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(500)
    icon_path = Path(__file__).parent / "ascii_art" / "message_icon.txt"
    with open (icon_path, "r") as f:
        icon = f.read()
    lines = icon.splitlines()
    icon_height = len(lines)
    icon_width = max(len(line) for line in lines)
    while True:
        banner = get_banner("HexaAssistant", font="slant")
        draw_ascii(stdscr, banner, start_y=1, start_x=2, attr=curses.A_BOLD)
        text = "Press Shift + Q to quit"
        height, width = stdscr.getmaxyx()
        stdscr.addstr(2, width - len(text) - 5, text)
        title = "Ask any questions related to your project!"
        line_length = width - len(title)
        left = line_length//2
        right = line_length-left
        stdscr.addstr(6, 0, "═" * left + title + "═" * right)
        rectangle(stdscr, height - 4, 2, height - 2, width - 3)
        start_x = max(2, width - icon_width - 4)
        start_y = 7 + ((height - 4) - 7 - icon_height) // 2 + 4
        if start_y >= 7 and start_y + icon_height < height - 4:
            draw_ascii(stdscr, icon, start_y, start_x, curses.A_DIM)
        stdscr.box()
        stdscr.refresh()

        win = curses.newwin(1, width - 6, height - 3, 3)
        box = Textbox(win)
        curses.curs_set(1)
        box.edit()
        curses.curs_set(0)
        message = box.gather()
        stdscr.box()
        stdscr.getch()
        stdscr.refresh()

if __name__ == "__main__":
    curses.wrapper(main)