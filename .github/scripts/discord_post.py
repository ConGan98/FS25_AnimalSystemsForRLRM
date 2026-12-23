"""Posts GitHub issues into the Discord forums #asr-bugs and #asr-suggestions.

Run by .github/workflows/discord.yml. One way only: nothing comes back from Discord.
- Issue opened: makes a forum post, tagged from the form's "What is it about?" answer, then leaves a comment on the
  issue with the post's link. The hidden marker in that comment is how later runs find the post.
- Comment added, issue closed or reopened: adds a message to the same post.

Issue text is written by strangers. It is only ever read from the event file, never put in a shell command, and every
message is sent with mentions switched off.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

GUILD = "1503837857003868397"
MARKER = re.compile(r"<!-- discord-post:(\d{15,22}) -->")
BOT = "github-actions[bot]"

BUG_TAGS = {
    "Animals moving or getting stuck": "1581645638775349269",
    "Pastures and grazing": "1581645638775349270",
    "Lanes, gates and transport": "1581645638775349271",
    "Crush, shearing box and hand tools": "1581645638775349272",
    "Milking": "1581645638775349273",
    "Sheds and buildings": "1581645638775349274",
    "Feeding, water and pushers": "1581645638775349274",
    "Menus, texts and translations": "1581645638775349275",
    "Another mod, a map, or something else": "1581645638775349276",
    "Slow game or stutter": "1581645638775349277",
    "Crash or won't load": "1581645638830137426",
}
IDEA_TAGS = {
    "Animals and how they behave": "1581645642567262209",
    "Pastures and grazing": "1581645642567262210",
    "Lanes, gates and transport": "1581645642567262211",
    "Crush, shearing box and hand tools": "1581645642567262212",
    "Milking": "1581645642567262213",
    "Sheds and buildings": "1581645642567262214",
    "Menus and herd register": "1581645642567262215",
    "New animals": "1581645642567262216",
    "Other mods and maps": "1581645642567262217",
    "Something else": "1581645642600808612",
}
BUG_OTHER, IDEA_OTHER = "1581645638775349276", "1581645642600808612"
MENUS = "1581645638775349275"


def sections(body):
    """The form's answers by their label. GitHub writes a form as '### Label' and then the answer."""
    parts = re.split(r"^### (.+?)\s*$", (body or "").replace("\r\n", "\n"), flags=re.M)
    out = {}
    for label, text in zip(parts[1::2], parts[2::2]):
        text = text.strip()
        out.setdefault(label.strip(), "" if text == "_No response_" else text)
    return out


def tidy(text, limit):
    """Comments and pictures out (a picture's address is no use as text), and cut to length."""
    text = re.sub(r"<!--.*?-->", "", text or "", flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)|<img[^>]*>", "(picture on GitHub)", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text if len(text) <= limit else text[:limit - 1].rstrip() + "…"


def person(user):
    return {"name": user["login"], "url": user["html_url"], "icon_url": user["avatar_url"]}


def first_post(issue):
    """(which forum, the message) for a new issue."""
    labels = {label["name"] for label in issue.get("labels", [])}
    answers = sections(issue.get("body"))
    area = answers.get("What is it about?", "")
    fields = []

    if "idea" in labels:
        forum, tag = "ideas", IDEA_TAGS.get(area, IDEA_OTHER)
        text = answers.get("What would you like?") or issue.get("body")
        extra = [("How it would help", answers.get("How would it help your farm?"), False)]
    elif "translation" in labels:
        forum, tag = "bugs", MENUS
        text = answers.get("What does it say now, and where?") or issue.get("body")
        extra = [("Should say", answers.get("What should it say?"), False), ("Language", answers.get("Language"), True)]
    else:
        forum, tag = "bugs", BUG_TAGS.get(area, BUG_OTHER)
        text = answers.get("What happened, and what did you expect?") or issue.get("body")
        extra = [("How to make it happen", answers.get("How can I make it happen?"), False),
                 ("Version", answers.get("Animal Systems version"), True),
                 ("RLRM", answers.get("Realistic Livestock RM version"), True),
                 ("Map", answers.get("Map"), True)]

    for name, value, inline in extra:
        if value:
            fields.append({"name": name, "value": tidy(value, 1000) or "-", "inline": inline})

    end = f" (GitHub #{issue['number']})"
    return forum, {
        "thread_name": tidy(issue["title"], 100 - len(end)) + end,
        "applied_tags": [tag],
        "content": f"Reported on GitHub: <{issue['html_url']}>\n"
                   "-# Replies here don't reach GitHub. To answer whoever reported it, use the link.",
        "embeds": [{"author": person(issue["user"]), "description": tidy(text, 3000) or "-", "fields": fields,
                    "color": 0x3498DB if forum == "ideas" else 0xD73A4A}],
    }


def update(event_name, event):
    """The message for a comment, or for an issue closed or reopened."""
    issue = event["issue"]
    if event_name == "issue_comment":
        comment = event["comment"]
        return {"embeds": [{"author": person(comment["user"]), "description": tidy(comment["body"], 3000) or "-",
                            "url": comment["html_url"], "title": "Comment on GitHub", "color": 0x8B949E}]}
    if event["action"] == "reopened":
        return {"content": f"🔓 Reopened on GitHub: <{issue['html_url']}>"}
    why = {"not_planned": " as not planned", "duplicate": " as a duplicate"}.get(issue.get("state_reason"), "")
    return {"content": f"🔒 Closed on GitHub{why}: <{issue['html_url']}>"}


def call(method, url, body=None, headers=None):
    data = None if body is None else json.dumps(body).encode()
    for _ in range(6):
        request = urllib.request.Request(url, data=data, method=method, headers={
            "Content-Type": "application/json", "User-Agent": "DiscordBot (asr-issues, 1.0)", **(headers or {})})
        try:
            with urllib.request.urlopen(request, timeout=30) as reply:
                raw = reply.read()
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as error:
            text = error.read()[:300].decode("utf-8", "replace")
            if error.code == 429:
                try:
                    wait = float(json.loads(text).get("retry_after", 2))
                except ValueError:
                    wait = 2.0
                time.sleep(min(wait, 30) + 0.3)
                continue
            # The address is a secret, so only the answer is shown.
            raise SystemExit(f"{method} failed: HTTP {error.code} {text}")
    raise SystemExit("rate limited too often")


def github(method, path, body=None):
    return call(method, f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}{path}", body, {
        "Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Accept": "application/vnd.github+json"})


def find_post(number):
    """The Discord post's id from our own comment. Anyone else's comment with a marker in it is ignored."""
    page = 1
    while True:
        comments = github("GET", f"/issues/{number}/comments?per_page=100&page={page}")
        for comment in comments:
            found = MARKER.search(comment["body"] or "")
            if found and comment["user"]["login"] == BOT:
                return found.group(1)
        if len(comments) < 100:
            return None
        page += 1


def send(forum, message, query):
    hook = os.environ["DISCORD_IDEAS_WEBHOOK" if forum == "ideas" else "DISCORD_BUGS_WEBHOOK"]
    return call("POST", f"{hook}?wait=true{query}", {**message, "allowed_mentions": {"parse": []}})


def main():
    name = os.environ["GITHUB_EVENT_NAME"]
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as file:
        event = json.load(file)
    issue = event["issue"]
    number = issue["number"]

    if issue.get("pull_request") or event.get("comment", {}).get("user", {}).get("type") == "Bot":
        print("a pull request or a bot's comment: nothing to post")
        return

    if name == "issues" and event["action"] == "opened":
        if find_post(number):
            print("already posted")
            return
        forum, message = first_post(issue)
        post = str(send(forum, message, "")["channel_id"])
        github("POST", f"/issues/{number}/comments", {"body":
               f"Thanks. This is also posted on [the mod's Discord](https://discord.com/channels/{GUILD}/{post}) "
               "(you need to be a member to open it). Please add anything new here, as replies there don't reach "
               f"GitHub.\n<!-- discord-post:{post} -->"})
        print("posted to", forum)
        return

    # A comment made seconds after the issue can get here before the first run has left its marker.
    post = None
    for wait in (0, 10, 20):
        time.sleep(wait)
        post = find_post(number)
        if post:
            break
    if not post:
        print("::warning::no Discord post found for this issue, so nothing was sent")
        return
    forum = "ideas" if "idea" in {label["name"] for label in issue.get("labels", [])} else "bugs"
    send(forum, update(name, event), f"&thread_id={post}")
    print("added to the post in", forum)


if __name__ == "__main__":
    sys.exit(main())
