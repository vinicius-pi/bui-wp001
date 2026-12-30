# Replication audit: BUI Working Paper No. 001

The original 25 December 2026 release passed all 9 built-in sanity checks. Across machines (Windows with Python 3.11, Linux with Python 3.13) every number in `data/results.json` agreed within a relative tolerance of 1e-9. The largest difference was 3.5e-11.

The 26 December 2026 revision adds an earlier study of hours of pay, clarifies who was interviewed and distinguishes model assumptions from observed costs and behaviour. It also restores the Broadband Commission source to the rebuild inputs. The panel and statistical results are unchanged. The proposed studies on the homepage are separate from WP001.

The 27 December 2026 revision distinguishes estimates of generative AI use from the allocation of weekly ChatGPT users in Table 3. The India sensitivity check now cites OpenAI's February announcements for India and the world. Both figures are lower limits reported on different dates. The 11% scenario and all statistical estimates are unchanged.

The 28 December 2026 correction pools South Korea and Moldova under their respective country codes before computing pay medians and survey shares. South Korea now meets the 25-response threshold for both vendor use and switching for cost. The two exploratory samples increase from 53 to 54 countries. The wider pay comparisons also change. The 23-country panel and the four prespecified tests are unchanged. The charts now spell Côte d'Ivoire correctly.

The 30 December 2026 revision calculates what someone already paying for Plus would spend to upgrade to Pro in Brazil and the US. Section 3.2 uses the difference between the two checkout prices before rounding. Section 6.3 spells out two assumptions about who would otherwise have paid for ChatGPT. Table 5 uses the first. The UK transaction data cannot tell us which assumption is closer to the truth. The panel, figures and statistical estimates are unchanged.

## Primary-source checks

1. **Anthropic's accounts come from its own filing.** Note 8 (Supplemental Financial Information) and the statement of operations were read in full in Amendment No. 2 to Form S-1, filed 10 November 2026; the table file of the final prospectus (Form 424B4, 19 November 2026) has the same figures. Nine months to September 2026, US$ billion, unaudited: revenue 33.242, cost of revenue 4.812, all compute 18.808, R&D 19.240, operating loss 1.260. The filing reports no gross-margin line, so 85.5% is our division. 43% is the margin after all compute, before staff and marketing; the operating margin is −3.8%.
2. **Global payer counts.** OpenAI told reporters that more than 100 million people and businesses paid for ChatGPT on 2 December 2026. Its own site gives 1.2 billion weekly users. Table 3 tests two scenarios, 100 million and 120 million payers, equivalent to 8.3% and 10% of weekly users. Neither figure measures the share paying out of pocket. The separate survey and transaction estimates in the final column are independent of those assumptions.
3. **Free access is booked under sales and marketing.** Note 8, footnote 3, verbatim: "Sales and marketing expenses primarily consist of channel partner costs, marketing and advertising, personnel-related costs, compute and infrastructure costs associated with providing free access to the Company’s intelligence service, and allocated overhead costs." Note 8 gives no amount for free access. Cost of revenue is, in substance, compute for "customer-serving workloads". The paper therefore says that 85.5% leaves out free use. `scripts/check_note8.py` repeats the check on a copy of the filing saved from sec.gov, which is not in this repository.
4. **Small pay samples** (Madagascar 10, Ethiopia 17, Saudi Arabia 29) are marked † in Table 1 and Figure 1 and footnoted under Tables 1 and 2, the only tables built on developer pay.
   - **Builder result: holds.** +3.61 points for all countries, +3.58 without the three (86 of 105 countries positive), +3.55 using only countries with 30 or more pay responses (65 of 73).
   - **Chinese-model result: unchanged by construction.** Partial ρ 0.36, p = 0.009, n = 54 either way. None of the three had the 25 answers needed to enter, and the smallest pay sample used is 67.
5. **Two price bases for the voucher example.** A year of Plus for 100,000 builders is $24 million at the US list price, 2.2% of the outlay of India's AI Mission, and $12 million, 1.08%, as metered use at half price off-peak.
6. **Microsoft's Q2 2026 diffusion report** was read for its regional figures: use by 28.8% of the working-age population in the Global North and 16.2% in the Global South, a gap of 12.6 points against 10.6 in the second half of 2025. The country allocation in section 2.3 uses the Q1 2026 country table.

## Strongest findings

1. **OpenAI's price list is nearly flat.** Across 130 countries the Plus price rises 0.04% per 1% of income, and the capped Go tier 0.15%.
2. **Higher limits cost a larger share of pay.** Plus takes 0.16% of a month's median gross developer pay in the US, 1.4% in India and 7.2% in Nigeria. The $200 Pro tier takes 1.6%, 14% and 68% respectively. The wage data alone cannot establish how many developers can afford either plan.
3. **Requests for lower prices.** Respondents who last used AI for software or automation were 3.6 percentage points more likely to ask for lower prices than other users in the same country. The difference was positive in 88 of 107 countries with at least 30 respondents in each group. This comparison is exploratory.
4. **Chinese model use is more common in countries with lower developer pay.** After accounting for national income, the partial correlation with the price-to-wage ratio is 0.36 (p = 0.009, exploratory and uncorrected). Inverse pay alone gives 0.345 against 0.357 for the ratio. The partial correlation with price after accounting for income and pay is −0.09 (p = 0.50). The comparison is between countries, so it cannot establish how pay affects individual choices.

## Where the thesis failed or weakened

- **Price is not separately identified.** H1–H3 have the predicted signs (ρ −0.83, 0.85, −0.72), but income predicts each at least as well. The pre-set kill rule applied.
- **Coding share (H4) fails** in October 2026 (ρ 0.15). It was 0.39 to 0.60 in every month from December 2024 to September 2026. Desktop share shows no link.
- **Requests for public provision.** Within countries, the strict search for public provision matched 0.85 percentage points more interviews among people asking for lower prices than among other respondents. In countries with GDP per capita below $13,000, people asking for lower prices mentioned regional pricing 4.6 times as often as public provision or free access for everyone.
- **Payment and income.** In the Reuters survey, 10% of adults in Argentina said they had paid for AI personally, compared with 5% in the UK. The survey covers AI services generally.
- **Missing feedback.** The evidence does not establish whether subscription prices affect whose preferences are represented in model training.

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

1. **Secondary sources.** The December payer count and the 2.9% US card figure still rely on press or analyst reports.
2. **The Microsoft Q1 table.** A first extraction shifted rows (Singapore read 48.4%, correct value 63.4%). It was re-extracted and all 147 rows pass an arithmetic check; compare a few with the PDF.
3. **India's weight:** it supplies 545 of the 954 answers from high-ratio countries behind finding 4.
4. **Keyword matching** in Table 4 is imperfect: in a manual read, about 28 of 40 public-provision and 34 of 40 regional-pricing matches were right.
5. **Plan versus practice:** the plan named no test month and left the H2 measure loose. Both choices are disclosed in section 2.2 and `data/prespec.json`.
6. **Close prior work.** Oh (2026) studies international pricing. Popescu-Apreutesei and Iosupescu (2026) already compare AI subscriptions in hours of work. Their abstract describes modelled net earnings at the national average wage. BUI uses gross developer medians and also compares requests within countries. Anthropic has reported the income gradient in usage. BUI makes no priority claim for these measures.
7. **Length.** The 30 December revision has 9,314 words of prose by the same count used for earlier drafts, 814 over the original 8,500-word limit. Including tables, the count is 10,627.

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
