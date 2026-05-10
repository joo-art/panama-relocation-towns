#!/usr/bin/env python3
from pathlib import Path
import yaml, sys
ROOT = Path(__file__).resolve().parents[1]
SCHEMA = yaml.safe_load((ROOT/'schema'/'town_schema.yaml').read_text(encoding='utf-8'))
required = SCHEMA['required_top_level']
errors=[]
for p in sorted((ROOT/'towns').glob('*.yaml')):
    t=yaml.safe_load(p.read_text(encoding='utf-8'))
    for k in required:
        if k not in t:
            errors.append(f'{p.name}: missing {k}')
    meta=t.get('metadata',{})
    if not meta.get('sources'):
        errors.append(f'{p.name}: metadata.sources empty')
    if meta.get('confidence_level') not in ('high','medium','low'):
        errors.append(f'{p.name}: confidence_level must be high/medium/low')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
print('OK: schema validation passed')
