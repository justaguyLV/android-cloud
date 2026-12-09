#!/usr/bin/env python3
"""Push one local file into game-mod-menus repo under debug/<name> using the
GitHub Contents API. Usage: push_debug_file.py <token> <repo> <path_in_repo> <local_file> <commit_msg>"""
import sys, json, base64, urllib.request

token, repo, path, localfile, msg = sys.argv[1:6]
H = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

sha = ""
try:
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}/contents/{path}?ref=main", headers=H)
    sha = json.loads(urllib.request.urlopen(req).read()).get("sha", "")
except Exception:
    pass

body = {"message": msg, "branch": "main",
        "content": base64.b64encode(open(localfile, "rb").read()).decode()}
if sha:
    body["sha"] = sha

req2 = urllib.request.Request(
    f"https://api.github.com/repos/{repo}/contents/{path}",
    data=json.dumps(body).encode(), headers=H, method="PUT")
try:
    resp = urllib.request.urlopen(req2)
    print(path, "->", resp.status)
except Exception as e:
    print(path, "-> ERROR", e)
