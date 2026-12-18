# Мягкий прогон: ввод по токенам или как есть, без печати подсказок, сравнение без регистра и пробелов.
import os, sys, subprocess, tempfile, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grade import TASKS, SETS, CLASS_SET, LETTERS, ROOT, WORKS, groups
WRAP = "import builtins,sys\nbuiltins.input=lambda p='': (lambda l: (_ for _ in ()).throw(EOFError) if l=='' else l.rstrip('\\n'))(sys.stdin.readline())\nsrc=open(sys.argv[1],encoding='utf-8').read()\nexec(compile(src,sys.argv[1],'exec'),{'__name__':'__main__'})\n"
def n(s): return "".join(s.lower().split())
def run(code, data, limit):
    with tempfile.TemporaryDirectory() as d:
        w = os.path.join(d, "w.py"); open(w, "w").write(WRAP)
        try:
            p = subprocess.run([sys.executable, "-I", w, code], input=data, capture_output=True, timeout=limit*3, cwd=d)
        except subprocess.TimeoutExpired:
            return None
        return p.stdout.decode("utf-8", "replace") if p.returncode == 0 else None
out = {}
for cls, st_set in CLASS_SET.items():
    base = os.path.join(WORKS, cls)
    for st in sorted(os.listdir(base)):
        for i, task in enumerate(SETS[st_set]):
            code = os.path.join(base, st, LETTERS[i] + ".py")
            if os.path.getsize(code) <= 40: continue
            folder, limit, pts = TASKS[task]
            tests = [t for v in groups(folder).values() for t in v]
            okA = okB = 0
            for t in tests:
                p = os.path.join(ROOT, folder, f"{int(t):02d}")
                raw = open(p, "rb").read(); exp = n(open(p + ".a").read())
                if len(raw) > 200000:  # большие тесты в мягком режиме не гоняем
                    continue
                a = run(code, raw, limit); b = run(code, b"\n".join(raw.split()) + b"\n", limit)
                okA += a is not None and n(a) == exp; okB += b is not None and n(b) == exp
            small = sum(1 for t in tests if os.path.getsize(os.path.join(ROOT, folder, f"{int(t):02d}")) <= 200000)
            print(f"{cls:5} {st:24} {LETTERS[i]} {task:22} как есть {okA}/{small}  по токенам {okB}/{small}", flush=True)
