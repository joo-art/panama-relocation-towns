#!/usr/bin/env python3
from pathlib import Path
import yaml, statistics, datetime
ROOT = Path(__file__).resolve().parents[1]

def score_avg(t):
    vals=[]
    for v in t.get('kay_joo_fit',{}).values():
        s = v.get('score') if isinstance(v,dict) else None
        if isinstance(s,(int,float)): vals.append(s)
    return round(sum(vals)/len(vals),2) if vals else None

def val(x):
    return x.get('value') if isinstance(x,dict) else x

towns=[]
for p in sorted((ROOT/'towns').glob('*.yaml')):
    with p.open(encoding='utf-8') as f:
        t=yaml.safe_load(f)
    t['_file']=p.name
    t['_avg']=score_avg(t)
    towns.append(t)

last=max(t.get('metadata',{}).get('last_updated','') for t in towns) if towns else ''
lines=[]
lines.append('# Panama Relocation Towns')
lines.append('')
lines.append(f'파나마 이민 후보 타운을 장기 비교하기 위한 구조화 데이터 저장소. 마지막 갱신일: **{last}**')
lines.append('')
lines.append('## Comparison Table')
lines.append('')
lines.append('| Town | Region | Elev. m | Climate | Avg °C | Rain mm | Population | Kay Joo fit avg | Confidence |')
lines.append('|---|---:|---:|---|---:|---:|---:|---:|---|')
for t in towns:
    clim=t.get('climate',{})
    lines.append(f"| [{t['name']}](towns/{t['_file']}) | {t.get('region')} | {val(t.get('elevation_m'))} | {val(clim.get('climate_type'))} | {clim.get('temp_range_celsius',{}).get('annual_avg')} | {val(clim.get('annual_rainfall_mm'))} | {val(t.get('population'))} | {t['_avg']} | {t.get('metadata',{}).get('confidence_level')} |")
lines.append('')
lines.append('## Rankings')
lines.append('')
for title,keyfn in [('Kay Joo fit', lambda t: t['_avg'] or -1), ('Elevation', lambda t: val(t.get('elevation_m')) or -1), ('Exit options', lambda t: t.get('kay_joo_fit',{}).get('exit_options',{}).get('score') or -1)]:
    lines.append(f'### {title}')
    for i,t in enumerate(sorted(towns,key=keyfn,reverse=True),1):
        lines.append(f"{i}. [{t['name']}](towns/{t['_file']}) — {keyfn(t)}")
    lines.append('')
lines.append('## Notes')
lines.append('')
lines.append('- 부동산 매물 가격은 변동성이 커서 구체 링크만 별도 관리한다.')
lines.append('- `estimate: true` 값은 현지 확인 전 임시값이다.')
lines.append('- 정보 부족 항목은 `null`로 두고 `fact_check_needed`에 남긴다.')
(ROOT/'README.md').write_text('\n'.join(lines), encoding='utf-8')
