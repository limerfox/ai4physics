raw = open('evidence/diary_raw_backup.bin', 'rb').read()
lines = raw.split(b'\n')
st = {'utf8': 0, 'cp1251': 0}
cp = []
out = []
for i, ln in enumerate(lines):
    try:
        s = ln.decode('utf-8')
        st['utf8'] += 1
    except UnicodeDecodeError:
        s = ln.decode('cp1251')
        st['cp1251'] += 1
        cp.append(i + 1)
    out.append(s)
t = '\n'.join(out)
b = t.encode('utf-8')
print('lines before/after:', len(lines), len(b.split(b'\n')))
print('stats:', st)
print('cp1251 lines:', cp)
print('bytes before/after:', len(raw), len(b))
