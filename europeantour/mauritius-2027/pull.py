"""Mauritius 2027103: the leaderboard + finished cards + Laurie Canter's card, straight from the tour's open data feed (curl reaches it).
usage: pull.py OUTDIR [all|finished]"""
import sys, json, time, os, subprocess
EV = "2027103"; API = "https://fdapi.europeantour.com/api/sportdata"
out = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else "finished"
os.makedirs(out, exist_ok=True)
def get(path):
    r = subprocess.run(["curl", "-s", "--max-time", "30", API + path], capture_output=True, text=True)
    return json.loads(r.stdout) if r.stdout.strip().startswith("{") else None
lb = get(f"/Leaderboard/Strokeplay/{EV}/type/load")
json.dump(lb, open(f"{out}/leaderboard.json", "w"))
cards = {}
for pl in lb["Players"]:
    done = pl.get("HolesPlayed") == 18 or bool(pl.get("IsFinished"))
    if mode == "finished" and not done and pl.get("LastName", "").upper() != "CANTER": continue
    cards[pl["PlayerId"]] = get(f"/Scorecard/Strokeplay/Event/{EV}/Player/{pl['PlayerId']}")
    time.sleep(0.2)
json.dump(cards, open(f"{out}/scorecards.json", "w"))
print(len(lb["Players"]), "players;", len(cards), "scorecards")
