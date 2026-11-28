# 12-Week Graduate MFE & Institutional Desk Training Syllabus

**Primary Texts:**
- **Vol. I:** *Agency MBS: Markets, Modeling, Valuation, and Risk: From Borrower Behavior to Portfolio Risk* — Donald A Kayum, MA(Oxon) ACA (`ISBN 978-1-0656364-0-3`)
- **Vol. II:** *Agency MBS: Convexity on the Desk: Pricing, Risk, and P&L Attribution Across Pass-Throughs, CMOs, IO/POs, and MSRs* — Donald A Kayum, MA(Oxon) ACA (`ISBN 978-1-0656364-3-4`)

> **Instructor & Verified-Reader Lab Access:** University instructors adopting *Volumes I & II* and verified readers can request access to the private `8`-notebook Python/Jupyter lab repository via **[Companion Lab Access Request](https://github.com/dkayum62/agency-mbs/issues/new?template=01_companion_lab_access.yml)**.

---

## Weekly Schedule

| Week | Module Topic | Vol. I Chapters | Vol. II Chapters | Companion Lab Assignment |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Institutional Architecture & Remittance Plumbing:** `FNMA`, `FHLMC`, `GNMA I/II`, `UMBS` (`12 C.F.R. Part 1248`), `45d`/`50d`/`55d` float, and `32nds` quotes | `Ch. 1–3` | `Ch. 1` | `Lab 01` (Part A: Delays & `32nds`) |
| **2** | **Amortization, Prepayment Conventions & Negative Convexity:** `SMM`, `CPR`, `PSA`, cusp inflection, and price compression | `Ch. 4` | `Ch. 1` | `Lab 01` (Part B: Price–Yield Manifold) |
| **3** | **SOFR OIS Stripping, 1F Hull–White & 3F Displaced BGM:** Martingale ZCB drift alignment, `2s10s` twist volatility, and `PMMS`/`PSS` transmission | `Ch. 5–7` | `Ch. 3` | `Lab 02` (`HW1F` vs. `3F-BGM`) |
| **4** | **Borrower Physics & Constrained Machine Learning:** Home equity/lock-in, why step-function trees (`XGBoost`) break `OAC`, and 2D Dykstra monotone projections | `Ch. 8–11` | `Ch. 3` | `Lab 03` (Step-Tree vs. Monotone Surface) |
| **5** | **Small-Pool Tails, Medoid Compression & Collateral Wrappers:** Jump-diffusion `PIDE`s, Wasserstein medoids, `Supers`/`Platinums`, `SOFR` `ARMs`, and `EBO`s | `Ch. 12–17` | — | *Vol. I End-of-Chapter Problems (Ch. 12–17)* |
| **6** | **Arbitrage-Free OAS, Option Cost & Par-Swap KRDs:** $\mathbb{P} \to \mathbb{Q}$ calibration, `ZV - OAS` option cost, and par-pillar re-bootstrapped `KRD`s | `Ch. 18–19` | `Ch. 3, 14` | `Lab 04` (`OAS` & 6-Pillar Par `KRD`s) |
| **7** | **TBA Dollar Rolls, CTD Sieves & Specified Pool Pay-Ups:** Implied roll financing vs. `GC` repo, `W2D` adverse selection, and `LLB`/`NY` call protection | `Ch. 20` | `Ch. 2, 4–5` | `Lab 05` (`TBA` Roll & Spec Pay-Ups) |
| **8** | **Atomic Building Blocks — IO & PO Strips:** Exact recombination, `IO` negative duration & cusp flip, pure `CPR01`, and empirical vs. model hedge ratios | `Ch. 23` | `Ch. 6–7` | `Lab 06` (`IO`/`PO` Recombination & Hedge) |
| **9** | **CMO & REMIC Structuring Algebra:** `SEQ`, `PAC`/`TAC`, `Z`, `VADM`, `NAS`, wrong-way `SOFR` floater caps, and `RCR`/`MACR` exchange parity | `Ch. 21–23` | `Ch. 8–10` | `Lab 07` (`PAC` Waterfall & Conservation) |
| **10** | **Seasoned Prospectus REMICs & BWIC Execution:** Prospectus supplement rule trees, decrement `WAL` gates, effective collar erosion, and hysteresis rebalancing | `Ch. 21–22` | `Ch. 11–13` | *Vol. II Case Walkthroughs (Ch. 11–13)* |
| **11** | **Risk Cubes, Dynamic Hedging & Daily P&L Explain:** Multi-dimensional cubes, swaption vega grids, 9-bucket Explain, and `FRTB MAR32 PLA` tests | `Ch. 24–25` | `Ch. 14–16, 18` | `Lab 08` (Part A: `$1B` Explain & `MAR32`) |
| **12** | **Single-Family MSRs, GAAP Accounting & Regulatory Capital:** `XSIO`, `GSE 4m` vs. uncapped `GNMA` advances, `ASC 310-20`/`860-50`, `FFIEC`, and Euler `RAROC` | `Ch. 26–27` | `Ch. 17, 19` | `Lab 08` (Part B: `MSR` Valuation & Hedges) |
