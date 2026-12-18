# Проверка олимпиадных работ по полным тестам с баллами по группам.
# Запуск: python3 grade.py  -> results.json и results.csv рядом
import csv, json, os, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor

ROOT = "/Users/isken/Downloads/Школьная Олимпиада/2026/tests"
WORKS = "/Users/isken/Documents/Олимпиада 2026/Работы по классам"
OUT = os.path.dirname(os.path.abspath(__file__))

# задача: (папка тестов, лимит сек, баллы групп 1..n)
TASKS = {
    "Треугольник": ("triangle", 1, [50, 50]),
    "Самса": ("samsa", 1, [40, 60]),
    "Маршрутка": ("marshrutka", 1, [50, 50]),
    "Лестница из кубиков": ("lestnica", 1, [40, 40, 20]),
    "Сдача сомами": ("sdacha", 1, [30, 70]),
    "Потепление": ("poteplenie", 2, [40, 60]),
    "Анаграммы": ("anagrammy", 1, [30, 30, 40]),
    "Простые числа": ("prostye", 2, [30, 40, 30]),
    "Скобки": ("skobki", 1, [30, 30, 40]),
}
SETS = {
    "7": ["Треугольник", "Самса", "Маршрутка", "Лестница из кубиков"],
    "8": ["Маршрутка", "Лестница из кубиков", "Сдача сомами", "Потепление"],
    "9-11": ["Сдача сомами", "Потепление", "Анаграммы", "Простые числа", "Скобки"],
}
CLASS_SET = {"7М-1": "7", "7М-2": "7", "8М": "8", "9М-1": "9-11", "9М-2": "9-11", "10М": "9-11", "11М": "9-11"}
LETTERS = "ABCDE"


def groups(folder):
    g = {}
    for line in open(os.path.join(ROOT, folder, "groups.txt")):
        k, v = line.split(":")
        g[int(k)] = v.split()
    return g


def norm(s):
    return "\n".join(l.rstrip() for l in s.strip().splitlines())


def run(code, test_in, limit):
    with tempfile.TemporaryDirectory() as d:
        t0 = time.time()
        try:
            p = subprocess.run([sys.executable, "-I", code], stdin=open(test_in, "rb"), capture_output=True,
                               timeout=limit * 3, cwd=d)
        except subprocess.TimeoutExpired:
            return "TL", None, ""
        dt = time.time() - t0
        if p.returncode != 0:
            return "RE", dt, p.stderr.decode("utf-8", "replace").strip().splitlines()[-1:]
        return p.stdout.decode("utf-8", "replace"), dt, ""


def check_task(code, task):
    folder, limit, pts = TASKS[task]
    g = groups(folder)
    verdicts = {}
    for tests in g.values():
        for t in tests:
            path = os.path.join(ROOT, folder, f"{int(t):02d}")
            out, dt, err = run(code, path, limit)
            exp = open(path + ".a", encoding="utf-8").read()
            if out == "TL":
                v = "TL"
            elif out == "RE":
                v = "RE"
            elif norm(out) != norm(exp):
                v = "WA"
            elif dt > limit:
                v = "TL~"  # верно, но дольше лимита (до 3x)
            else:
                v = "OK"
            verdicts[int(t)] = (v, round(dt, 2) if dt else None, err)
    score = score_loose = 0
    gres = {}
    for k, tests in g.items():
        vs = [verdicts[int(t)][0] for t in tests]
        if k == 0:
            gres[0] = vs
            continue
        ok = all(v == "OK" for v in vs)
        ok_loose = all(v in ("OK", "TL~") for v in vs)
        score += pts[k - 1] if ok else 0
        score_loose += pts[k - 1] if ok_loose else 0
        gres[k] = vs
    return score, score_loose, gres, verdicts


def main():
    jobs = []
    for cls in sorted(os.listdir(WORKS)):
        if cls not in CLASS_SET:
            continue
        for st in sorted(os.listdir(os.path.join(WORKS, cls))):
            sdir = os.path.join(WORKS, cls, st)
            if not os.path.isdir(sdir):
                continue
            for i, task in enumerate(SETS[CLASS_SET[cls]]):
                jobs.append((cls, st, LETTERS[i], task, os.path.join(sdir, LETTERS[i] + ".py")))

    def do(job):
        cls, st, L, task, code = job
        if not os.path.exists(code):
            return job, None
        return job, check_task(code, task)

    res = {}
    with ThreadPoolExecutor(8) as ex:
        for (cls, st, L, task, code), r in ex.map(do, jobs):
            e = res.setdefault((cls, st), {"class": cls, "name": st, "set": CLASS_SET[cls], "tasks": {}})
            if r is None:
                e["tasks"][L] = {"task": task, "score": 0, "loose": 0, "note": "нет файла"}
            else:
                s, sl, gres, verd = r
                e["tasks"][L] = {"task": task, "score": s, "loose": sl, "groups": gres,
                                 "errors": sorted({tuple(v[2])[0] for v in verd.values() if v[2]})}
    rows = list(res.values())
    for r in rows:
        r["total"] = sum(t["score"] for t in r["tasks"].values())
        r["total_loose"] = sum(t["loose"] for t in r["tasks"].values())
    json.dump(rows, open(os.path.join(OUT, "results.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, "results.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Комплект", "Класс", "Ученик", "A", "B", "C", "D", "E", "Итого", "Итого без учёта лимита времени"])
        for r in sorted(rows, key=lambda r: (r["set"], -r["total"], r["name"])):
            w.writerow([r["set"], r["class"], r["name"]] + [r["tasks"].get(L, {}).get("score", "") for L in LETTERS]
                       + [r["total"], r["total_loose"]])


if __name__ == "__main__":
    main()
