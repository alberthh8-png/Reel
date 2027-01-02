"""Cuánto pesa cada agente al arrancar y en total. Uso: python equipo/medir_arranque.py [cuántos]   (los últimos agentes lanzados; por defecto, 10)"""
import glob, io, json, os, sys
sys.stdout.reconfigure(encoding="utf8")
n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
base = os.path.expanduser("~/.claude/projects/C--Albert-Reel/*/subagents/agent-*.jsonl")
print("agente | fecha | pasos | arranque | final | releído en total")
for f in sorted(glob.glob(base), key=os.path.getmtime)[-n:]:
    pasos, fecha = {}, ""
    for l in io.open(f, encoding="utf8", errors="ignore"):
        if '"usage"' not in l:
            continue
        d = json.loads(l); m = d.get("message") or {}; u = m.get("usage")
        if d.get("type") == "assistant" and u:
            fecha = fecha or d.get("timestamp", "")[:16]
            r = u.get("cache_read_input_tokens", 0)
            pasos[m["id"]] = (u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + r, r)
    meta = f[:-6] + ".meta.json"
    tipo = json.load(io.open(meta, encoding="utf8")).get("agentType", "?") if os.path.exists(meta) else "?"
    if pasos:
        v = list(pasos.values()); print(tipo, "|", fecha, "|", len(v), "|", v[0][0], "|", v[-1][0], "|", sum(x[1] for x in v))
