"""Read-only extraction of LGU–DA high-value-crop workbooks.

Produces an audit-ready long table. It does not infer that blanks mean zero or
that crop varieties are additive. Source spreadsheets are never modified.
"""

from collections import Counter, defaultdict
from pathlib import Path
import argparse
import csv
import json
import re
import unicodedata
import openpyxl

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("workbooks", type=Path, help="Folder containing the authorized XLSX snapshots")
parser.add_argument("output", type=Path, help="Controlled output folder")
parser.add_argument("source_ids", type=Path, help="Private JSON mapping years to source identifiers")
args = parser.parse_args()
WORK = args.workbooks
OUT = args.output
SOURCE_IDS = {int(year): value for year, value in json.loads(args.source_ids.read_text()).items()}
if not {2024, 2025} <= SOURCE_IDS.keys():
    parser.error("source_ids must contain 2024 and 2025")
OUT.mkdir(parents=True, exist_ok=True)

SHEETS = {
    2024: ['AKLAN', 'ANTIQUE', 'CAPIZ', 'GUIMARAS', 'ILOILO', 'NEGROS OCCIDENTAL'],
    2025: ['AKLAN_ok', 'ANTIQUE', 'CAPIZ', 'GUIMARAS', 'ILOILO', 'NEGROS OCCIDENTAL'],
    2026: ['AKLAN', 'ANTIQUE', 'CAPIZ', 'GUIMARAS', 'ILOILO', 'NUPAP'],
}
MONTHS = ['JANUARY', 'FEBRUARY', 'MARCH', 'APRIL', 'MAY', 'JUNE', 'JULY',
          'AUGUST', 'SEPTEMBER', 'OCTOBER', 'NOVEMBER', 'DECEMBER']
M2N = {v: i + 1 for i, v in enumerate(MONTHS)}

def plain(value):
    if value is None:
        return ''
    return str(value).strip()

def normalize_place(value):
    s = unicodedata.normalize('NFKD', plain(value)).encode('ascii', 'ignore').decode().casefold()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()

def status(value):
    if value is None or value == '':
        return 'blank', ''
    if isinstance(value, bool):
        return 'text', plain(value)
    if isinstance(value, (int, float)):
        return ('zero' if value == 0 else 'numeric'), value
    if plain(value) in {'-', '–', '—'}:
        return 'dash', ''
    return 'text', plain(value)

def common_group(crop):
    s = crop.upper().strip()
    if s.startswith('CACAO'):
        return 'CACAO', 'provisional_variety_rollup' if '-' in s or 'FORASTERO' in s else 'exact'
    if s.startswith('COFFEE'):
        return 'COFFEE', 'provisional_variety_rollup' if '-' in s else 'exact'
    if s.startswith('MANGO'):
        return 'MANGO', 'provisional_variety_rollup' if '-' in s else 'exact'
    if s.startswith('BANANA'):
        if 'LAKATAN' in s: return 'BANANA LAKATAN', 'spelling_standardized'
        if 'SABA' in s: return 'BANANA SABA', 'spelling_standardized'
        return 'BANANA OTHER', 'not_comparable'
    if s.startswith('OTHERS'):
        return 'UNSPECIFIED OTHER', 'not_comparable'
    return re.sub(r'[^A-Z0-9]+', ' ', s).strip(), 'exact_name_pending_definition'

def crop_headers(year, rows):
    first = next(i for i in range(len(rows)-1)
                 if len(rows[i]) > 3 and plain(rows[i][3]).upper().startswith('CACAO')
                 and len(rows[i+1]) > 3 and 'NUMBER OF FARMERS' in plain(rows[i+1][3]).upper())
    header = rows[first]
    metric_header = rows[first + 1]
    production_offset = 8 if year == 2024 else 12
    found = []
    for j, val in enumerate(header):
        if j < 3 or val is None: continue
        s = plain(val)
        if not s or s.upper() == 'GRAND TOTAL': continue
        if j+production_offset >= len(metric_header): continue
        if 'NUMBER OF FARMERS' not in plain(metric_header[j]).upper(): continue
        if 'VOLUME OF PRODUCTION' not in plain(metric_header[j+production_offset]).upper(): continue
        found.append((j, s))
    return found

FIELDS = [
    'year','province','municipality_source','municipality_key','month','month_number',
    'source_crop','source_crop_column','common_crop_group','mapping_status',
    'production_raw','production_status','production_mt',
    'area_planted_raw','area_planted_status','area_planted_ha',
    'area_harvested_raw','area_harvested_status','area_harvested_ha',
    'farmers_total_raw','farmers_total_status','farmers_total',
    'trees_total_raw','trees_total_status','trees_total',
    'source_spreadsheet_id','source_sheet','source_row',
    'production_cell','area_planted_cell','area_harvested_cell',
]

def metric(row, col):
    value = row[col] if col < len(row) else None
    state, parsed = status(value)
    return plain(value), state, parsed if state in ('numeric','zero') else ''

quality = {'source_ids': SOURCE_IDS, 'years': {}, 'cross_year_places': {},
           'mapping_is_provisional': True,
           'note': 'Audit-ready value extract; not a fitted model or an approved cross-year crop aggregation.'}
place_sets = {}
crop_sets = {}
with (OUT / 'hvc_municipality_month_crop_2024_2025.csv').open('w', newline='', encoding='utf-8') as handle:
    writer = csv.DictWriter(handle, fieldnames=FIELDS)
    writer.writeheader()
    for year in (2024, 2025):
        book = openpyxl.load_workbook(WORK / f'vivien_hvc_{year}.xlsx', read_only=True, data_only=True)
        year_rows = 0
        expected_slots = set()
        provincial_rows = 0
        place_sets[year] = set()
        crop_sets[year] = set()
        states = Counter()
        examples = []
        by_province = {}
        for sheet_name in SHEETS[year]:
            sheet = book[sheet_name]
            province = sheet_name.replace('_ok', '').upper()
            rows = sheet.iter_rows(values_only=True)
            lead = [next(rows) for _ in range(18 if year == 2025 else 10)]
            headers = crop_headers(year, lead)
            provincial_rows += sum(1 for r in lead if len(r)>2 and plain(r[1]).upper()==province and plain(r[2]).upper() in M2N)
            crop_sets[year].update(h for _, h in headers)
            labels = set()
            month_rows = 0
            for row_num, row in enumerate(rows, start=len(lead) + 1):
                if len(row) < 3: continue
                place, month = plain(row[1]), plain(row[2]).upper()
                if month not in M2N or not place: continue
                if place.upper() == province:
                    provincial_rows += 1
                    continue
                labels.add(place)
                place_key = normalize_place(place)
                place_sets[year].add((province, place_key))
                expected_slots.add((province, place_key, month))
                month_rows += 1
                for index, source_crop in headers:
                    # 2024 uses ten-column groups (eleven for unspecified Other),
                    # while 2025 uses fifteen-column crop/variety groups.
                    if year == 2024:
                        positions = {'production': index + 8, 'planted': index + 6,
                                     'harvested': index + 7, 'farmers': index + 2, 'trees': index + 5}
                    else:
                        positions = {'production': index + 12, 'planted': index + 10,
                                     'harvested': index + 11, 'farmers': index + 2, 'trees': index + 6}
                    values = {name: metric(row, col) for name, col in positions.items()}
                    group, map_state = common_group(source_crop)
                    record = {
                        'year': year, 'province': province, 'municipality_source': place,
                        'municipality_key': place_key, 'month': month, 'month_number': M2N[month],
                        'source_crop': source_crop, 'source_crop_column': openpyxl.utils.get_column_letter(index + 1),
                        'common_crop_group': group, 'mapping_status': map_state,
                        'production_raw': values['production'][0], 'production_status': values['production'][1], 'production_mt': values['production'][2],
                        'area_planted_raw': values['planted'][0], 'area_planted_status': values['planted'][1], 'area_planted_ha': values['planted'][2],
                        'area_harvested_raw': values['harvested'][0], 'area_harvested_status': values['harvested'][1], 'area_harvested_ha': values['harvested'][2],
                        'farmers_total_raw': values['farmers'][0], 'farmers_total_status': values['farmers'][1], 'farmers_total': values['farmers'][2],
                        'trees_total_raw': values['trees'][0], 'trees_total_status': values['trees'][1], 'trees_total': values['trees'][2],
                        'source_spreadsheet_id': SOURCE_IDS[year], 'source_sheet': sheet_name, 'source_row': row_num,
                        'production_cell': f'{openpyxl.utils.get_column_letter(positions["production"]+1)}{row_num}',
                        'area_planted_cell': f'{openpyxl.utils.get_column_letter(positions["planted"]+1)}{row_num}',
                        'area_harvested_cell': f'{openpyxl.utils.get_column_letter(positions["harvested"]+1)}{row_num}',
                    }
                    writer.writerow(record)
                    states[('production', values['production'][1])] += 1
                    states[('area_planted', values['planted'][1])] += 1
                    states[('area_harvested', values['harvested'][1])] += 1
                    if values['production'][1] == 'text' and len(examples) < 20:
                        examples.append({'sheet': sheet_name, 'cell': record['production_cell'], 'value': values['production'][0]})
                    year_rows += 1
            by_province[province] = {'municipality_month_rows': month_rows, 'distinct_place_labels': len(labels), 'crop_columns': len(headers)}
        quality['years'][str(year)] = {
            'municipality_month_slots': len(expected_slots),
            'provincial_month_rows_excluded': provincial_rows,
            'long_rows': year_rows,
            'crop_column_count_by_province': by_province,
            'production_status_counts': {k[1]: v for k,v in states.items() if k[0]=='production'},
            'area_planted_status_counts': {k[1]: v for k,v in states.items() if k[0]=='area_planted'},
            'area_harvested_status_counts': {k[1]: v for k,v in states.items() if k[0]=='area_harvested'},
            'production_text_examples': examples,
        }
        book.close()

quality['cross_year_places'] = {
    '2024_count': len(place_sets[2024]), '2025_count': len(place_sets[2025]),
    'exact_normalized_overlap': len(place_sets[2024] & place_sets[2025]),
    '2024_only': sorted([f'{p}:{n}' for p,n in place_sets[2024] - place_sets[2025]]),
    '2025_only': sorted([f'{p}:{n}' for p,n in place_sets[2025] - place_sets[2024]]),
}
quality['crop_headers'] = {str(y): sorted(crop_sets[y]) for y in (2024,2025)}
quality['historical_long_rows'] = sum(quality['years'][str(y)]['long_rows'] for y in (2024,2025))
slot_stats = defaultdict(lambda: {'named_crop_cells':0,'production_numeric_cells':0,'production_positive_cells':0,'production_zero_cells':0,'production_text_cells':0})
crop_stats = defaultdict(lambda: Counter())
measure_issues = Counter()
with (OUT / 'hvc_municipality_month_crop_2024_2025.csv').open(newline='',encoding='utf-8') as handle:
    for r in csv.DictReader(handle):
        key=(r['year'],r['province'],r['municipality_source'],r['month'])
        s=slot_stats[key];s['named_crop_cells']+=1
        p=r['production_status']; crop_stats[(r['year'],r['source_crop'])][p]+=1
        if p in ('numeric','zero'):
            s['production_numeric_cells']+=1
            if p=='zero':s['production_zero_cells']+=1
            if r['production_mt'] and float(r['production_mt'])>0:s['production_positive_cells']+=1
            if r['production_mt'] and float(r['production_mt'])<0:measure_issues[('negative_production',r['year'])]+=1
        if p=='text':s['production_text_cells']+=1
        for measure in ('area_planted','area_harvested','farmers_total','trees_total'):
            v=r[measure+'_raw']
            if v.startswith('#'):measure_issues[(measure+'_formula_error',r['year'])]+=1

with (OUT/'hvc_municipality_month_index_2024_2025.csv').open('w',newline='',encoding='utf-8') as handle:
    fields=['year','province','municipality_source','month']+list(next(iter(slot_stats.values())).keys())
    writer=csv.DictWriter(handle,fieldnames=fields);writer.writeheader()
    for key,s in sorted(slot_stats.items()):writer.writerow(dict(zip(fields[:4],key))|s)
with (OUT/'hvc_crop_coverage_2024_2025.csv').open('w',newline='',encoding='utf-8') as handle:
    fields=['year','source_crop','blank','numeric','zero','text','dash']
    writer=csv.DictWriter(handle,fieldnames=fields);writer.writeheader()
    for (year,crop),counts in sorted(crop_stats.items()):
        writer.writerow({'year':year,'source_crop':crop,**{k:counts[k] for k in fields[2:]}})
quality['index_rows']=len(slot_stats)
quality['unexpected_crop_count_slots']=sum(1 for k,s in slot_stats.items() if s['named_crop_cells'] != (22 if k[0]=='2024' else 40))
quality['slot_coverage_distribution']={str(y):{
    'no_numeric_production':sum(1 for k,s in slot_stats.items() if k[0]==str(y) and s['production_numeric_cells']==0),
    'any_numeric_production':sum(1 for k,s in slot_stats.items() if k[0]==str(y) and s['production_numeric_cells']>0),
    'any_positive_production':sum(1 for k,s in slot_stats.items() if k[0]==str(y) and s['production_positive_cells']>0),
} for y in (2024,2025)}
quality['measure_issues']={f'{k[0]}_{k[1]}':v for k,v in measure_issues.items()}
with (OUT / 'data_quality.json').open('w', encoding='utf-8') as h:
    json.dump(quality, h, indent=2, ensure_ascii=False)
print(json.dumps({k:quality[k] for k in ('historical_long_rows','cross_year_places')}, indent=2))
print('year summaries', {y:{k:v for k,v in quality['years'][str(y)].items() if k in ('municipality_month_slots','provincial_month_rows_excluded','long_rows','production_status_counts')} for y in (2024,2025)})
