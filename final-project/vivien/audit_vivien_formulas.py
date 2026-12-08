"""Read-only formula and displayed-error inventory for Vivien's crop workbooks."""

from collections import Counter
from pathlib import Path
import argparse
import json
import re
import openpyxl

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("workbooks", type=Path, help="Folder containing the authorized XLSX snapshots")
parser.add_argument("output", type=Path, help="Controlled output folder")
args = parser.parse_args()
OUT = args.output
OUT.mkdir(parents=True, exist_ok=True)
report={}
patterns={
    'external_import':re.compile(r'IMPORTRANGE|https?://|\[[^\]]+\.xlsx?\]',re.I),
    'broken_ref_literal':re.compile(r'#REF!',re.I),
    'cross_sheet_reference':re.compile(r"(?<!#)\b(?:'[^']+'|[A-Za-z_][A-Za-z0-9_. ]*)!"),
}
for year in (2024,2025,2026):
    path=args.workbooks/f'vivien_hvc_{year}.xlsx'
    book=openpyxl.load_workbook(path,read_only=True,data_only=False)
    info={'source_file':path.name,'visible_sheets':[],'hidden_sheets':[],
          'formula_count':0,'cached_error_count':0,'formula_function_counts':{},
          'pattern_counts':{},'formula_samples':[],'broken_reference_cells':[],
          'error_samples':[],'sheets':{}}
    functions=Counter(); pats=Counter()
    for sheet in book:
        if sheet.sheet_state!='visible':
            info['hidden_sheets'].append(sheet.title);continue
        info['visible_sheets'].append(sheet.title)
        local={'formulas':0,'formula_patterns':{},'literal_error_cells':0}
        for row in sheet.iter_rows():
            for cell in row:
                if cell.data_type=='f':
                    formula=str(cell.value)
                    local['formulas']+=1;info['formula_count']+=1
                    m=re.match(r'^=\s*([A-Z][A-Z0-9_.]*)\s*\(',formula,re.I)
                    functions[(m.group(1).upper() if m else 'OTHER')]+=1
                    for name,regex in patterns.items():
                        if regex.search(formula):
                            pats[name]+=1;local['formula_patterns'][name]=local['formula_patterns'].get(name,0)+1
                            if name=='broken_ref_literal':
                                info['broken_reference_cells'].append({'sheet':sheet.title,'cell':cell.coordinate,'formula':formula[:500]})
                            if len(info['formula_samples'])<30:
                                info['formula_samples'].append({'sheet':sheet.title,'cell':cell.coordinate,'pattern':name,'formula':formula[:220]})
                elif cell.data_type=='e':
                    local['literal_error_cells']+=1
                    if len(info['error_samples'])<30:info['error_samples'].append({'sheet':sheet.title,'cell':cell.coordinate,'value':str(cell.value)})
        info['sheets'][sheet.title]=local
        print(year,sheet.title,'formulas',local['formulas'],flush=True)
    book.close()
    # Cached error values are read separately. The formula workbook does not
    # expose cached results on formula cells through openpyxl.
    cache=openpyxl.load_workbook(path,read_only=True,data_only=True)
    for sheet in cache:
        if sheet.sheet_state!='visible':continue
        n=0
        for row in sheet.iter_rows():
            for cell in row:
                if cell.data_type=='e' or (isinstance(cell.value,str) and cell.value.strip() in {'#REF!','#DIV/0!','#VALUE!','#NAME?','#N/A','#NUM!','#NULL!','#SPILL!','#CALC!'}):
                    n+=1;info['cached_error_count']+=1
                    if len(info['error_samples'])<30:info['error_samples'].append({'sheet':sheet.title,'cell':cell.coordinate,'value':str(cell.value)})
        info['sheets'][sheet.title]['cached_error_cells']=n
    cache.close()
    info['formula_function_counts']=dict(functions.most_common())
    info['pattern_counts']=dict(pats)
    report[str(year)]=info
with (OUT/'formula_audit.json').open('w',encoding='utf-8') as h:json.dump(report,h,indent=2,ensure_ascii=False)
print(json.dumps({y:{'formulas':v['formula_count'],'cached_errors':v['cached_error_count'],'patterns':v['pattern_counts'],'hidden':v['hidden_sheets']} for y,v in report.items()},indent=2))
