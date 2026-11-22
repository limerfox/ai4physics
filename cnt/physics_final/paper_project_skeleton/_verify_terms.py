"""Временная проверка ONTOLOGY.yaml и GLOSSARY.md. Удаляется после прогона."""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
bad = []

# --- 1. ONTOLOGY.yaml ---
ont = yaml.safe_load((ROOT / "ONTOLOGY.yaml").read_text(encoding="utf-8"))
for key in ("classes", "relations", "rules", "thesaurus"):
    if key not in ont:
        bad.append(f"ONTOLOGY: нет раздела {key}")
classes = set(ont["classes"])
for name, body in ont["classes"].items():
    parent = body.get("подкласс")
    if parent and parent not in classes:
        bad.append(f"ONTOLOGY: подкласс {name} ссылается на неизвестный {parent}")
    if not body.get("описание"):
        bad.append(f"ONTOLOGY: у класса {name} нет описания")
for rel, spec in ont["relations"].items():
    for side in ("domain", "range"):
        vals = spec[side] if isinstance(spec[side], list) else [spec[side]]
        for v in vals:
            if v not in classes:
                bad.append(f"ONTOLOGY: отношение {rel} ссылается на неизвестный класс {v}")
n_rules = len(ont["rules"])
if not 3 <= n_rules <= 5:
    bad.append(f"ONTOLOGY: правил {n_rules}, нужно 3-5")
print(f"ONTOLOGY: классов {len(classes)}, отношений {len(ont['relations'])}, "
      f"правил {n_rules}, терминов {len(ont['thesaurus'])}, вопросов {len(ont.get('вопросы', []))}")

# --- 2. GLOSSARY.md: код-идентификаторы существуют в проекте ---
gloss = (ROOT / "GLOSSARY.md").read_text(encoding="utf-8")
if re.search(r"<[А-Яа-яЁё][^>]*>", gloss):
    bad.append("GLOSSARY: остались заполнители в угловых скобках")

corpus = " ".join(p for p in ("AGENTS.md", "research/problem.md", "research/Defs.lean", "research/Targets.lean",
                              "WRITING.md", "checks/check_paper.py", "paper/paper.tex", "lit/lit.md"))
for p in ("AGENTS.md", "research/problem.md", "research/Defs.lean", "research/Targets.lean",
          "WRITING.md", "checks/check_paper.py", "paper/paper.tex", "lit/lit.md"):
    f = ROOT / p
    if f.is_file():
        corpus += f.read_text(encoding="utf-8", errors="replace")

tokens = set()
for line in gloss.splitlines():
    if not line.startswith("|"):
        continue
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) < 4:
        continue
    tokens |= set(re.findall(r"`([^`]+)`", cells[3]))

missing = sorted(t for t in tokens if t not in corpus)
for t in missing:
    bad.append(f"GLOSSARY: идентификатор `{t}` не найден в файлах проекта")
print(f"GLOSSARY: проверено код-идентификаторов {len(tokens)}, не найдено {len(missing)}")

# --- 3. символы в первом столбце: нет повторов с разным смыслом без пометки ---
syms = []
for line in gloss.splitlines():
    if not line.startswith("|"):
        continue
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) < 4 or cells[0] in ("Обозначение", "---"):
        continue
    syms.append((cells[0], "конфликт" in line))
dups = {s for s, marked in syms if sum(1 for t, _ in syms if t == s) > 1
        and not all(m for t, m in syms if t == s)}
if dups:
    bad.append(f"GLOSSARY: символ в двух строках без пометки конфликта: {sorted(dups)}")
print(f"GLOSSARY: строк-обозначений {len(syms)}, повторов без пометки {len(dups)}")

print()
if bad:
    for b in bad:
        print("НЕТ ", b)
    sys.exit(1)
print("всё сходится")
