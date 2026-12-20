# Step 2: 6 parallel Terra runs (about 10 pictures each). Records seconds and tokens per run, checks row counts.
import json, re, subprocess, time, concurrent.futures as cf
P = r"~/AppData/Local/Temp/claude/s/110004920745/scratchpad/full"
rows = json.load(open(P + "/rows.json"))
N = 6
batches = [rows[i::N] for i in range(N)]

def run(b_i):
    b_i, batch = b_i
    lines = [f"{r['img'][:2]} = {r['name']}" + (" (OVERVIEW picture of many templates)" if r["overview"] else "") for r in batch]
    brief = ("You see %d pictures of Power BI visual templates, attached in this order (image number = row number): %s.\n"
             "For EACH row write exactly one line: '<NN> | <name> | Use: <one line, the question it answers> | Not when: <one line> | Looks like: <what you see, short>'. "
             "For an OVERVIEW picture write 'Use: overview of the family, <how many templates you can count>'. Plain words, no em dashes. "
             "Write exactly %d lines and nothing else. Do not write files." % (len(batch), "; ".join(lines), len(batch)))
    open(f"{P}/b{b_i}_brief.md", "w").write(brief)
    imgs = " ".join(f'-i "{P}/img/{r["img"]}"' for r in batch)
    t = time.time()
    subprocess.run(f'codex exec -m gpt-6.1-terra -s read-only --skip-git-repo-check -C "{P}" {imgs} -o "{P}/b{b_i}_out.md" - < "{P}/b{b_i}_brief.md" > "{P}/b{b_i}_log.txt" 2>&1', shell=True, timeout=1500)
    sec = round(time.time() - t)
    log = open(f"{P}/b{b_i}_log.txt", encoding="utf-8", errors="replace").read()
    m = re.findall(r"tokens used\s*\n?\s*([\d,]+)", log)
    out = open(f"{P}/b{b_i}_out.md", encoding="utf-8").read().strip().splitlines()
    n = sum(1 for l in out if re.match(r"^\d\d \|", l))
    return b_i, len(batch), n, sec, int(m[-1].replace(",", "")) if m else -1

t0 = time.time()
with cf.ThreadPoolExecutor(N) as ex:
    res = list(ex.map(run, enumerate(batches)))
tot_tok = 0
for b, want, got, sec, tok in res:
    print(f"batch {b}: rows in {want} out {got} | {sec}s | {tok} tokens")
    tot_tok += tok
print("TOTAL wall seconds", round(time.time() - t0), "| tokens", tot_tok)
use = {}
for b in range(N):
    for l in open(f"{P}/b{b}_out.md", encoding="utf-8").read().splitlines():
        m = re.match(r"^(\d\d) \| (.*)$", l)
        if m:
            use[m.group(1)] = m.group(2)
for r in rows:
    r["use_line"] = use.get(r["img"][:2], "MISSING")
json.dump(rows, open(P + "/rows_final.json", "w"), indent=1)
print("rows with use line:", sum(1 for r in rows if r["use_line"] != "MISSING"), "of", len(rows))
