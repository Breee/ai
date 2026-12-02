"""UTF-8 byte budgets are deterministic proxies, not tokenizer measurements."""
from pathlib import Path
r=Path(__file__).resolve().parents[1]/'.agents'
shared=(r/'AGENTS.md').stat().st_size
skills=list((r/'skills').glob('*/SKILL.md'))
assert len(skills)==7
assert shared<=600
for p in skills: assert p.stat().st_size<=650,p
for p in (r/'roles').glob('*/*.md'): assert p.stat().st_size<=750,p
print(f'Shared instructions: {shared} bytes; skill bodies total: {sum(p.stat().st_size for p in skills)} bytes (loaded on demand).')
