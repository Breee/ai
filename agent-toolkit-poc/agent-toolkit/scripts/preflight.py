import pathlib, tomllib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
def safe(root, rel):
    p=pathlib.Path(rel)
    if p.is_absolute() or '..' in p.parts or not p.parts: raise ValueError(f'Unsafe path: {rel}')
    return root/p
def check(root):
    root=root.resolve(); a=root/'.agents'
    if a.is_symlink(): raise ValueError('Symlink source root')
    if (a/'agentsync.toml').is_symlink(): raise ValueError('Symlink config')
    config=tomllib.loads((a/'agentsync.toml').read_text())
    seen=set()
    for agent in config['agents'].values():
        for t in agent['targets'].values():
            src=safe(a,t['source']); dst=safe(root,t['destination'])
            if not src.exists() or any(p.is_symlink() for p in [src,*src.parents] if p.is_relative_to(a)): raise ValueError(f'Unsafe source: {src}')
            if t['type']=='symlink-contents':
                if not src.is_dir() or dst.is_symlink() or (dst.exists() and not dst.is_dir()): raise ValueError(f'Unsafe container: {dst}')
                pairs=[(p,dst/p.name) for p in src.iterdir()]
            elif t['type']=='symlink': pairs=[(src,dst)]
            else: raise ValueError('Unknown target type')
            for source,dest in pairs:
                if source.is_symlink() or (source.is_dir() and any(p.is_symlink() for p in source.rglob('*'))): raise ValueError(f'Symlink source: {source}')
                if dest.is_relative_to(a) or any(dest == old or dest.is_relative_to(old) or old.is_relative_to(dest) for old in seen): raise ValueError(f'Overlapping target: {dest}')
                seen.add(dest)
                for parent in dest.parents:
                    if parent==root: break
                    if parent.is_symlink() or (parent.exists() and not parent.is_dir()): raise ValueError(f'Unsafe parent: {parent}')
                if dest.exists() or dest.is_symlink():
                    if not dest.is_symlink() or dest.resolve()!=source.resolve(): raise ValueError(f'Existing configuration: {dest}')
    for rel in ('.github/copilot-instructions.md','.opencode/skills'):
        p=root/rel
        if p.exists() or p.is_symlink(): raise ValueError(f'Existing {rel}: review duplicates manually')
if __name__=='__main__':
    try: check(ROOT)
    except ValueError as e: sys.exit(str(e))
    print('Preflight passed')
