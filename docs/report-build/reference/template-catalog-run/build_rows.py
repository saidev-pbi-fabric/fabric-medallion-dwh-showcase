# Step 1: builds one row per template folder with a picture, checks every picture link returns HTTP 200, downloads pictures.
import json, os, urllib.parse, urllib.request, concurrent.futures as cf
P = r"~/AppData/Local/Temp/claude/s/110004920745/scratchpad/full"
RAW = "https://raw.githubusercontent.com/data-goblin/powerbi-macguyver-toolbox/main/"
WEB = "https://github.com/data-goblin/powerbi-macguyver-toolbox/tree/main/"
tree = open(os.path.join(os.environ["TEMP"], "mg_tree.txt"), encoding="utf-8").read().splitlines()
rows = []
for x in tree:
    parts = x.split("/")
    if len(parts) == 3 and parts[0] in ("bar-charts", "kpi-cards", "line-charts") and x.lower().endswith(".png"):
        fam, folder, fn = parts
        rows.append({"family": fam, "name": folder, "folder": f"{fam}/{folder}", "picture": RAW + urllib.parse.quote(x),
                     "template_link": WEB + urllib.parse.quote(f"{fam}/{folder}"), "file": fn,
                     "overview": folder.startswith("all-")})
os.makedirs(P + "/img", exist_ok=True)
def get(i_r):
    i, r = i_r
    req = urllib.request.Request(r["picture"], headers={"User-Agent": "Mozilla/5.0"})
    try:
        d = urllib.request.urlopen(req, timeout=60).read()
        open(f"{P}/img/{i:02d}.png", "wb").write(d)
        r["http"] = 200; r["img"] = f"{i:02d}.png"
    except Exception as e:
        r["http"] = str(e)
with cf.ThreadPoolExecutor(8) as ex:
    list(ex.map(get, enumerate(rows, 1)))
json.dump(rows, open(P + "/rows.json", "w"), indent=1)
ok = sum(1 for r in rows if r["http"] == 200)
print("rows", len(rows), "| links 200:", ok, "| overview:", sum(r["overview"] for r in rows))
for fam in ("bar-charts", "kpi-cards", "line-charts"):
    print(fam, sum(1 for r in rows if r["family"] == fam))
print("big images (>200KB):", [r["img"] for r in rows if r.get("img") and os.path.getsize(f"{P}/img/{r['img']}") > 200000])
