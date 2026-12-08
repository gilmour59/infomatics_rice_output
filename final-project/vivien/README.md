# Vivien — high-value crops

- `build_vivien_crop_panel.py` extracts the 2024–2025 municipality-month-crop panel and coverage summaries.
- `audit_vivien_formulas.py` scans the visible tabs of the 2024–2026 workbook snapshots for formula patterns and recorded errors.

Use Python 3.12 and install `requirements.txt` in a virtual environment. Place authorized workbook snapshots in a folder outside the repo as `vivien_hvc_2024.xlsx`, `vivien_hvc_2025.xlsx`, and `vivien_hvc_2026.xlsx`. For extraction, provide a private JSON object mapping year strings to the authorized workbook identifiers. The historical extract needs 2024 and 2025. Include 2026 if the provenance report should also identify it.

```sh
python build_vivien_crop_panel.py /authorized/workbooks /authorized/hvc/extract /authorized/source_ids.json
python audit_vivien_formulas.py /authorized/workbooks /authorized/hvc/audit
```

These scripts prepare and audit data. The final mining analysis is pending. Keep input workbooks, source identifiers, and generated files in approved coursework storage.
