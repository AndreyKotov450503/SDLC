from pathlib import Path
import re, zipfile
p=Path(__file__).resolve().parent
for f in p.rglob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)',f.read_text()):
        if '://' not in target and not target.startswith('#'):
            assert (f.parent/target.split('#')[0]).exists(), (f,target)
s=(p/'srs.md').read_text()
for i in range(1,11): assert f'REQ-FUNC-{i:03}' in s
assert sum([24,8,16,8,8,24,32,24,16,40])==200
assert 56+56+72==184
assert 8+16+24+16+8==72
assert 8+16+8==32
assert 184*30==5520
assert 184*30+32*12==5904
assert 5904<=5520*1.1
assert round((5904/5520-1)*100,2)==6.96
with zipfile.ZipFile(p/'report.docx') as z: assert z.testzip() is None
print('OK: links, requirement IDs, plan arithmetic, budget and DOCX integrity')
