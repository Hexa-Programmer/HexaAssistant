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

def is_git_repo(repo_path="."):
    res = run_git("rev-parse", "--is-inside-work-tree", repo_path=repo_path)
    if res["ok"] and res["output"] == "true":
        return True
    else:
        return False

def get_branch(repo_path="."):
    res = run_git("branch", "--show-current", repo_path=repo_path)
    if res["ok"] and not res["output"]:
        res["output"] = "HEAD"
    return res

def get_status(repo_path="."):
    res = run_git("status", "--short", repo_path=repo_path)
    if res["ok"] and not res["output"]:
        res["output"] = "Working Tree Clean"
    return res

def get_recent_commits(count, repo_path="."):
    res = run_git("log", f"-n{count}", "--oneline", repo_path=repo_path)
    if not res["ok"]:
        res["output"] = "This repository does not have any commits"
    return res

if __name__ == "__main__":
    while True: 
        if is_git_repo() == True:
            print("Git is working!")
            branch_res = get_branch()
            print(f"Branch: {branch_res['output']}")
            status_res = get_status()
            print(f"Status: {status_res['output']}")
            commits_res = get_recent_commits(3)
            print(f"Recent commits: {commits_res['output']}")
        else:
            print("Git is not working!")
            break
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