from pyfiglet import figlet_format
def get_banner(text="HexaAssistant", font="slant"):
    return figlet_format(text, font=font)

if __name__ == "__main__":
    print(get_banner())