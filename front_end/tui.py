import curses
from curses.textpad import Textbox, rectangle
from ascii_art.hexa_assistant_ascii import get_banner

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
        rectangle(stdscr, height - 4, 2, height - 2, width-3)
        stdscr.box()
        stdscr.getch()
        stdscr.refresh()

if __name__ == "__main__":
    curses.wrapper(main)