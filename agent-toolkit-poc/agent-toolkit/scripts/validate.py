import pathlib, tomllib, re
root = pathlib.Path(__file__).resolve().parents[1]
a = root / '.agents'
c = tomllib.loads((a/'agentsync.toml').read_text())
assert not c['mcp']['enabled']
seen = set()
for agent in c['agents'].values():
    for t in agent['targets'].values():
        assert (a/t['source']).exists(), t
        assert t['destination'] not in seen, t
        seen.add(t['destination'])
for f in (a/'skills').glob('*/SKILL.md'):
    s = f.read_text(); assert s.startswith('---\nname: '+f.parent.name+'\n'); assert len(s.split()) < 220, f
print('Static checks passed; native harness validation still required.')
