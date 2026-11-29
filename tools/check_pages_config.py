"""Checks .pages.yml against the _data files: every key in every data file
must have a field (so editor saves never drop data), and every value must pass
its field's rules. Run from the repo root: python3 tools/check_pages_config.py"""
import yaml, re, sys
cfg = yaml.safe_load(open('.pages.yml')); comps = cfg.get('components', {}); problems = []
def resolve(f):
    while 'component' in f:                      # components can use components
        base = dict(comps[f['component']]); base.update({k: v for k, v in f.items() if k != 'component'}); f = base
    return f
def check(d, fields, path):
    fm = {}
    for f in fields:
        f = resolve(f)
        if 'name' not in f: problems.append(f'{path}: field without a name'); continue
        fm[f['name']] = f
    if not isinstance(d, dict): problems.append(f'{path}: expected an object'); return
    for k, v in d.items():
        if k not in fm: problems.append(f'{path}.{k}: NOT IN CONFIG'); continue
        f = fm[k]; t = f.get('type')
        if t == 'object':
            items = v if f.get('list') else [v]
            if f.get('list') and not isinstance(v, list): problems.append(f'{path}.{k}: config says list'); continue
            for i, it in enumerate(items): check(it, f['fields'], f'{path}.{k}[{i}]')
        elif t == 'select' and v not in f['options']['values']: problems.append(f'{path}.{k}: {v!r} not an option')
        elif t == 'boolean' and not isinstance(v, bool): problems.append(f'{path}.{k}: not true/false')
        elif f.get('pattern') and v not in (None, '') and not re.match(f['pattern']['regex'], str(v)): problems.append(f'{path}.{k}: {v!r} fails pattern')
for c in cfg['content']:
    check(yaml.safe_load(open(c['path'])), c['fields'], c['name'])
print('\n'.join(problems) or 'ALL KEYS COVERED, ALL VALUES VALID')
sys.exit(1 if problems else 0)
