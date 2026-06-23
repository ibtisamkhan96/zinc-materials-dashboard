# Zinc, Materials Data Series #16

An interactive data dashboard and LinkedIn carousel on the metal that stops the world rusting. About 60% of zinc goes into galvanising, a thin coat that sacrificially corrodes so the steel underneath does not, protecting bridges, cars, roofs and pipes for decades. Zinc is the fourth most-used metal on Earth. Mining is spread across many countries, but China dominates the smelting.

Part of my Materials Data Series, where I take one material at a time and tell it as a materials engineer who works in data. Steel, aluminium, copper, rare earths, lithium, nickel, cobalt, titanium, graphite, silicon, silver, tin, magnesium, tungsten and manganese came first. Uranium is next.

**Live dashboard:** _(deploy `index.html` to Netlify/GitHub Pages)_

---

## What's inside

| File | What it is |
|------|-----------|
| `index.html` | Interactive Chart.js dashboard, 5 tabs: Production & Geography (with a highlighted world map), The Rust Shield, Where It Goes, Supply & Risk, Why It Matters |
| `fetch_data.py` | Reproducible Python pipeline that compiles the cited figures into `data/*.csv` |
| `data/*.csv` | Tidy datasets (production, reserves, end uses, metals-scale comparison, price history, supply concentration, scale anchors) |
| `carousel/index.html` | 9-slide LinkedIn carousel (1080x1080) |
| `Zinc_Materials_Carousel.pdf` | Exported carousel, ready to upload |
| `linkedin-post.txt` | Post caption, with the LinkedIn document title and GitHub slug at the top |

## Reproduce the data

```bash
python fetch_data.py      # writes data/*.csv
```

The dashboard embeds the same numbers in JS so it runs from `file://` with no server.

## What the data shows

- The world mined about **13 million tonnes of zinc content in 2025**, making zinc the **fourth most-used metal** after iron, aluminium and copper. Refined production was about **13.8 Mt** (ILZSG).
- About **60% of zinc goes into galvanising**: a thin coating that protects steel from rust. Zinc is more reactive than iron, so it acts as a **sacrificial anode**, corroding first and protecting the steel even if the coat is scratched. A galvanised coat can last **50 years or more**.
- The rest goes into **brass and bronze** (14%), **zinc-base die-cast** parts (14%), and **oxides and chemicals** (9%) for rubber, sunscreen, paint and animal feed. Zinc is also an essential nutrient.
- Mining is **relatively diversified**: China is the largest at about **32%**, with Peru, Australia, India, Mexico and others behind. The top three are about 52% and the top five about 64%.
- The real concentration is in **smelting**, where China refines roughly **half** the world's zinc. Identified resources are about **1.9 billion tonnes**, so the slower risk is ageing mines and falling grades (for example Red Dog in Alaska), not scarcity.

## Sources

USGS Mineral Commodity Summaries 2026, the Zinc chapter (world mine production by country for 2024 and 2025 on a zinc-content basis, reserves, LME and North American prices, US uses, the ILZSG refined-zinc balance and China refining build-out). Refined production figure (~13.8 Mt) from the International Lead and Zinc Study Group via USGS.

Mine production in thousand tonnes of zinc content; reserves in million tonnes. The end-use split is approximate and global. Prices are LME cash annual averages, converted from US cents per pound to USD per tonne. China's smelting share is an industry estimate. The metals-scale chart shows approximate annual world mine output and is indicative. Figures rounded and attributed.

---

*Built by Ibtisam Ahmed Khan · June 2026 · [linkedin.com/in/ibtisam-ahmed-khan](https://linkedin.com/in/ibtisam-ahmed-khan)*
