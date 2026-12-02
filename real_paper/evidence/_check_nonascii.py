raw = open('evidence/diary_raw_backup.bin', 'rb').read()
lines = raw.split(b'\n')
for i, ln in enumerate(lines[:38], start=1):
    na = [hex(b) for b in ln if b > 127]
    if na:
        print(i, 'non-ascii:', na)
print('line2 non-ascii:', [hex(b) for b in lines[1] if b > 127])
