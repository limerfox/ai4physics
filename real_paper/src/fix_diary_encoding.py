"""Round 3: re-encode diary.md to valid UTF-8 without losing any record.

Rules:
  * every line is decoded as UTF-8 if possible, otherwise as cp1251;
  * the decoded text is written back as UTF-8, line structure preserved;
  * the raw bytes are saved to evidence/diary_raw_backup.bin first;
  * no line is dropped, no line content is edited.
"""
import hashlib
import pathlib

src = pathlib.Path('diary.md')
raw = src.read_bytes()
pathlib.Path('evidence').mkdir(exist_ok=True)
pathlib.Path('evidence/diary_raw_backup.bin').write_bytes(raw)
print('backup sha256:', hashlib.sha256(raw).hexdigest())

lines = raw.split(b'\n')
out, stats = [], {'utf8': 0, 'cp1251': 0}
for ln in lines:
    try:
        s = ln.decode('utf-8')
        stats['utf8'] += 1
    except UnicodeDecodeError:
        s = ln.decode('cp1251')
        stats['cp1251'] += 1
    out.append(s)

text = '\n'.join(out)
src.write_text(text, encoding='utf-8', newline='')

# --- verification ---
back = src.read_bytes()
back.decode('utf-8')                      # raises if still broken
back_lines = back.split(b'\n')
print('lines before/after:', len(lines), len(back_lines))
print('decoded as:', stats)
print('utf-8 valid: True')
print('bytes before/after:', len(raw), len(back))
print('non-ascii bytes now:', sum(1 for b in back if b > 127))
