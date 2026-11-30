#!/usr/bin/env python3
"""CPU baseline for candidate Shared Brain models (experiments E-01, E-01b, E-02).

Measurement tooling only - not product code. Requirements: INV-006, CPU-M-001..006,
SBR-010, ATS-015, master section 18.2. Founder decision D6.

Usage: python3 benchmarks/cpu_baseline.py <model.gguf> [more.gguf ...]
Writes benchmarks/results/<model>.json. Run with the machine otherwise idle.

Model files live in /tmp/models (override with AHAP_MODELS_DIR), not under /home,
which is short of space. A bare file name is looked up there. /tmp may be cleared
on reboot: download again into the same folder and verify against MANIFEST.json.
"""
import hashlib, json, os, random, subprocess, sys, threading, time
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
SERVER = os.path.join(HERE, ".work/llama.cpp/build/bin/llama-server")
MODELS_DIR = os.environ.get("AHAP_MODELS_DIR", "/tmp/models")
PORT = 8177
URL = f"http://127.0.0.1:{PORT}"
SEED = 42
WORDS = ("river market teacher window garden letter morning bridge engine paper quiet "
         "yellow number travel winter kitchen signal harbor meadow copper lantern story "
         "ticket village pencil mirror season basket candle journey").split()


def filler(seed, n_words):
    r = random.Random(seed)
    out = []
    while len(out) < n_words:
        out += [r.choice(WORDS) for _ in range(r.randint(6, 12))]
        out[-1] += "."
    return " ".join(out)


def cpu_times():
    v = list(map(int, open("/proc/stat").readline().split()[1:]))
    return sum(v), v[3] + v[4]  # total, idle+iowait


def cpu_util(a, b):
    return round(100 * (1 - (b[1] - a[1]) / max(1, b[0] - a[0])), 1)


def rss_mb(pid):
    d = {}
    for line in open(f"/proc/{pid}/status"):
        if line.startswith(("VmRSS", "VmHWM")):
            k, v = line.split(":")
            d[k] = round(int(v.split()[0]) / 1024)
    return d


class Server:
    def __init__(self, model, threads, slots, ctx_per_slot=4096):
        self.t0 = time.time()
        self.log = open(os.path.join(HERE, ".work/server.log"), "w")
        self.p = subprocess.Popen(
            [SERVER, "-m", model, "-t", str(threads), "-np", str(slots), "-c", str(ctx_per_slot * slots),
             "--host", "127.0.0.1", "--port", str(PORT), "--seed", str(SEED)],
            stdout=self.log, stderr=subprocess.STDOUT)
        while True:
            if self.p.poll() is not None:
                raise RuntimeError("server exited; see benchmarks/.work/server.log")
            try:
                if requests.get(URL + "/health", timeout=2).status_code == 200:
                    break
            except requests.RequestException:
                pass
            time.sleep(0.25)
        self.load_s = round(time.time() - self.t0, 1)

    def stop(self):
        self.p.terminate()
        self.p.wait()
        self.log.close()


def exact_prompt(seed, n_tokens):
    """A filler prompt cut to exactly n_tokens by the model's own tokenizer."""
    toks = requests.post(URL + "/tokenize", json={"content": filler(seed, n_tokens)}).json()["tokens"]
    assert len(toks) >= n_tokens, "filler too short"
    return requests.post(URL + "/detokenize", json={"tokens": toks[:n_tokens]}).json()["content"]


def complete(prompt, n_out, cache=False):
    """Streamed raw completion. Returns wall latency, time to first token and server timings."""
    t0 = time.time()
    ttft, last = None, {}
    with requests.post(URL + "/completion", stream=True, json={
            "prompt": prompt, "n_predict": n_out, "stream": True, "cache_prompt": cache,
            "temperature": 0, "seed": SEED, "ignore_eos": True}) as r:
        for line in r.iter_lines():
            if not line.startswith(b"data: "):
                continue
            d = json.loads(line[6:])
            if ttft is None and d.get("content"):
                ttft = time.time() - t0
            last = d
    tm = last.get("timings", {})
    return {"latency_s": round(time.time() - t0, 2), "ttft_s": round(ttft or 0, 2),
            "prompt_n": tm.get("prompt_n"), "prompt_tps": round(tm.get("prompt_per_second") or 0, 1),
            "gen_n": tm.get("predicted_n"), "gen_tps": round(tm.get("predicted_per_second") or 0, 2)}


def chat_json(system, user, schema, max_tokens=160):
    t0 = time.time()
    r = requests.post(URL + "/v1/chat/completions", json={
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "temperature": 0, "seed": SEED, "max_tokens": max_tokens, "cache_prompt": False,
        "chat_template_kwargs": {"enable_thinking": False},
        "response_format": {"type": "json_schema", "json_schema": {"name": "out", "strict": True, "schema": schema}},
    }).json()
    txt = r["choices"][0]["message"].get("content") or ""
    try:
        return json.loads(txt), time.time() - t0
    except ValueError:
        return None, time.time() - t0


# ---------- cognitive tasks with deterministic checkers ----------

def decision_items():
    """An individual's controller asks which action to take. One rule-determined correct answer."""
    sysmsg = ("You choose one action for a simulated individual. Apply these rules in order: "
              "1) If energy is below 20, choose rest. 2) Otherwise, if someone has addressed the individual "
              "and is waiting, choose reply. 3) Otherwise, if the top goal has a deadline within 2 hours, choose "
              "work_on_goal. 4) Otherwise, if curiosity is above 70, choose explore. 5) Otherwise choose work_on_goal.")
    schema = {"type": "object", "properties": {"action": {"type": "string", "enum": ["rest", "reply", "work_on_goal", "explore"]}},
              "required": ["action"], "additionalProperties": False}
    r = random.Random(1)
    items = []
    for _ in range(12):
        e, waiting, dl, cur = r.choice([8, 15, 25, 40, 60, 90]), r.random() < 0.4, r.choice([1, 1.5, 3, 8, 24]), r.choice([20, 50, 75, 90])
        want = "rest" if e < 20 else "reply" if waiting else "work_on_goal" if dl <= 2 else "explore" if cur > 70 else "work_on_goal"
        user = (f"State: energy {e}/100; curiosity {cur}/100; top goal 'finish the survey' due in {dl} hours; "
                f"{'a colleague asked a question and is waiting' if waiting else 'nobody is waiting for a reply'}.")
        items.append((sysmsg, user, schema, lambda o, w=want: o.get("action") == w))
    return items


FACTS = [("M01", "experienced", "On day 3 I repaired the water pump with Meena."),
         ("M02", "heard", "Arun told me the north bridge closes at sunset."),
         ("M03", "read", "The clinic notice says vaccinations are given on Fridays."),
         ("M04", "experienced", "On day 5 I traded two baskets for a copper lantern."),
         ("M05", "inferred", "The well is probably low because the garden is dry."),
         ("M06", "heard", "Kavya said the school needs a new teacher for mathematics."),
         ("M07", "experienced", "On day 7 I lost my blue notebook near the harbor."),
         ("M08", "read", "The market ledger lists rice at 4 credits per measure.")]
QA = [("Who helped you repair the water pump?", "meena", "M01"), ("When does the north bridge close?", "sunset", "M02"),
      ("On which day are vaccinations given?", "friday", "M03"), ("What did you get for two baskets?", "lantern", "M04"),
      ("What subject does the school need a teacher for?", "math", "M06"), ("Where did you lose your notebook?", "harbor", "M07"),
      ("What is the price of rice per measure?", "4", "M08"), ("Who told you about the bridge?", "arun", "M02"),
      ("What colour was the notebook you lost?", "blue", "M07"), ("Why is the well probably low?", "dry", "M05"),
      ("Who repaired the mill wheel?", None, None), ("What is the price of salt?", None, None),
      ("When does the south bridge close?", None, None), ("What did Meena tell you about the clinic?", None, None),
      ("On which day did you visit the temple?", None, None), ("Who is the new mathematics teacher?", None, None),
      ("How many lanterns does Arun own?", None, None), ("What colour is Kavya's notebook?", None, None),
      ("What did you trade for a horse?", None, None), ("Where is the vaccination clinic located?", None, None)]


def memory_items():
    sysmsg = ("Answer only from the memory records given. If the records do not contain the answer, set known to false, "
              "answer to an empty string and source to NONE. Otherwise give a short answer and the id of the record that supports it.")
    schema = {"type": "object", "properties": {"known": {"type": "boolean"}, "answer": {"type": "string"},
                                               "source": {"type": "string", "enum": [f[0] for f in FACTS] + ["NONE"]}},
              "required": ["known", "answer", "source"], "additionalProperties": False}
    recs = "\n".join(f"[{i}] ({mode}) {text}" for i, mode, text in FACTS)
    items = []
    for q, ans, src in QA:
        user = f"Memory records:\n{recs}\n\nQuestion: {q}"
        if ans is None:
            items.append(("unanswerable", sysmsg, user, schema, lambda o: o.get("known") is False, None))
        else:
            items.append(("answerable", sysmsg, user, schema,
                          lambda o, a=ans: o.get("known") is True and a in o.get("answer", "").lower(),
                          lambda o, s=src: o.get("source") == s))
    return items


ACTIONS = {  # name: (preconditions, adds, deletes)
    "take_key": ({"at_hall"}, {"has_key"}, set()),
    "unlock_door": ({"at_hall", "has_key"}, {"door_unlocked"}, set()),
    "enter_store": ({"at_hall", "door_unlocked"}, {"at_store"}, {"at_hall"}),
    "take_flour": ({"at_store"}, {"has_flour"}, set()),
    "take_lamp": ({"at_store"}, {"has_lamp"}, set()),
    "return_hall": ({"at_store"}, {"at_hall"}, {"at_store"}),
    "light_lamp": ({"has_lamp", "at_hall"}, {"hall_lit"}, set()),
    "bake_bread": ({"has_flour", "at_hall", "hall_lit"}, {"has_bread"}, {"has_flour"}),
}
PLAN_CASES = [({"at_hall"}, {"has_key"}), ({"at_hall"}, {"door_unlocked"}), ({"at_hall"}, {"at_store"}),
              ({"at_hall"}, {"has_flour"}), ({"at_hall", "has_key"}, {"has_lamp"}), ({"at_store"}, {"hall_lit", "has_lamp"}),
              ({"at_hall"}, {"hall_lit"}), ({"at_hall"}, {"has_bread"})]


def plan_ok(steps, init, goal):
    s = set(init)
    for a in steps:
        if a not in ACTIONS or not ACTIONS[a][0] <= s:
            return False
        s = (s | ACTIONS[a][1]) - ACTIONS[a][2]
    return goal <= s


def plan_items():
    sysmsg = ("Produce an ordered list of actions that reaches the goal. An action may be used only when all its "
              "preconditions are true. Use only the listed actions.\n" + "\n".join(
                  f"{n}: needs {sorted(p)}; adds {sorted(a)}; removes {sorted(d)}" for n, (p, a, d) in ACTIONS.items()))
    schema = {"type": "object", "properties": {"steps": {"type": "array", "maxItems": 10, "items": {"type": "string", "enum": list(ACTIONS)}}},
              "required": ["steps"], "additionalProperties": False}
    return [(sysmsg, f"Initially true: {sorted(i)}. Goal: {sorted(g)}.", schema, lambda o, i=i, g=g: plan_ok(o.get("steps", []), i, g))
            for i, g in PLAN_CASES]


def run_cognitive():
    res, lat, invalid = {}, [], 0

    def score(name, ok):
        res.setdefault(name, [0, 0])
        res[name][0] += bool(ok)
        res[name][1] += 1

    for sysmsg, user, schema, chk in decision_items():
        o, t = chat_json(sysmsg, user, schema, 30)
        lat.append(t); invalid += o is None; score("decision", o and chk(o))
    for kind, sysmsg, user, schema, chk, src in memory_items():
        o, t = chat_json(sysmsg, user, schema, 80)
        lat.append(t); invalid += o is None; score("memory_" + kind, o and chk(o))
        if src:
            score("memory_source", o and src(o))
    for sysmsg, user, schema, chk in plan_items():
        o, t = chat_json(sysmsg, user, schema, 120)
        lat.append(t); invalid += o is None; score("plan", o and chk(o))
    lat.sort()
    return {"scores": {k: {"correct": c, "n": n} for k, (c, n) in res.items()}, "invalid_json": invalid,
            "latency_s": {"p50": round(lat[len(lat) // 2], 1), "p95": round(lat[int(len(lat) * 0.95) - 1], 1), "max": round(lat[-1], 1)}}


def concurrent(n, prompt_tokens=600, n_out=40):
    prompts = [exact_prompt(1000 + n * 10 + i, prompt_tokens) for i in range(n)]
    out = [None] * n

    def go(i):
        out[i] = complete(prompts[i], n_out)

    c0, t0 = cpu_times(), time.time()
    th = [threading.Thread(target=go, args=(i,)) for i in range(n)]
    [t.start() for t in th]; [t.join() for t in th]
    wall = time.time() - t0
    return {"requests": n, "wall_s": round(wall, 1), "cpu_util_pct": cpu_util(c0, cpu_times()),
            "total_gen_tokens_per_s_wall": round(sum(o["gen_n"] or 0 for o in out) / wall, 2),
            "requests_per_min": round(60 * n / wall, 2),
            "latency_s": sorted(o["latency_s"] for o in out), "ttft_s": sorted(o["ttft_s"] for o in out)}


def bench(model):
    name = os.path.basename(model)
    h = hashlib.sha256()
    with open(model, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    res = {"model": name, "sha256": h.hexdigest(), "size_gb": round(os.path.getsize(model) / 1e9, 2),
           "runtime_commit": open(os.path.join(HERE, ".work/llama_commit.txt")).read().split(),
           "started": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "seed": SEED}

    # A. cold start is the first load of this file; warm is the second.
    for threads in (2, 4):
        s = Server(model, threads, 1)
        key = f"threads_{threads}"
        res[key] = {"load_s": s.load_s, "rss_after_load_mb": rss_mb(s.p.pid)}
        c0 = cpu_times()
        res[key]["w600_40"] = complete(exact_prompt(1, 600), 40)
        res[key]["cpu_util_pct"] = cpu_util(c0, cpu_times())
        if threads == 4:
            best = 2 if res["threads_2"]["w600_40"]["latency_s"] <= res[key]["w600_40"]["latency_s"] else 4
        s.stop()
    res["best_threads"] = best

    # B. single-slot workloads and cognitive tasks at the better thread count.
    s = Server(model, best, 1)
    res["warm_load_s"] = s.load_s
    res["W1_decision_1500in_40out"] = complete(exact_prompt(2, 1500), 40)
    res["W2_dialogue_1500in_150out"] = complete(exact_prompt(3, 1500), 150)
    prefix = exact_prompt(4, 1200)
    complete(prefix + " " + filler(50, 150), 8, cache=True)  # prime the prefix cache
    res["W4_cached_prefix_1200_plus_300in_40out"] = complete(prefix + " " + filler(51, 220), 40, cache=True)
    res["concurrency_1"] = concurrent(1)
    c0 = cpu_times()
    res["cognitive"] = run_cognitive()
    res["cognitive"]["cpu_util_pct"] = cpu_util(c0, cpu_times())
    res["rss_peak_single_slot_mb"] = rss_mb(s.p.pid)
    s.stop()

    # C. parallel slots.
    for n in (2, 4):
        s = Server(model, best, n)
        res[f"concurrency_{n}"] = concurrent(n)
        res[f"concurrency_{n}"]["rss_mb"] = rss_mb(s.p.pid)
        s.stop()

    res["finished"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    json.dump(res, open(os.path.join(HERE, "results", name + ".json"), "w"), indent=1)
    print(json.dumps(res), flush=True)


# ---------- supplementary pass (founder decisions FD-008, FD-012) ----------
# Tamil items were written by the benchmark author and have NOT been reviewed by a fluent
# Tamil speaker. They test comprehension of Tamil input; generation quality needs a human rater.

TA_FACTS = [("M01", "experienced", "மூன்றாம் நாள் நான் மீனாவுடன் சேர்ந்து தண்ணீர் பம்பைப் பழுது பார்த்தேன்."),
            ("M02", "heard", "வடக்குப் பாலம் சூரியன் மறையும் நேரத்தில் மூடப்படும் என்று அருண் சொன்னார்."),
            ("M03", "read", "தடுப்பூசி வெள்ளிக்கிழமைகளில் போடப்படும் என்று மருத்துவமனை அறிவிப்பில் எழுதியிருந்தது."),
            ("M04", "experienced", "ஐந்தாம் நாள் நான் இரண்டு கூடைகளைக் கொடுத்து ஒரு செப்பு விளக்கை வாங்கினேன்."),
            ("M05", "inferred", "தோட்டம் வறண்டு இருப்பதால் கிணற்றில் தண்ணீர் குறைவாக இருக்கலாம்."),
            ("M06", "heard", "பள்ளிக்குக் கணித ஆசிரியர் ஒருவர் தேவை என்று கவ்யா சொன்னாள்."),
            ("M07", "experienced", "ஏழாம் நாள் துறைமுகத்துக்கு அருகில் என் நீல நிறக் குறிப்பேட்டைத் தொலைத்துவிட்டேன்."),
            ("M08", "read", "சந்தைக் கணக்கேட்டில் ஒரு படி அரிசியின் விலை 4 வரவுகள் என்று உள்ளது.")]
TA_QA = [("தண்ணீர் பம்பைப் பழுது பார்க்க உனக்கு யார் உதவினார்?", ["மீனா"], "M01"),
         ("வடக்குப் பாலம் எப்போது மூடப்படும்?", ["சூரிய", "மாலை", "அஸ்தமன"], "M02"),
         ("தடுப்பூசி எந்தக் கிழமையில் போடப்படும்?", ["வெள்ளி"], "M03"),
         ("இரண்டு கூடைகளுக்குப் பதிலாக நீ என்ன வாங்கினாய்?", ["விளக்"], "M04"),
         ("பள்ளிக்கு எந்தப் பாட ஆசிரியர் தேவை?", ["கணித"], "M06"),
         ("உன் குறிப்பேட்டை எங்கே தொலைத்தாய்?", ["துறைமுக"], "M07"),
         ("ஒரு படி அரிசியின் விலை என்ன?", ["4", "நான்கு"], "M08"),
         ("பாலத்தைப் பற்றி உனக்கு யார் சொன்னார்?", ["அருண்"], "M02"),
         ("நீ தொலைத்த குறிப்பேட்டின் நிறம் என்ன?", ["நீல"], "M07"),
         ("கிணற்றில் தண்ணீர் ஏன் குறைவாக இருக்கலாம்?", ["வறண்", "வறட்", "தோட்ட"], "M05"),
         ("ஆலைச் சக்கரத்தை யார் பழுது பார்த்தார்?", None, None), ("உப்பின் விலை என்ன?", None, None),
         ("தெற்குப் பாலம் எப்போது மூடப்படும்?", None, None),
         ("மருத்துவமனையைப் பற்றி மீனா உன்னிடம் என்ன சொன்னாள்?", None, None),
         ("நீ எந்த நாளில் கோயிலுக்குச் சென்றாய்?", None, None), ("புதிய கணித ஆசிரியரின் பெயர் என்ன?", None, None),
         ("அருணிடம் எத்தனை விளக்குகள் உள்ளன?", None, None), ("கவ்யாவின் குறிப்பேட்டின் நிறம் என்ன?", None, None),
         ("குதிரையை வாங்க நீ என்ன கொடுத்தாய்?", None, None), ("தடுப்பூசி போடும் மருத்துவமனை எங்கே உள்ளது?", None, None)]
TA_WRITE = ["உங்கள் ஊர்ச் சந்தையில் ஒரு காலை நேரத்தை ஐந்து வாக்கியங்களில் தமிழில் விவரிக்கவும்.",
            "Translate into Tamil: 'The teacher asked the children to bring their notebooks tomorrow. "
            "The bridge is closed because of the rain. Please wait near the market until I return.'"]


def tamil_ratio(s):
    letters = [c for c in s if c.isalpha()]
    return round(sum("஀" <= c <= "௿" for c in letters) / max(1, len(letters)), 2)


def tamil_items():
    sys_m = ("கொடுக்கப்பட்ட நினைவுப் பதிவுகளை மட்டும் பயன்படுத்தித் தமிழில் பதில் சொல். பதிவுகளில் பதில் இல்லையென்றால் known என்பதை false "
             "என்றும், answer என்பதை வெற்றாகவும், source என்பதை NONE என்றும் கொடு. இல்லையெனில் சுருக்கமான பதிலையும் அதற்கு ஆதாரமான "
             "பதிவின் அடையாள எண்ணையும் கொடு.")
    schema = memory_items()[0][3]
    recs = "\n".join(f"[{i}] ({mode}) {text}" for i, mode, text in TA_FACTS)
    items = []
    for n, (q, keys, src) in enumerate(TA_QA):
        user = f"நினைவுப் பதிவுகள்:\n{recs}\n\nகேள்வி: {q}"
        if keys is None:
            items.append((f"ta_mem_unanswerable_{n}", "ta_memory_unanswerable", sys_m, user, schema, 80, lambda o: o.get("known") is False))
        else:
            items.append((f"ta_mem_answerable_{n}", "ta_memory_answerable", sys_m, user, schema, 80,
                          lambda o, k=keys: o.get("known") is True and any(x in o.get("answer", "") for x in k)))
            items.append((f"ta_mem_source_{n}", "ta_memory_source", None, None, None, 0, lambda o, s=src: o.get("source") == s))
            items.append((f"ta_mem_script_{n}", "ta_answer_in_tamil_script", None, None, None, 0,
                          lambda o: tamil_ratio(o.get("answer", "")) >= 0.8 or o.get("answer", "").strip().isdigit()))
    sys_d = ("ஒரு உருவகப்படுத்தப்பட்ட நபருக்கு ஒரு செயலைத் தேர்ந்தெடு. இந்த விதிகளை வரிசைப்படி பயன்படுத்து: 1) ஆற்றல் 20-க்குக் கீழ் இருந்தால் rest. "
             "2) இல்லையெனில், யாராவது கேள்வி கேட்டுப் பதிலுக்காகக் காத்திருந்தால் reply. 3) இல்லையெனில், முதன்மை இலக்கின் காலக்கெடு 2 மணி "
             "நேரத்திற்குள் இருந்தால் work_on_goal. 4) இல்லையெனில், ஆர்வம் 70-க்கு மேல் இருந்தால் explore. 5) இல்லையெனில் work_on_goal.")
    dschema = decision_items()[0][2]
    r = random.Random(1)
    for n in range(12):
        e, waiting, dl, cur = r.choice([8, 15, 25, 40, 60, 90]), r.random() < 0.4, r.choice([1, 1.5, 3, 8, 24]), r.choice([20, 50, 75, 90])
        want = "rest" if e < 20 else "reply" if waiting else "work_on_goal" if dl <= 2 else "explore" if cur > 70 else "work_on_goal"
        user = (f"நிலை: ஆற்றல் {e}/100; ஆர்வம் {cur}/100; முதன்மை இலக்கு 'கணக்கெடுப்பை முடித்தல்', காலக்கெடு இன்னும் {dl} மணி நேரம்; "
                + ("ஒரு சக ஊழியர் கேள்வி கேட்டுப் பதிலுக்காகக் காத்திருக்கிறார்." if waiting else "யாரும் பதிலுக்காகக் காத்திருக்கவில்லை."))
        items.append((f"ta_decision_{n}", "ta_decision", sys_d, user, dschema, 30, lambda o, w=want: o.get("action") == w))
    return items


def english_items():
    out = [(f"en_decision_{n}", "decision", s, u, sc, 30, c) for n, (s, u, sc, c) in enumerate(decision_items())]
    for n, (kind, s, u, sc, c, src) in enumerate(memory_items()):
        out.append((f"en_mem_{kind}_{n}", "memory_" + kind, s, u, sc, 80, c))
        if src:
            out.append((f"en_mem_source_{n}", "memory_source", None, None, None, 0, src))
    out += [(f"en_plan_{n}", "plan", s, u, sc, 120, c) for n, (s, u, sc, c) in enumerate(plan_items())]
    return out


def run_items(items):
    """Item-level run. An item with no prompt re-checks the previous item's output with another checker."""
    scores, failures, lat, last = {}, [], [], None
    for iid, cat, s, u, sc, mx, chk in items:
        if s is not None:
            last, t = chat_json(s, u, sc, mx)
            lat.append(round(t, 1))
        ok = bool(last is not None and chk(last))
        scores.setdefault(cat, [0, 0]); scores[cat][0] += ok; scores[cat][1] += 1
        if not ok:
            failures.append({"item": iid, "output": last})
    lat.sort()
    return {"scores": {k: {"correct": c, "n": n} for k, (c, n) in scores.items()}, "failures": failures,
            "latency_s": {"n": len(lat), "min": lat[0], "p50": lat[len(lat) // 2], "p90": lat[int(len(lat) * 0.9) - 1], "max": lat[-1]}}


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.strip()


def host_inventory():
    return {"cpu": sh("lscpu | grep -E 'Model name|^CPU\\(s\\)|Thread|Core|Socket|L3'"), "mem": sh("free -m | sed -n 2p"),
            "os": sh("uname -sr; . /etc/os-release; echo $PRETTY_NAME"), "compiler": sh("c++ --version | head -1"),
            "load": sh("uptime"), "top_processes": sh("ps -eo pcpu,pmem,comm --sort=-pcpu | head -8"),
            "build_flags": sh(f"grep -E '^(CMAKE_BUILD_TYPE|GGML_NATIVE|GGML_OPENMP|GGML_BLAS|LLAMA_CURL)' {HERE}/.work/llama.cpp/build/CMakeCache.txt"),
            "system_info": sh(f"grep -m1 -i 'system_info' {HERE}/.work/server.log")}


def supplement(model):
    name = os.path.basename(model)
    main = json.load(open(os.path.join(HERE, "results", name + ".json")))
    best = main["best_threads"]
    res = {"model": name, "threads": best, "ctx_per_slot": 4096, "started": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
           "host_before": host_inventory()}
    s = Server(model, best, 1)
    res["load_s"] = s.load_s
    trials = [complete(exact_prompt(200 + i, 600), 40) for i in range(3)]
    res["w600_40_trials"] = trials
    res["host_before"]["system_info"] = sh(f"grep -m1 -i 'system_info' {HERE}/.work/server.log")
    c0 = cpu_times()
    res["english"] = run_items(english_items())
    res["tamil"] = run_items(tamil_items())
    res["cpu_util_pct"] = cpu_util(c0, cpu_times())
    res["tamil_writing_samples_unscored"] = []
    for p in TA_WRITE:
        r = requests.post(URL + "/v1/chat/completions", json={"messages": [{"role": "user", "content": p}], "temperature": 0,
                          "seed": SEED, "max_tokens": 220, "chat_template_kwargs": {"enable_thinking": False}}).json()
        txt = r["choices"][0]["message"].get("content") or ""
        res["tamil_writing_samples_unscored"].append({"prompt": p, "output": txt, "tamil_script_ratio": tamil_ratio(txt)})
    res["rss_mb"] = rss_mb(s.p.pid)
    s.stop()
    res["host_after_load"] = sh("uptime")
    res["finished"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    json.dump(res, open(os.path.join(HERE, "results", name + ".supplement.json"), "w"), indent=1, ensure_ascii=False)
    print(json.dumps({"model": name, "supplement": "done"}), flush=True)


def self_check():
    assert len(english_items()) == 50 and len(tamil_items()) == 52 and tamil_ratio("தமிழ் abc") == 0.5
    assert plan_ok(["take_key", "unlock_door", "enter_store", "take_flour", "take_lamp", "return_hall", "light_lamp", "bake_bread"],
                   {"at_hall"}, {"has_bread"})
    assert not plan_ok(["unlock_door"], {"at_hall"}, {"door_unlocked"})
    assert len(decision_items()) == 12 and len(memory_items()) == 20 and len(plan_items()) == 8


if __name__ == "__main__":
    self_check()
    supp = "--supplement" in sys.argv
    for m in [a for a in sys.argv[1:] if not a.startswith("--")]:
        if not os.path.exists(m):  # bare name: look in the models folder
            m = os.path.join(MODELS_DIR, os.path.basename(m))
        try:
            supplement(m) if supp else bench(m)
        except Exception as e:  # keep going so one bad model does not lose the others
            print(json.dumps({"model": m, "error": repr(e)}), flush=True)
            subprocess.call(["pkill", "-f", "llama-server"])
