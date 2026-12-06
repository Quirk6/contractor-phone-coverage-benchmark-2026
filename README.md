# 2026 US Contractor Phone Coverage Benchmark (Open Dataset, CC-BY-4.0)

An open, aggregate benchmark dataset auditing **7,749 readable US home-service contractor websites** across **13 metropolitan areas** and **11 trades** on after-hours phone coverage, 24/7 availability claims, office closing times, answering-service disclosure, AI receptionist adoption, and field-service software footprints.

Also includes the CC-BY-4.0 **60-question Contractor Emergency Triage Script standard** (`data/triage-scripts.json`) and links to the live **80-vendor Answering Service Pricing Index** (58 published-rate + 22 quote-only vendors; open GitHub mirror at [Quirk6/answering-service-pricing-index-2026](https://github.com/Quirk6/answering-service-pricing-index-2026)).

- **Canonical Study & Press Kit:** [https://oncrew.ai/press](https://oncrew.ai/press)
- **Full Study Breakdown:** [https://oncrew.ai/resources/contractor-phone-coverage-study](https://oncrew.ai/resources/contractor-phone-coverage-study)
- **Live JSON API (Coverage Study):** `GET https://oncrew.ai/api/coverage-study.json`
- **Live CSV Download (Coverage Study):** [https://oncrew.ai/data/contractor-phone-coverage-study-2026.csv](https://oncrew.ai/data/contractor-phone-coverage-study-2026.csv)
- **Live Pricing Index (80 Vendors):** [https://oncrew.ai/answering-service-pricing-index](https://oncrew.ai/answering-service-pricing-index)
- [Free 14-Trade Contractor Phone Audit (A-F Grade, Zero Login)](https://oncrew.ai/tools/phone-audit)
- **Interactive Storm-Week Surge Bill Simulator:** [https://oncrew.ai/tools/storm-week-bill-simulator](https://oncrew.ai/tools/storm-week-bill-simulator)
- **5-Test Answering Service Scorecard:** [https://oncrew.ai/tools/answering-service-scorecard](https://oncrew.ai/tools/answering-service-scorecard)
- **License:** [CC-BY-4.0](./LICENSE) (free to analyze, quote, chart, and redistribute with attribution to OnCrew / `https://oncrew.ai/resources/contractor-phone-coverage-study`).

---

## Key Headline Findings (Read Date: October 29, 2026)

From **28,461** small trade businesses pulled (21,760 distinct websites listed), **11,753** websites were fetched; **3,853** were unreadable and **151** identical lead-generation template network sites were excluded, leaving **7,749 independent readable US contractor websites** across **13 US metros**:

- **78% close by 6:00 PM:** Out of **1,682** websites with machine-readable office hours (1,949 listed any hours line), **1,308 (78%)** close at or before 6:00 PM.
- **32% advertise 24/7 service (2,465 / 7,749 sites)**, yet among those 24/7 sites with readable office hours (562), **419 (75%)** still list standard office hours closing by 6:00 PM.
- **Only 26 of 7,749 sites (0.34%)** state they use an answering service or virtual receptionist (after sentence-level review of all 229 keyword matches, 151 were explicit denials such as "no call centers or answering services").
- **Only 2 of 7,749 sites (0.03%)** name an AI phone receptionist (from 14 AI keyword matches; 3 were web-chat widgets only).
- **280 sites (3.6%)** explicitly promise a live human answers (including 73 answering-service denials added to the 204 kept live-person claims).
- **473 sites (6.1%)** name a field-service management (FSM) platform on-page, and **55** list an open phone/CSR/dispatcher role.

---

## Benchmark Table 1: Coverage by Trade (Groups >= 100 Readable Sites)

| Trade | Readable Sites (n) | Claims 24/7 | Closes by 6 PM (of Readable Hours) | Promises Live Human | Mentions Answering Service | Names AI Phone Receptionist | Names FSM Software |
|---|---:|---:|---:|---:|---:|---:|---:|
| HVAC | 1,933 | 664 (34%) | 371 / 499 (74%) | 65 | 9 | 1 | 219 |
| Plumbing | 1,643 | 736 (45%) | 235 / 306 (77%) | 84 | 9 | 0 | 150 |
| Electrical | 1,429 | 348 (24%) | 230 / 257 (89%) | 29 | 4 | 0 | 52 |
| Roofing | 1,309 | 212 (16%) | 267 / 319 (84%) | 33 | 0 | 0 | 7 |
| Restoration | 454 | 290 (64%) | 38 / 48 (79%) | 31 | 3 | 0 | 4 |
| Pest control | 371 | 46 (12%) | 92 / 104 (88%) | 17 | 0 | 0 | 2 |
| Garage door | 286 | 123 (43%) | 35 / 81 (43%) | 10 | 0 | 1 | 25 |
| Appliance repair | 219 | 44 (20%) | 27 / 54 (50%) | 10 | 1 | 0 | 14 |
| **All readable websites (11 trades)** | **7,749** | **2,465 (32%)** | **1,308 / 1,682 (78%)** | **280** | **26** | **2** | **473** |

---

## Benchmark Table 2: Coverage by Metro Area (Groups >= 100 Readable Sites)

All 13 sampled regions: Los Angeles, San Diego, Dallas-Fort Worth, Inland Empire (CA), Orange County (CA), Central Connecticut, Austin, East Bay (CA), Pittsburgh, Ventura County (CA), Houston, San Antonio, Worcester (San Antonio and Worcester had under 100 readable websites and are included in totals only).

| Metro Area | Readable Sites (n) | Claims 24/7 | Closes by 6 PM (of Readable Hours) | Promises Live Human | Mentions Answering Service | Names AI Phone Receptionist |
|---|---:|---:|---:|---:|---:|---:|
| Los Angeles | 2,387 | 728 (30%) | 383 / 488 (78%) | 83 | 7 | 1 |
| San Diego | 930 | 284 (31%) | 135 / 185 (73%) | 36 | 2 | 0 |
| Dallas-Fort Worth | 829 | 286 (34%) | 135 / 196 (69%) | 28 | 3 | 0 |
| Inland Empire (CA) | 817 | 255 (31%) | 140 / 171 (82%) | 30 | 0 | 0 |
| Orange County (CA) | 635 | 223 (35%) | 95 / 126 (75%) | 28 | 4 | 0 |
| Central Connecticut | 504 | 178 (35%) | 102 / 111 (92%) | 15 | 4 | 1 |
| Austin | 434 | 116 (27%) | 85 / 110 (77%) | 19 | 0 | 0 |
| East Bay (CA) | 326 | 93 (29%) | 72 / 80 (90%) | 7 | 3 | 0 |
| Pittsburgh | 299 | 101 (34%) | 55 / 64 (86%) | 11 | 0 | 0 |
| Ventura County (CA) | 253 | 77 (30%) | 42 / 57 (74%) | 11 | 2 | 0 |
| Houston | 228 | 87 (38%) | 34 / 57 (60%) | 6 | 1 | 0 |

---

## Benchmark Table 3: Field-Service Software Mentioned on Contractor Websites

| Field-Service Software | Contractor Websites Naming It |
|---|---:|
| ServiceTitan | 212 |
| Housecall Pro | 209 |
| Jobber | 29 |
| Workiz | 12 |
| Service Fusion | 5 |
| Successware | 3 |
| Kickserv | 2 |
| Service Autopilot | 1 |

---

## Files Included in `data/`

1. **`data/coverage-study.json` & `data/contractor-phone-coverage-study-2026.csv`**
   Complete aggregate tables for the 7,749-website US Contractor Phone Coverage Study (totals, 8 major trades, 11 major metros, 28 trade-by-metro cells >= 100 sites, 24/7 cross-tab, sentence-level verification counts, and FSM software mentions). Aggregates only: zero business names, zero phone numbers, zero personal data.
2. **`data/triage-scripts.json`**
   CC-BY-4.0 JSON dataset of **60 safety-first emergency intake questions** across 6 core trades (HVAC, Plumbing, Electrical, Roofing, Garage Door, Appliance Repair), mirroring `GET https://oncrew.ai/api/triage-scripts` and [oncrew.ai/tools/contractor-triage-script-generator](https://oncrew.ai/tools/contractor-triage-script-generator).

---

## Quick Python Example

```python
import json

with open("data/coverage-study.json") as f:
    study = json.load(f)

for trade in study["byTrade"]:
    pct_6pm = round(100 * trade["closes_by_6pm"] / trade["hours_readable"], 1)
    pct_247 = round(100 * trade["claims_24_7"] / trade["n"], 1)
    print(f"{trade['label']:18s} n={trade['n']:4d} | 24/7={pct_247:4.1f}% | closes<=6pm={pct_6pm:4.1f}% | answering_svc={trade['answering_service']}")
```

Run `python3 scripts/summarize.py` to reproduce all headline percentages directly from `data/coverage-study.json`.

---

## Citation (BibTeX & Plain Text)

**Plain text:**
> OnCrew (2026). *2026 US Contractor Phone Coverage Study (7,749 Websites Across 13 Metros).* CC-BY-4.0 Open Dataset. https://oncrew.ai/resources/contractor-phone-coverage-study

**BibTeX:**
```bibtex
@dataset{oncrew_contractor_phone_coverage_2026,
  author       = {OnCrew Research},
  title        = {2026 US Contractor Phone Coverage Study (7,749 Websites Across 13 Metros)},
  year         = {2026},
  month        = {oct},
  publisher    = {OnCrew},
  url          = {https://oncrew.ai/resources/contractor-phone-coverage-study},
  note         = {CC-BY-4.0. Live JSON: https://oncrew.ai/api/coverage-study.json}
}
```

---

## About the Maintainer

Published and maintained by [OnCrew](https://oncrew.ai), a 24/7 AI phone receptionist built for home-service contractors (HVAC, plumbing, electrical, roofing, restoration, garage door, appliance repair, and adjacent trades).

- **Published Plans (V5, December 2026):** Starter $49/month (250 min, $0.49/extra min, 1 number), Pro $149/month (1,000 min, $0.39/extra min, 2 numbers), Business $349/month (2,500 min, $0.29/extra min, 5 numbers). 14-day free trial with no credit card required; first overage month covered; automatic monthly bill cap at the next plan tier up. Details: [https://oncrew.ai/pricing](https://oncrew.ai/pricing).
- **Public Live Demo Line:** Dial `(213) 319-5075` or test in browser at [https://oncrew.ai/demo](https://oncrew.ai/demo).
- **Free Evaluation Tools:** [Storm-Week Surge Bill Simulator](https://oncrew.ai/tools/storm-week-bill-simulator) | [5-Test Answering Service Scorecard](https://oncrew.ai/tools/answering-service-scorecard) | [Answering Service Pricing Index](https://oncrew.ai/answering-service-pricing-index) | [Press & Open Data Hub](https://oncrew.ai/press).
