"""Reproduce aggregate results and controlled rice review files from the historical panel."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.metrics.pairwise import euclidean_distances
from sklearn.preprocessing import RobustScaler, StandardScaler

MEASURES = ["planted_area_ha", "harvested_area_ha", "production_mt"]
YIELD = "reported_yield_mt_ha"
GATE = .50
SEED = 525


def profiles(yearly, years, coverage=GATE):
    # Repeated years in a bootstrap must retain their multiplicity.
    parts = pd.concat([yearly.xs(y, level="year") for y in years])
    by = parts.groupby(level=["geocode", "half"])
    counts = by[[f"{m}_n" for m in MEASURES]].sum()
    eligible = counts.min(axis=1).groupby(level=0).min() >= coverage * 6 * len(years)
    sums = by[MEASURES + [YIELD]].sum(min_count=1)
    n = by[[f"{m}_n" for m in MEASURES + [YIELD]]].sum()
    means = sums.div(n.set_axis(sums.columns, axis=1).replace(0, np.nan))
    first, second = (means.xs(i, level="half") for i in [1, 2])
    features = {}
    for m in MEASURES:
        features[f"{m}_scale"] = np.log1p((first[m] + second[m]) / 2)
        features[f"{m}_contrast"] = np.log1p(second[m]) - np.log1p(first[m])
    features["yield_mean"] = (first[YIELD] + second[YIELD]) / 2
    features = pd.DataFrame(features)
    raw_production = (first.production_mt + second.production_mt) / 2
    return features.loc[eligible[eligible].index], raw_production, means, counts


def train(method, k, x, production):
    if method == "Quartile":
        cuts = np.quantile(production, [.25, .5, .75])
        labels = np.searchsorted(cuts, production, side="right")
        return labels, lambda _, p: np.searchsorted(cuts, p, side="right")
    if method == "K-means":
        model = KMeans(n_clusters=k, n_init=30, random_state=SEED).fit(x)
        return model.labels_, lambda z, _: model.predict(z)
    linkage = {"Ward": "ward", "Average": "average"}[method]
    model = AgglomerativeClustering(n_clusters=k, linkage=linkage).fit(x)
    centers = np.vstack([x[model.labels_ == j].mean(axis=0) for j in range(k)])
    return model.labels_, lambda z, _: euclidean_distances(z, centers).argmin(axis=1)


def silhouette(x, labels):
    return silhouette_score(x, labels) if 1 < np.unique(labels).size < len(labels) else np.nan


def yearly_stats(data):
    fields = MEASURES + [YIELD]
    g = data.groupby(["year", "geocode", "half"])[fields]
    return g.sum(min_count=1).join(g.count().add_suffix("_n"))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("panel", type=Path)
    p.add_argument("--public", type=Path, required=True)
    p.add_argument("--controlled", type=Path, required=True)
    args = p.parse_args()
    for location in [args.public, args.controlled]:
        location.mkdir(parents=True, exist_ok=True)
    d = pd.read_csv(args.panel, dtype={"geocode": str})
    assert len(d) == 12120 and d.geocode.nunique() == 101
    assert not d.duplicated(["geocode", "year", "month_number"]).any()
    assert set(d.year) == set(range(2016, 2026)) and set(d.month_number) == set(range(1, 13))
    assert d.groupby("geocode").size().eq(120).all()
    assert d[MEASURES + [YIELD]].min().ge(0).all()
    d["half"] = np.where(d.month_number <= 6, 1, 2)
    flags = d.planted_area_ha.gt(d.physical_area_ha)
    district = d.drop_duplicates("geocode").set_index("geocode")[["province","municipality"]]
    d.loc[flags, ["year","month","province","municipality","geocode","planted_area_ha",
                  "physical_area_ha","planting_source_workbook_id","planting_source_sheet",
                  "planting_source_row"]].to_csv(args.controlled / "area_review_queue.csv", index=False)
    y = yearly_stats(d)
    early, late = list(range(2016, 2024)), [2024, 2025]
    original, prod, means, counts = profiles(y, early)
    future, future_prod, _, _ = profiles(y, late)
    both = original.index.intersection(future.index)
    compact = list(original.columns[:-1])
    # Bootstrap whole development years and fit preprocessing again in each replicate.
    rng = np.random.default_rng(SEED)
    samples = [profiles(y, rng.choice(early, len(early)))[:2] for _ in range(100)]
    model_specs = [("Quartile", 4)] + [(m,k) for m in ("K-means","Ward","Average") for k in range(2,7)]
    scaler = StandardScaler().fit(original[compact])
    x = scaler.transform(original[compact])
    metrics, labels_by = [], {}
    for method, k in model_specs:
        labels, predict = train(method, k, x, prod.loc[original.index])
        labels = pd.Series(labels, index=original.index)
        labels_by[(method,k)] = labels
        stability = []
        for boot, boot_prod in samples:
            overlap = original.index.intersection(boot.index)
            if len(overlap) <= k or len(boot) <= k:
                continue
            bx = StandardScaler().fit_transform(boot[compact])
            bl, _ = train(method,k,bx,boot_prod.loc[boot.index])
            stability.append(adjusted_rand_score(labels.loc[overlap], pd.Series(bl,index=boot.index).loc[overlap]))
        fu = predict(scaler.transform(future.loc[both, compact]), future_prod.loc[both])
        rows = np.unique(labels, return_counts=True)[1]
        metrics.append(dict(method=method,k=k,development_n=len(original),silhouette=silhouette(x,labels),
                            smallest_group=rows.min(),largest_group=rows.max(),bootstrap_runs=len(stability),
                            bootstrap_median_ari=np.median(stability), bootstrap_p10_ari=np.quantile(stability,.1),
                            matched_temporal_n=len(both),temporal_ari=adjusted_rand_score(labels.loc[both],fu),
                            temporal_agreement=np.mean(labels.loc[both].to_numpy()==fu)))
    results = pd.DataFrame(metrics)
    candidates = results[results.method.ne("Quartile")].copy()
    candidates["passes"] = (candidates.silhouette >= .25) & (candidates.bootstrap_median_ari >= .70)
    selected = candidates.sort_values(["passes","silhouette","bootstrap_median_ari"],ascending=False).iloc[0]
    method, k = selected.method, int(selected.k)
    labels = labels_by[(method,k)]
    tests = []
    for name, data, threshold, scale, fields in [
        ("primary",y,.50,StandardScaler,compact),
        ("coverage_2_3",y,2/3,StandardScaler,compact),
        ("coverage_3_4",y,.75,StandardScaler,compact),
        ("coverage_4_5",y,.80,StandardScaler,compact),
        ("robust_scaling",y,.50,RobustScaler,compact),
        ("exclude_area_flags",yearly_stats(d.loc[~flags]),.50,StandardScaler,compact),
        ("remove_harvest_area",y,.50,StandardScaler,[f for f in compact if not f.startswith("harvested")]),
        ("include_yield_complete_case",y,.50,StandardScaler,list(original.columns)),
    ]:
        a, ap, _, _ = profiles(data,early,threshold)
        b, bp, _, _ = profiles(data,late,threshold)
        a, b = a.dropna(subset=fields), b.dropna(subset=fields)
        common = a.index.intersection(b.index)
        normalizer = scale().fit(a[fields])
        ax = normalizer.transform(a[fields])
        la, assignment = train(method,k,ax,ap.loc[a.index])
        aa = pd.Series(la,index=a.index)
        overlap = a.index.intersection(labels.index)
        tests.append(dict(check=name,development_n=len(a),later_n=len(b),matched_n=len(common),
                          silhouette=silhouette(ax,la),ari_vs_primary=adjusted_rand_score(labels.loc[overlap],aa.loc[overlap]),
                          temporal_ari=adjusted_rand_score(aa.loc[common],assignment(normalizer.transform(b.loc[common,fields]),bp.loc[common]))))
    results.to_csv(args.public/"model_comparison.csv",index=False,float_format="%.6f")
    pd.DataFrame(tests).to_csv(args.public/"sensitivity.csv",index=False,float_format="%.6f")
    baseline = d.groupby("year")[MEASURES+[YIELD]].agg(["size","count"])
    baseline.columns = ["_".join(c) for c in baseline.columns]
    baseline.to_csv(args.public/"annual_coverage.csv")
    monthly = d.groupby("month_number")[MEASURES+[YIELD]].count()/1010
    monthly.to_csv(args.public/"calendar_coverage.csv",float_format="%.6f")
    pd.concat([district,original,prod.rename("production_monthly_mean"),labels.rename("experimental_group")],axis=1).to_csv(args.controlled/"municipality_profiles.csv")
    means.join(counts).join(district).reset_index().to_csv(args.controlled/"development_seasonal_profiles.csv",index=False)
    fields = MEASURES+[YIELD]
    desc = d.groupby(["province","half"])[fields].agg(["count","median"])
    desc.columns = ["_".join(c) for c in desc.columns]
    desc.to_csv(args.public/"province_half_profiles.csv")
    desc_groups = original.join(labels.rename("group")).groupby("group").median().join(labels.value_counts().rename("n"))
    desc_groups.to_csv(args.public/"experimental_groups.csv",float_format="%.6f")
    pd.crosstab(labels,district.province).to_csv(args.controlled/"experimental_group_province.csv")
    fig, ax = plt.subplots(figsize=(7.2,2.55))
    im = ax.imshow(monthly.T, vmin=0, vmax=1, cmap="Blues", aspect="auto")
    ax.set_xticks(range(12), "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),fontsize=8)
    ax.set_yticks(range(4), ["Planted area","Harvested area","Production","Reported yield"],fontsize=8)
    for m in range(12):
        for q in range(4):
            v = monthly.iloc[m,q]
            ax.text(m,q,f"{v:.0%}",ha="center",va="center",fontsize=7,color="white" if v>.59 else "#0d2c45")
    fig.colorbar(im,ax=ax,fraction=.025,pad=.02,label="Reported share")
    ax.set_title("Reporting coverage by calendar month, 2016–2025",fontsize=11)
    fig.savefig(args.public/"coverage.png",dpi=230,bbox_inches="tight")
    plt.close(fig)
    print(f"Selected experimental method: {method}, k={k}; coverage {len(original)}/101; matched later {len(both)}; flagged area rows {flags.sum()}.")
    print(results.to_string(index=False))
    print(pd.DataFrame(tests).to_string(index=False))


if __name__ == "__main__":
    main()
