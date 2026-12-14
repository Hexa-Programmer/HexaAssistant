from git_ops import is_git_repo, get_branch, get_status, get_recent_commits
from pathlib import Path

def ask(question, repo_path="."):                 #AKA a dumb llm lol
    path = Path(repo_path)
    if not path.exists() or not path.is_dir():
       return {"ok": False, "output": "", "error": "Directory does not exist."}
    q = question.strip().lower()
    if not q:
        return {"ok": False, "output": "", "error": "Please enter a question."}
    if not is_git_repo(repo_path):
        return {"ok": False, "output": "", "error": "Not inside a Git repository."}

    if "branch" in q:
        return get_branch(repo_path)
    elif "status" in q or "change" in q or "modified" in q or "modifications" in q:
        return get_status(repo_path)
    elif "history" in q or "commit" in q or "recents" in q or "progress" in q or "log" in q:
        return get_recent_commits(3, repo_path)
    elif "summary" in q or "overview" in q or "everything" in q:
        a = get_branch(repo_path)
        b = get_status(repo_path)
        c = get_recent_commits(3, repo_path)
        combo = f"Here's a summary:\nBranch: {a['output']}\nStatus: {b['output']}\nRecent Commits: {c['output']}"
        return {"ok": True, "output": combo, "error": ""}
    else:
        return {"ok": False, "output": "", "error": "Invalid Question."}

if __name__ == "__main__":
    while True:
        acquistion = input("Ask HexaAssistant --> ").strip()
        if acquistion == "quit" or acquistion == "exit":
            break
        a = ask(acquistion)
        if not a["ok"]:
            print(a["error"])
        else:
            print(a["output"])