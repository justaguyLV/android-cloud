import json, urllib.request

req = urllib.request.Request(
    "https://api.github.com/repos/justaguyLV/game-mod-menus/releases/tags/%D9%84%D9%88%D9%8A%D8%BA%D8%AA%D8%AA%D8%A8%D8%A7%D9%8A%D8%B9%D8%A8",
    headers={"Accept": "application/vnd.github+json"}
)
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read())

url = None
for a in data.get("assets", []):
    if a["name"].endswith(".apks"):
        url = a["browser_download_url"]
        print("Resolved asset URL:", url)

if url:
    with open("resolved_url.txt", "w") as f:
        f.write(url)
else:
    print("No .apks asset found. Full response:", data)
