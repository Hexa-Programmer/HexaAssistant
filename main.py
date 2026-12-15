from pathlib import Path
from back_end.brain import ask

def main():
        print("Welcome to HexaAssistant! Your personal project manager!")
        print("Enter /help for more")
        while True:
            acquistion = input("Ask HexaAssistant --> ").strip()
            if acquistion == "/help":
                print("Ask a question in Natural Language, and I will respond to it!\nEnter /quit or /exit to exit the program")
            if acquistion == "/quit" or acquistion == "/exit":
                break
            a = ask(acquistion)
            if not a["ok"]:
                print(a["error"])
            else:
                print(a["output"])

if __name__ == "__main__": 
    main()