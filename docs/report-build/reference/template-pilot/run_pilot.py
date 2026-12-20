# Pilot for the template catalog: builds 3 rows, times Luna (list) and Terra (use lines), reads tokens from Codex output.
import json, os, re, subprocess, time, urllib.parse, urllib.request
P = r"~/AppData/Local/Temp/claude/s/110004920745/scratchpad/pilot"
RAW = "https://raw.githubusercontent.com/data-goblin/powerbi-macguyver-toolbox/main/"
picks = ["bar-charts/bar-chart", "line-charts/line-chart", "kpi-cards/kpi-sparkline-trend"]
tree = open(os.path.join(os.environ["TEMP"], "mg_tree.txt"), encoding="utf-8").read().splitlines()

def tokens(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    m = re.findall(r"tokens used\s*\n?\s*([\d,]+)", t)
    return int(m[-1].replace(",", "")) if m else -1

# Step 2 (Luna): rows from the tree list
t0 = time.time()
rows = []
for p in picks:
    pngs = [x for x in tree if x.startswith(p + "/") and x.endswith(".png")]
    fam, name = p.split("/")
    rows.append({"name": name, "family": fam, "folder": p, "picture": RAW + urllib.parse.quote(pngs[0]) if pngs else "NONE"})
json.dump(rows, open(P + "/rows.json", "w"), indent=1)
brief = ("You get 3 rows (JSON below). For each, check the picture link is a raw GitHub URL ending in .png and print one line per row: "
         "name | folder | picture URL | LINK_OK or LINK_BAD. Do not write files.\n" + json.dumps(rows))
open(P + "/luna_brief.md", "w").write(brief)
subprocess.run(f'codex exec -m gpt-6-luna -s read-only --skip-git-repo-check -C "{P}" -o "{P}/luna_out.md" - < "{P}/luna_brief.md" > "{P}/luna_log.txt" 2>&1', shell=True, timeout=600)
luna_s = round(time.time() - t0)
print("LUNA seconds", luna_s, "tokens", tokens(P + "/luna_log.txt"))

# Step 3 (Terra): download pictures, Terra writes use lines
t1 = time.time()
imgs = []
for i, r in enumerate(rows):
    f = f"{P}/t{i+1}.png"
    req = urllib.request.Request(r["picture"], headers={"User-Agent": "Mozilla/5.0"})
    open(f, "wb").write(urllib.request.urlopen(req, timeout=60).read())
    imgs.append(f)
tb = ("You see 3 pictures of Power BI visual templates, in this order: " + "; ".join(f"image {i+1} = {r['name']}" for i, r in enumerate(rows)) +
      ". For each, write exactly: '<name> | Use: <one line, what question it answers> | Not when: <one line> | Looks like: <what you see>'. Plain words, no em dashes. Do not write files.")
open(P + "/terra_brief.md", "w").write(tb)
cmd = f'codex exec -m gpt-6.1-terra -s read-only --skip-git-repo-check -C "{P}" ' + " ".join(f'-i "{f}"' for f in imgs) + f' -o "{P}/terra_out.md" - < "{P}/terra_brief.md" > "{P}/terra_log.txt" 2>&1'
subprocess.run(cmd, shell=True, timeout=900)
terra_s = round(time.time() - t1)
print("TERRA seconds (incl. download)", terra_s, "tokens", tokens(P + "/terra_log.txt"))
