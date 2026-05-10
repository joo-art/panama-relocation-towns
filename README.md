# Panama Relocation Towns

파나마 이민 후보 타운을 장기 비교하기 위한 구조화 데이터 저장소. 마지막 갱신일: **2026-05-10**

## Comparison Table

| Town | Region | Elev. m | Climate | Avg °C | Rain mm | Population | Kay Joo fit avg | Confidence |
|---|---:|---:|---|---:|---:|---:|---:|---|
| [Boca Chica](towns/boca_chica.yaml) | Chiriquí | 5 | Am | 27.0 | 2500 | 1000 | 2.57 | low |
| [Bocas del Toro](towns/bocas_del_toro.yaml) | Bocas del Toro | 5 | Af | 26.5 | 3000 | 8000 | 2.29 | low |
| [Boquete](towns/boquete.yaml) | Chiriquí | 1130 | Cfb | 20.0 | 3000 | 25000 | 3.71 | medium |
| [Cerro Punta](towns/cerro_punta.yaml) | Chiriquí | 1970 | Cfb | 14.5 | 3500 | 7000 | 3.57 | low |
| [Chitré](towns/chitre.yaml) | Herrera | 25 | Aw | 27.5 | 1200 | 50000 | 3.14 | low |
| [Coronado](towns/coronado.yaml) | Panamá Oeste | 20 | Aw | 27.0 | 1500 | 10000 | 3.14 | low |
| [David](towns/david.yaml) | Chiriquí | 30 | Aw | 27.8 | 2600 | 165000 | 3.71 | medium |
| [El Valle de Antón](towns/el_valle_de_anton.yaml) | Coclé | 600 | Am/Cfb transitional | 23.0 | 2500 | 8000 | 3.29 | low |
| [Las Tablas](towns/las_tablas.yaml) | Los Santos | 42 | Aw | 27.4 | 1200 | 10000 | 3.14 | low |
| [Panama City](towns/panama_city.yaml) | Panamá | 2 | Am | 27.0 | 1900 | 1000000 | 3.71 | medium |
| [Pedasí](towns/pedasi.yaml) | Los Santos | 40 | Aw | 27.0 | 1200 | 5000 | 2.86 | low |
| [Penonomé](towns/penonome.yaml) | Coclé | 70 | Aw/Am | 27.0 | 2000 | 90000 | 3.29 | low |
| [Santa Fe (Veraguas)](towns/santa_fe_veraguas.yaml) | Veraguas | 430 | Am | 24.0 | 3000 | 17000 | 3.29 | low |
| [Volcán](towns/volcan.yaml) | Chiriquí | 1370 | Cfb | 16.9 | 4405 | 14000 | 4.0 | medium |

## Rankings

### Kay Joo fit
1. [Volcán](towns/volcan.yaml) — 4.0
2. [Boquete](towns/boquete.yaml) — 3.71
3. [David](towns/david.yaml) — 3.71
4. [Panama City](towns/panama_city.yaml) — 3.71
5. [Cerro Punta](towns/cerro_punta.yaml) — 3.57
6. [El Valle de Antón](towns/el_valle_de_anton.yaml) — 3.29
7. [Penonomé](towns/penonome.yaml) — 3.29
8. [Santa Fe (Veraguas)](towns/santa_fe_veraguas.yaml) — 3.29
9. [Chitré](towns/chitre.yaml) — 3.14
10. [Coronado](towns/coronado.yaml) — 3.14
11. [Las Tablas](towns/las_tablas.yaml) — 3.14
12. [Pedasí](towns/pedasi.yaml) — 2.86
13. [Boca Chica](towns/boca_chica.yaml) — 2.57
14. [Bocas del Toro](towns/bocas_del_toro.yaml) — 2.29

### Elevation
1. [Cerro Punta](towns/cerro_punta.yaml) — 1970
2. [Volcán](towns/volcan.yaml) — 1370
3. [Boquete](towns/boquete.yaml) — 1130
4. [El Valle de Antón](towns/el_valle_de_anton.yaml) — 600
5. [Santa Fe (Veraguas)](towns/santa_fe_veraguas.yaml) — 430
6. [Penonomé](towns/penonome.yaml) — 70
7. [Las Tablas](towns/las_tablas.yaml) — 42
8. [Pedasí](towns/pedasi.yaml) — 40
9. [David](towns/david.yaml) — 30
10. [Chitré](towns/chitre.yaml) — 25
11. [Coronado](towns/coronado.yaml) — 20
12. [Boca Chica](towns/boca_chica.yaml) — 5
13. [Bocas del Toro](towns/bocas_del_toro.yaml) — 5
14. [Panama City](towns/panama_city.yaml) — 2

### Exit options
1. [Coronado](towns/coronado.yaml) — 5
2. [David](towns/david.yaml) — 5
3. [Panama City](towns/panama_city.yaml) — 5
4. [Boquete](towns/boquete.yaml) — 4
5. [El Valle de Antón](towns/el_valle_de_anton.yaml) — 4
6. [Penonomé](towns/penonome.yaml) — 4
7. [Volcán](towns/volcan.yaml) — 4
8. [Boca Chica](towns/boca_chica.yaml) — 3
9. [Cerro Punta](towns/cerro_punta.yaml) — 3
10. [Chitré](towns/chitre.yaml) — 3
11. [Las Tablas](towns/las_tablas.yaml) — 3
12. [Bocas del Toro](towns/bocas_del_toro.yaml) — 2
13. [Pedasí](towns/pedasi.yaml) — 2
14. [Santa Fe (Veraguas)](towns/santa_fe_veraguas.yaml) — 2

## Notes

- 부동산 매물 가격은 변동성이 커서 구체 링크만 별도 관리한다.
- `estimate: true` 값은 현지 확인 전 임시값이다.
- 정보 부족 항목은 `null`로 두고 `fact_check_needed`에 남긴다.