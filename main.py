from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
FRONT_END = ROOT / "front_end"
for path in (str(ROOT), str(FRONT_END)):
    if path not in sys.path:
        sys.path.insert(0, path)

import curses
from back_end.brain import ask
from front_end import tui


def main():
    print("Welcome to HexaAssistant! Your personal project manager!")
    print("Enter /help for more")
    choice = input("Enter [1] if you want to start the tui or enter [2] if you want to stay in this script: ").strip()

    if choice == "1":
        curses.wrapper(tui.main)
    elif choice == "2":
        while True:
            question = input("Ask HexaAssistant --> ").strip()
            if not question:
                continue
            elif question == "/help":
                print("Ask a question in Natural Language, and I will respond to it!\nEnter /quit or /exit to exit the program")
                continue
            elif question in ("/quit", "/exit"):
                break

            res = ask(question)
            if not res["ok"]:
                print(res["error"])
            else:
                print(res["output"])
    else:
        print("Invalid choice. Please run again and enter 1 or 2.")


if __name__ == "__main__":
    main()
