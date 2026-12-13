import subprocess
from pathlib import Path

def run_git(*args , repo_path="."):
    path = Path(repo_path)
    if not path.exists() or not path.is_dir():
        return {"ok": False, "output": "", "error": "Directory does not exist."}
    cmd = ["git"] + list(args)
    try:
        result = subprocess.run(cmd, cwd=str(path), capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            return {"ok": True, "output": result.stdout.strip(), "error": ""}
        else:
            return {"ok": False, "output": "", "error": result.stderr.strip()}
    except FileNotFoundError:
        return {"ok": False, "output": "", "error": "Git is not installed"}
    except subprocess.TimeoutExpired:
        return {"ok": False, "output": "", "error": "Git command timed out"}

if __name__ == "__main__":
    while True:    
        raw_cmd = input("git -->   ", ).strip()
        if not raw_cmd:
            continue
        if raw_cmd.lower() in ("exit", "quit"):
            break
        parts = raw_cmd.split()
        res = run_git(*parts)
        if res["ok"]:
            print(res["output"])
        else:  
            print("Error:", res["error"])  
