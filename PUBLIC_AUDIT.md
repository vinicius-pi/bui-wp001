# Replication audit: BUI Working Paper No. 001

The original 25 December 2026 release passed all 9 built-in sanity checks. Across machines (Windows with Python 3.11, Linux with Python 3.13) every number in `data/results.json` agreed within a relative tolerance of 1e-9. The largest difference was 3.5e-11.

The 26 December 2026 revision adds an earlier study of hours of pay, clarifies who was interviewed and distinguishes model assumptions from observed costs and behaviour. It also restores the Broadband Commission source to the rebuild inputs. The panel and statistical results are unchanged. The proposed studies on the homepage are separate from WP001.

## Primary-source checks

1. **Anthropic's accounts come from its own filing.** Note 8 (Supplemental Financial Information) and the statement of operations were read in full in Amendment No. 2 to Form S-1, filed 10 November 2026; the table file of the final prospectus (Form 424B4, 19 November 2026) has the same figures. Nine months to September 2026, US$ billion, unaudited: revenue 33.242, cost of revenue 4.812, all compute 18.808, R&D 19.240, operating loss 1.260. The filing reports no gross-margin line, so 85.5% is our division. 43% is the margin after all compute, before staff and marketing; the operating margin is −3.8%.
2. **OpenAI's payer count has no primary page.** OpenAI told reporters "more than 100 million" on 2 December 2026, business subscriptions included. Its own site gives the 1.2 billion weekly users and says over nine in ten use its products free. So 8.3% is a ceiling on consumer conversion at 100 million payers, and 10% at 120 million. All of Table 3 depends on this press-sourced figure.
3. **Free access is booked under sales and marketing.** Note 8, footnote 3, verbatim: "Sales and marketing expenses primarily consist of channel partner costs, marketing and advertising, personnel-related costs, compute and infrastructure costs associated with providing free access to the Company’s intelligence service, and allocated overhead costs." Note 8 gives no amount for free access. Cost of revenue is, in substance, compute for "customer-serving workloads". The paper therefore says that 85.5% leaves out free use. `scripts/check_note8.py` repeats the check on a copy of the filing saved from sec.gov, which is not in this repository.
4. **Small pay samples** (Madagascar 10, Ethiopia 17, Saudi Arabia 29) are marked † in Table 1 and Figure 1 and footnoted under Tables 1 and 2, the only tables built on developer pay.
   - **Builder result: holds.** +3.61 points for all countries, +3.58 without the three (86 of 105 countries positive), +3.55 using only countries with 30 or more pay responses (65 of 73).
   - **Chinese-model result: unchanged by construction.** Partial ρ 0.35, p = 0.011, n = 53 either way. None of the three had the 25 answers needed to enter, and the smallest pay sample used is 67.
5. **Two price bases for the voucher example.** A year of Plus for 100,000 builders is $24 million at the US list price, 2.2% of the outlay of India's AI Mission, and $12 million, 1.08%, as metered use at half price off-peak.
6. **Microsoft's Q2 2026 diffusion report** was read for its regional figures: use by 28.8% of the working-age population in the Global North and 16.2% in the Global South, a gap of 12.6 points against 10.6 in the second half of 2025. The country allocation in section 3 uses the Q1 2026 country table.

## Strongest findings

1. **OpenAI's price list is nearly flat.** Across 130 countries the Plus price rises 0.04% per 1% of income, and the capped Go tier 0.15%.
2. **The $20 tier is not the wall for most salaried developers; the volume tiers are.** Plus takes 0.16% of a month's median developer pay in the US, 1.4% in India and 7.2% in Nigeria. The $200 tier takes 1.6%, 14% and 68%.
3. **Builders ask for lower prices more often** than others in the same country: +3.6 points, positive in 88 of 107 countries (exploratory).
4. **Lower-paid developers use Chinese models more,** with income held fixed: partial ρ 0.35, p = 0.011, uncorrected (exploratory). This is a pay effect, not a price effect. Inverse developer pay alone, given income, gives 0.348 against 0.351 for the price-to-wage ratio; price, given income and pay, gives −0.12 (p = 0.39).

## Where the thesis failed or weakened

- **Price is not separately identified.** H1–H3 have the predicted signs (ρ −0.83, 0.85, −0.72), but income predicts each at least as well. The pre-set kill rule applied.
- **Coding share (H4) fails** in October 2026 (ρ 0.15). It was 0.39 to 0.60 in every month from December 2024 to September 2026. Desktop share shows no link.
- **The step to governance is faint.** Price complainers mention public provision 0.9 points more than others, but in poorer countries they mention regional pricing 4.6 times as often.
- **Argentina contradicts simple exclusion:** 10% of adults say they pay personally, against 5% in the UK.
- **No evidence found** that exclusion costs labs telemetry or skews RLHF. The paper says so.

## Links and size

- **Sources checked on 26 December 2026.** Of 495 distinct URLs, 481 loaded, 12 refused scripted access (including SSRN), and two gave no answer (the Microsoft Q1 PDF and planalto.gov.br). No source returned 404 or 410. A response does not verify a claim.
- **Gap log.** Of 45 additional URLs documenting gaps, 16 loaded, 20 refused scripted access, one timed out and eight returned 404 or 410. These are failed or incomplete leads, separate from the source list.
- **Folder:** about 8 MB with the website in `docs/`, no single file over 5 MB.

## NA gaps (all 66, with reasons, are in `data/sources.json`)

- **Pay:** net developer pay for all 23 countries; professional pay for Morocco (no series) and Madagascar (implausible, excluded).
- **Paid conversion:** no survey found for 19 of 23 countries; no vendor publishes it.
- **Usage:** Ethiopia is missing from the Anthropic index.
- **Prices:** Ethiopia's App Store; Google plans in Madagascar and Ethiopia; Claude web prices outside the US and India; Google Play; tax treatment on store pages.
- **Tax:** Brazil and Pakistan, whether tax is really collected on foreign AI plans.
- **Tokenizers:** no per-language counts for Claude or Gemma.
- **Not opened (403, too large or no primary copy):** the text of Anthropic's final prospectus (its table file and the S-1/A of 10 November were read), the Microsoft Q2 country table, UNDP's "Next Great Divergence", full texts of Demirer et al. and Dubois et al. (abstracts used).

## Still open

1. **Still second-hand:** the 100M payer count (all of Table 3 depends on it), the 2.9% US card figure and India's 100M users (seen only in a search result).
2. **The Microsoft Q1 table.** A first extraction shifted rows (Singapore read 48.4%, correct value 63.4%). It was re-extracted and all 147 rows pass an arithmetic check; compare a few with the PDF.
3. **India's weight:** it supplies 545 of the 954 answers from high-ratio countries behind finding 4.
4. **Keyword matching** in Table 4 is imperfect: in a manual read, about 28 of 40 public-provision and 34 of 40 regional-pricing matches were right.
5. **Plan versus practice:** the plan named no test month and left the H2 measure loose. Both choices are disclosed in section 2.2 and `data/prespec.json`.
6. **Close prior work.** Oh (2026) studies international pricing. Popescu-Apreutesei and Iosupescu (2026) already compare AI subscriptions in hours of work. Their abstract describes modelled net earnings at the national average wage. BUI uses gross developer medians and also compares requests within countries. Anthropic has reported the income gradient in usage. BUI makes no priority claim for these measures.
7. **Length.** The revised paper has 8,355 words of prose against a limit of 8,500. Including tables, the count is 9,662.

## Replicate

Run from the root of the repository. After installing dependencies, the scripts rebuild the sources, literature review, panel, tables, figures, paper and website offline.

1. `python -m pip install -r requirements.txt`
2. `python scripts/build_sources.py`
3. `python scripts/run_analysis.py`
4. `python scripts/build_site.py`
5. `python scripts/verify_site.py`

Two optional checks. The first tests every source link again. The second compares the paper's Anthropic figures with a copy of the S-1/A saved from sec.gov in a browser.

1. `python scripts/run_analysis.py --urls`
2. `python -I scripts/check_note8.py path/to/saved-filing.html`
