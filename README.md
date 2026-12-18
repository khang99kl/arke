<p align="center">
  <a href="https://khang99kl.github.io/options-calculator/">
    <img src="docs/assets/banner.svg" alt="Options Calculator" width="840">
  </a>
</p>

<a href="https://khang99kl.github.io/options-calculator/">⬆️ Open the Options Calculator website</a>

<p align="center">
<img src="https://img.shields.io/badge/python-3.10%2B-3776ab?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/license-MIT-3da639" alt="License">
<img src="https://img.shields.io/badge/deps-stdlib%20only-0f766e" alt="Deps">
</p>

<h1 align="center">Options Calculator</h1>

<p align="center"><em>Options calculator — Black-Scholes price and greeks, binomial cross-check, breakeven.</em></p>

---

## What it does

- Black-Scholes price plus delta, gamma, vega and theta
- CRR binomial tree cross-check (100 steps)
- Per-contract breakeven
- Pure standard library — no numpy, no scipy

## Quick start

```bash
git clone https://github.com/khang99kl/options-calculator
cd options-calculator
python -m options_calculator price --type call --S 100 --K 105 --T 0.5 --r 0.05 --sigma 0.2
```

Sample output:

```text
price 4.5817 | delta 0.4612 | binomial 4.5886 | breakeven 109.58
```

## Commands

| Command | What it does |
|---|---|
| `price --type call|put --S S --K K --T T --r R --sigma SIGMA` | Black-Scholes price + greeks + binomial + breakeven |

## FAQ

**What is an options calculator?** — A tool that prices options and shows their greeks.

**Which model is more accurate?** — Black-Scholes is closed-form; the binomial tree handles early exercise.

**Do I need an API key?** — No.

**Is this investment advice?** — No — educational use only.

## Disclaimer

Educational and informational use only. Not investment advice.

## Citation

```bibtex
@software{options-calculator,
  title = {Options Calculator},
  author = {khang99kl},
  year = {2026},
  url = {https://github.com/khang99kl/options-calculator}
}
```

Architecture: `core.py` (pure stdlib) → `__main__.py` (CLI) → `data/` (bundled CSV) → `docs/` (GitHub Pages landing).

Code: https://github.com/khang99kl/options-calculator

## Markets & indices

Price options on US underlyings — S&P 500 and Nasdaq-100 constituents, ETFs such as SPY and QQQ — and on index options linked to the Dow Jones Industrial Average, Hang Seng Index or Nikkei 225.

<!-- Last updated: 2026-12-18 -->
