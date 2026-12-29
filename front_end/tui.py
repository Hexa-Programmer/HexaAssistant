from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from back_end.brain import ask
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
    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(1, curses.COLOR_WHITE, -1)
    curses.init_pair(2, curses.COLOR_GREEN, -1)
    curses.init_pair(3, 208, -1)
    curses.init_pair(4, curses.COLOR_CYAN, -1)
    curses.init_pair(5, curses.COLOR_MAGENTA, -1)
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(500)
    icon_path = Path(__file__).parent / "ascii_art" / "message_icon.txt"
    with open (icon_path, "r") as f:
        icon = f.read()
    lines = icon.splitlines()
    icon_height = len(lines)
    icon_width = max(len(line) for line in lines)
    git_icon_path = Path(__file__).parent / "ascii_art" / "git_icon.txt"
    with open (git_icon_path, "r") as f:
        git_icon = f.read()
    git_icon_lines = git_icon.splitlines()
    git_icon_height = len(git_icon_lines)
    git_icon_width = max(len(line) for line in git_icon_lines)
    history = [] 
    while True:
        stdscr.erase()
        banner = get_banner("HexaAssistant", font="slant")
        draw_ascii(stdscr, banner, start_y=1, start_x=2, attr=curses.color_pair(1) | curses.A_BOLD)
        height, width = stdscr.getmaxyx()
        title = "Ask any questions related to your project!"
        line_length = width - len(title)
        left = line_length//2
        right = line_length-left
        stdscr.addstr(6, 0, "═" * left + title + "═" * right)
        rectangle(stdscr, height - 4, 2, height - 2, width - 3)
        start_x = max(2, width - icon_width - 4)
        start_y = 7 + ((height - 4) - 7 - icon_height) // 2 + 3
        start_x_g = 3
        start_y_g = 7 + ((height - 4) - 7 - git_icon_height) // 2 + 3
        if start_y_g >= 7 and start_y_g + git_icon_height < height - 4:
            draw_ascii(stdscr, git_icon, start_y_g, start_x_g, curses.color_pair(3) | curses.A_DIM)
        if start_y >= 7 and start_y + icon_height < height - 4:
            draw_ascii(stdscr, icon, start_y, start_x, curses.color_pair(2) | curses.A_DIM)
        top_y = 8
        max_width = max(0, start_x - 3)
        for sender, dialogue in history:
            if sender == "User":
                color = curses.color_pair(4)
            else:
                color = curses.color_pair(5)
            for idx, line in enumerate(dialogue.splitlines()):
                if top_y >= height - 4:
                    break
                if idx == 0:
                    row_text = f"{sender}: {line}"
                else:
                    row_text = f"  {line}"
                safe_line = row_text[:max_width]
                stdscr.addstr(top_y, width//2- 20, safe_line, color)
                top_y += 1

        stdscr.box()
        stdscr.refresh()
        max_lines = (height - 4) - top_y

        win = curses.newwin(1, width - 6, height - 3, 3)
        box = Textbox(win)
        curses.curs_set(1)
        box.edit()            
        curses.curs_set(0)
        message = box.gather().strip()
        if message == "":
            continue
        elif message == "quit" or message == "exit" or message == "/quit" or message == "/exit":
            break
        res = ask(message)
        if res["ok"]:
            reply = res["output"]
        else:
            reply = res["error"]
        history.append(("User", message))
        history.append(("HexaAssistant", reply))
        stdscr.box()
        stdscr.refresh()

if __name__ == "__main__":
    curses.wrapper(main)