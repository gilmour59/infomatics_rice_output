#!/usr/bin/env python3
"""Rebuild municipality-month rice panels from the 22 extracted source CSVs.

Input: source_extracts/planting_YYYY.csv and harvest_YYYY.csv, 2016-2026.
Output: rice_municipality_month_2016_2025.csv,
        rice_municipality_month_2026_separate.csv, data_quality.json.
Blank source values stay blank; no imputation or zero filling is performed.
"""
import argparse
import csv
import json
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

MONTHS = "January February March April May June July August September October November December".split()
MEASURES = ("planted_area_ha", "physical_area_ha", "harvested_area_ha",
            "production_mt", "reported_yield_mt_ha")
FIELDS = ("year", "month", "month_number", "province", "municipality", "geocode",
          *MEASURES, "calculated_yield_mt_ha", "yield_difference_mt_ha",
          "planting_source_workbook_id", "planting_source_sheet", "planting_source_row",
          "harvest_source_workbook_id", "harvest_source_sheet", "harvest_source_row")


def decimal(value):
    if value is None or str(value).strip() == "":
        return None
    try:
        return Decimal(str(value).strip())
    except InvalidOperation:
        return None


def source_rows(source, kind, year):
    path = source / f"{kind}_{year}.csv"
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def build(source, output):
    quality = {"source_files": 22, "years": {}, "issues": Counter(),
               "yield_mismatch_examples": [], "name_conflict_examples": [],
               "area_exceedance_examples": []}
    names = defaultdict(set)
    outputs = {2026: [], "historical": []}
    for year in range(2016, 2027):
        planting, harvest = source_rows(source, "planting", year), source_rows(source, "harvest", year)
        p = {(r["month"], r["geocode"]): r for r in planting}
        h = {(r["month"], r["geocode"]): r for r in harvest}
        if len(p) != len(planting) or len(h) != len(harvest):
            raise ValueError(f"Duplicate municipality-month key in {year}")
        if set(p) != set(h):
            raise ValueError(f"Planting and harvest municipality-month keys differ in {year}")
        if len(p) != 1212:
            raise ValueError(f"Unexpected municipality-month coverage in {year}: {len(p)}")
        stats = Counter()
        for month, geo in sorted(p, key=lambda k: (MONTHS.index(k[0]), k[1])):
            a, b = p[(month, geo)], h[(month, geo)]
            for name in ("province", "municipality"):
                if a[name].strip().casefold() != b[name].strip().casefold():
                    stats[f"{name}_source_mismatch"] += 1
                    if len(quality["name_conflict_examples"]) < 20:
                        quality["name_conflict_examples"].append(
                            {"year": year, "month": month, "geocode": geo,
                             "planting": a[name], "harvest": b[name], "field": name})
            names[geo].add((a["province"].strip(), a["municipality"].strip()))
            row = {
                "year": str(year), "month": month, "month_number": str(MONTHS.index(month) + 1),
                "province": a["province"], "municipality": a["municipality"], "geocode": geo,
                "planted_area_ha": a["planted_area_ha"],
                "physical_area_ha": a["physical_area_ha"],
                "harvested_area_ha": b["harvested_area_ha"],
                "production_mt": b["production_mt"],
                "reported_yield_mt_ha": b["reported_yield_mt_ha"],
                "planting_source_workbook_id": a["source_workbook_id"],
                "planting_source_sheet": a["source_sheet"],
                "planting_source_row": a["source_row"],
                "harvest_source_workbook_id": b["source_workbook_id"],
                "harvest_source_sheet": b["source_sheet"],
                "harvest_source_row": b["source_row"],
            }
            vals = {key: decimal(row[key]) for key in MEASURES}
            for key, val in vals.items():
                if val is None:
                    stats[f"{key}_missing"] += 1
                elif val < 0:
                    stats[f"{key}_negative"] += 1
            planted, physical = vals["planted_area_ha"], vals["physical_area_ha"]
            if planted is not None and physical is not None and planted > physical + Decimal("0.01"):
                stats["planted_exceeds_physical"] += 1
                if len(quality["area_exceedance_examples"]) < 20:
                    quality["area_exceedance_examples"].append(
                        {"year": year, "month": month, "geocode": geo,
                         "planted": str(planted), "physical": str(physical)})
            area, prod, reported = (vals["harvested_area_ha"], vals["production_mt"],
                                    vals["reported_yield_mt_ha"])
            if (area is None) != (prod is None):
                stats["area_production_missingness_conflict"] += 1
            if area is not None and prod is not None:
                if area == 0 and prod != 0:
                    stats["production_with_zero_area"] += 1
                if area > 0:
                    calculated = prod / area
                    row["calculated_yield_mt_ha"] = str(calculated.quantize(Decimal("0.000001")))
                    if reported is not None:
                        diff = abs(calculated - reported)
                        row["yield_difference_mt_ha"] = str(diff.quantize(Decimal("0.000001")))
                        if diff > Decimal("0.02"):
                            stats["yield_mismatch_gt_0_02"] += 1
                            if len(quality["yield_mismatch_examples"]) < 20:
                                quality["yield_mismatch_examples"].append(
                                    {"year": year, "month": month, "geocode": geo,
                                     "reported": str(reported), "calculated": str(calculated),
                                     "difference": str(diff)})
                elif reported not in (None, Decimal("0")):
                    stats["yield_with_zero_area"] += 1
            row.setdefault("calculated_yield_mt_ha", "")
            row.setdefault("yield_difference_mt_ha", "")
            outputs[2026 if year == 2026 else "historical"].append(row)
            stats["rows"] += 1
        quality["years"][str(year)] = dict(stats)
        quality["issues"].update({k: v for k, v in stats.items() if k != "rows"})
    quality["geocodes"] = len(names)
    quality["geocodes_with_name_variants"] = sum(len(v) > 1 for v in names.values())
    quality["name_variant_examples"] = [
        {"geocode": geo, "names": sorted([list(x) for x in variants])}
        for geo, variants in names.items() if len(variants) > 1
    ][:20]
    quality["issues"] = dict(quality["issues"])
    for key, filename in (("historical", "rice_municipality_month_2016_2025.csv"),
                          (2026, "rice_municipality_month_2026_separate.csv")):
        with (output / filename).open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(outputs[key])
    (output / "data_quality.json").write_text(json.dumps(quality, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"historical_rows": len(outputs["historical"]),
                      "separate_2026_rows": len(outputs[2026]),
                      "geocodes": quality["geocodes"], "issues": quality["issues"]}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Authorized source extracts folder")
    parser.add_argument("output", type=Path, help="Controlled output folder")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    build(args.source, args.output)
