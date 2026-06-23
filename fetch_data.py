"""
Zinc Materials Data Series - data pipeline.
Compiles cited, verified figures into tidy CSVs for the dashboard and carousel.

Primary sources (verified 2026-06):
- USGS Mineral Commodity Summaries 2026, "Zinc" chapter (world mine production by country 2024
  and 2025 on a zinc-content basis, reserves, LME and North American prices, US uses, the ILZSG
  refined-zinc balance and China refining build-out).
  https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-zinc.pdf
- International Lead and Zinc Study Group via USGS for refined production (~13.8 Mt in 2025).

The headline story: zinc is the metal that stops the world rusting. Around 60% of it goes into
galvanising, a thin zinc coating that sacrificially protects steel from corrosion, so it quietly
guards bridges, cars, roofs and pipes. It is the fourth most-used metal at about 13 million tonnes
of mine output a year. Mining is fairly spread (China, Peru, Australia), but China dominates the
smelting that turns concentrate into metal.
"""

import pandas as pd
import os

os.makedirs("data", exist_ok=True)

WORLD_MINE_KT = 13_000       # USGS 2025e world zinc mine production, kt of zinc content
WORLD_RESERVES_MT = 240      # USGS reserves, 240,000 kt = 240 Mt

# 1) Zinc mine production by country, 2025e (kt of zinc content). USGS MCS 2026.
production = pd.DataFrame([
    ["China",        4_100, 31.5],
    ["Peru",         1_500, 11.5],
    ["Australia",    1_100,  8.5],
    ["India",          870,  6.7],
    ["Mexico",         780,  6.0],
    ["United States",  670,  5.2],
    ["Bolivia",        500,  3.8],
    ["Russia",         430,  3.3],
    ["Kazakhstan",     360,  2.8],
    ["Sweden",         230,  1.8],
    ["Other",        2_460,  18.9],
], columns=["country", "kt", "share_pct"])
production.to_csv("data/production.csv", index=False)

# 2) Zinc reserves by country (Mt). USGS MCS 2026; world ~240 Mt.
reserves = pd.DataFrame([
    ["Australia",      64],
    ["China",          60],
    ["Russia",         29],
    ["Other",          25],
    ["Peru",           18],
    ["Mexico",         14],
    ["India",          10],
    ["United States",   9.3],
    ["Kazakhstan",      7.4],
    ["Sweden",          4.1],
], columns=["country", "reserves_mt"])
reserves.to_csv("data/reserves.csv", index=False)

# 3) Zinc end-use split (approximate, global). USGS: galvanising leads.
end_uses = pd.DataFrame([
    ["Galvanising",          60, "rust protection for steel"],
    ["Brass and bronze",     14, "alloys with copper"],
    ["Zinc-base die-cast",   14, "cast parts, fittings"],
    ["Oxides and chemicals",  9, "rubber, sunscreen, paint, feed"],
    ["Other",                 3, "semi-manufactures, batteries"],
], columns=["use", "share_pct", "note"])
end_uses.to_csv("data/end_uses.csv", index=False)

# 4) How big a metal zinc is: annual world mine output of major metals (Mt). Highlight zinc.
metals = pd.DataFrame([
    ["Aluminium", 72.0],
    ["Copper",    22.0],
    ["Manganese", 20.0],
    ["Zinc",      13.0],
    ["Lead",       4.5],
    ["Nickel",     3.7],
    ["Tin",        0.29],
], columns=["metal", "mt"])
metals.to_csv("data/metals_scale.csv", index=False)

# 5) Price history. LME cash zinc, annual average. USGS reports cents/lb; convert to USD/t.
CENTS_LB_TO_USD_T = 22.0462
price_rows = [[2021, 136.3], [2022, 158.1], [2023, 120.1], [2024, 126.0], [2025, 130.0]]
price = pd.DataFrame(
    [[y, c, round(c * CENTS_LB_TO_USD_T)] for y, c in price_rows],
    columns=["year", "lme_cents_per_lb", "usd_per_tonne"],
)
price.to_csv("data/price_history.csv", index=False)

# 6) Supply concentration (%). USGS / ILZSG-derived. China leads mining and dominates smelting.
concentration = pd.DataFrame([
    ["China (mining)",     32],
    ["Top 3 miners",       52],
    ["Top 5 miners",       64],
    ["China (smelting)",   50],
], columns=["measure", "share_pct"])
concentration.to_csv("data/concentration.csv", index=False)

# 7) Scale and corrosion comparisons (make it tangible).
per_second = WORLD_MINE_KT * 1000 * 1000 / 31_557_600
scale = pd.DataFrame([
    ["Galvanising share", 60, "percent of zinc used to protect steel from rust"],
    ["Rank by use", 4, "the fourth most-used metal, after iron, aluminium, copper"],
    ["Zinc per second", round(per_second), "kg of zinc mined every second"],
    ["Rust protection", 50, "years a galvanised coating can protect steel"],
], columns=["item", "value", "unit"])
scale.to_csv("data/scale_comparisons.csv", index=False)

print("Zinc datasets written to data/:")
for f in sorted(os.listdir("data")):
    print("  -", f)
print(f"\nMine production 2025e: ~{WORLD_MINE_KT:,} kt  |  China ~32%, top 3 ~52%")
print(f"Galvanising ~60% of use  |  4th most-used metal  |  refined ~13.8 Mt (ILZSG)")
print(f"Zinc per second: ~{per_second:.0f} kg  |  LME 2025 ~${round(130*CENTS_LB_TO_USD_T):,}/t")
print(f"China dominates smelting (~half of refined zinc)")
