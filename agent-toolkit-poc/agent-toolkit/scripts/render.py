import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
roles = json.loads((root/'profiles/roles.json').read_text())
for name, role in roles.items():
    desc, body = role['description'], role['body']
    rules = [{'action':'shell','resource':'*','effect':'ask'}, {'action':'subagent','resource':'*','effect':'deny'}]
    if name == 'diagnose': rules.append({'action':'edit','resource':'*','effect':'deny'})
    oc = f'---\ndescription: {desc}\nmode: primary\npermissions: {json.dumps(rules)}\n---\n{body}\n'
    tools = ['read','search','execute'] if name == 'diagnose' else ['read','search','edit','execute']
    cp = f'---\nname: {name}\ndescription: {desc}\ntools: {json.dumps(tools)}\n---\n{body}\n'
    for path, content in [(f'opencode/{name}.md',oc),(f'copilot/{name}.agent.md',cp)]:
        p = root/'.agents/roles'/path
        if '--check' in sys.argv:
            if p.read_text() != content: raise SystemExit(f'Stale generated role: {p}')
        else: p.write_text(content)
