import subprocess
print("HexaAssistant v0.1-alpha")

init = subprocess.run(
    ["git", "--version"],
    capture_output=True,
    text=True
)

if __name__ == "__main__":
    print(init)