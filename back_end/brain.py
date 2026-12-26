from .git_ops import is_git_repo, get_branch, get_status, get_recent_commits
from pathlib import Path
import random
import json
from difflib import get_close_matches

RESPONSES_PATH = Path(__file__).parent / "responses.json"
INTENTS = {
    "branch": ["branch"],
    "status": ["status", "change", "changes", "modified", "modifications"],
    "commits": ["history", "commit", "commits", "recent", "recents", "progress", "log"],
    "summary": ["summary", "overview", "everything"],
}
def detect_intent(q):
    words = q.replace("?", "").replace("!", "").replace(".", "").split()
    for word in words:
        for intent, keywords in INTENTS.items():
            if get_close_matches(word, keywords, n=1, cutoff=0.75):
                return intent
    return None

with open(RESPONSES_PATH, "r", encoding="utf-8") as f:
    RESPONSES = json.load(f)
def pick(key):
    return random.choice(RESPONSES[key])

def ask(question, repo_path="."):                 #AKA a dumb llm lol
    path = Path(repo_path)
    if not path.exists() or not path.is_dir():
       return {"ok": False, "output": "", "error": "Directory does not exist."}
    q = question.strip().lower()
    if not q:
        return {"ok": False, "output": "", "error": "Please enter a question."}
    if not is_git_repo(repo_path):
        return {"ok": False, "output": "", "error": "Not inside a Git repository."}
    intent = detect_intent(q)
    if intent == "branch":
        res = get_branch(repo_path)
        if res["ok"]:
            res["output"] = f"{pick('branch')} {res['output']}"
        return res
    elif intent == "status":
        res = get_status(repo_path)
        if res["ok"] and not res["output"].strip():
            res["output"] = pick("status_clean")
        elif res["ok"] and res["output"].strip():
            res["output"] = f"{pick('status_unclean')}\n{res['output']}"
        return res
    elif intent == "commits":
        res = get_recent_commits(3, repo_path)
        if res["ok"]:
            res["output"] = f"{pick('commits')}\n{res['output']}"
        return res
    elif intent == "summary":
        a = get_branch(repo_path)
        b = get_status(repo_path)
        c = get_recent_commits(3, repo_path)
        combo = f"\n{pick('summary')}\nBranch: {a['output']}\nStatus: {b['output']}\nRecent Commits: {c['output']}"
        return {"ok": True, "output": combo, "error": ""}
    else:
        return {"ok": False, "output": "", "error": "Invalid Question."}
