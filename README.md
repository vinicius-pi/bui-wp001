# Bureau for Universal Intelligence: Working Paper No. 001

**The Second Wall: AI Subscription Prices, Skilled Wages and the Politics of Access in 23 Countries.** Bureau for Universal Intelligence, 25 December 2026.

ChatGPT Plus lists at a median of $20 across 130 countries, and its price rises by 0.04% for each 1% of national income. The paper sets checkout prices beside the median gross pay of software developers in 23 countries, Anthropic's country usage data and its interviews of Claude users. Plus costs 0.16% of a month's median developer pay in the United States, 1.4% in India and 7.2% in Nigeria; the $200 tier costs 1.6%, 14% and 68%. Usage, cost complaints and safety requests move with the price-to-wage ratio in the predicted direction, but national income predicts each at least as well, so price is not separately identified. Results that went against the argument are reported with the rest.

The paper is `paper/BUI_WP001.md`. The website in `docs/` also includes [Research Note 001](https://vinicius-pi.github.io/bui-wp001/note001.html) on verifying UK inflation claims. Reproduce its scores and all 78 column changes offline with `python -B docs/check_note001.py --details` (Python 3.11 or later). The adjacent JSON includes the extracted ONS tables, prompts, recorded replies and answer keys. The checker documents optional local model replay.

## Contents

| Path | What it is |
|---|---|
| `paper/BUI_WP001.md`, `paper/BUI_WP001.bib` | The paper and its references |
| `data/bui_wp001_panel.csv` | The 23-country panel, 69 columns; missing values are NA |
| `data/results.json` | Every computed number in the paper |
| `data/sources.json` | Sources, access dates and the 66 documented gaps |
| `data/canon.json` | 26 works with contributions, limitations and evidence level |
| `data/prespec.json` | Hypotheses, signs and the kill rule fixed before the analysis |
| `data/raw/` | Inputs, as collected |
| `data/snapshots/` | Recurring price, exchange-rate and pricing-page snapshots (written by the scheduled workflow) |
| `scripts/` | Analysis, rendering, site build and verification |
| `docs/` | Static website (GitHub Pages) |
| `PUBLIC_AUDIT.md` | Replication audit: checks, failures, gaps |

## Replicate

Use Python 3.11 or later. After installing the dependencies, the rebuild runs offline.

```
python -m pip install -r requirements.txt
python scripts/build_sources.py
python scripts/run_analysis.py      # panel, results, figures, paper
python scripts/build_site.py        # docs/
python scripts/verify_site.py       # site equals the paper and data; leak and size checks
```

`python scripts/run_analysis.py --urls` re-tests every source link. `python -I scripts/check_note8.py <saved-filing.html>` compares the paper's Anthropic figures with a copy of the S-1/A saved from sec.gov.

The Stack Overflow extractor verifies all three CSVs against the Git LFS hashes at [the pinned survey revision](https://github.com/StackExchange/Survey/tree/9dd5c163b7ec09ce5503f711c37a99dbd80ff3c7/packages/archive). It pools individual responses under a common country name before taking medians. To use local files, pass `--local DIR` with `r24.csv`, `r25.csv` and `r26.csv`.

Run `python -B -m unittest discover -s tests` to check survey pooling, the 54-country comparison, incomplete inputs and the bibliography offline.

## Film

[Watch *For whom?* with the transcript](https://vinicius-pi.github.io/bui-wp001/#film). The [two MP4 cuts](https://github.com/vinicius-pi/bui-wp001/releases/tag/for-whom-v1) are hosted separately from the site. The browser requests one cut when you press Play.

For a local copy, run `python scripts/preview_site.py ../preview for-whom-wide.mp4 for-whom-phone.mp4` with the two files. Open the resulting `index.html`. Use a fresh directory outside this repository.

## Recurring snapshots

`scripts/snapshot_prices.py` (standard library only) records OpenAI's public checkout prices and stated tax for every country in the panel, same-day exchange rates, and the text of eight public pricing pages. For each plan it computes the tax-inclusive price as a share of monthly GDP per head and counts countries above 2%. `.github/workflows/quarterly_snapshot.yml` runs it weekly on GitHub-hosted runners, with daily runs from 18 to 25 January and from 25 February to 15 March, and commits the results to `data/snapshots/`. The quarterly index is the last snapshot of each quarter.

## Licence

Text, figures and data: CC BY 4.0. Code: MIT. See `LICENSE`. Third-party data in `data/raw/` remain under their publishers' terms, listed in `data/sources.json`.

## Cite

```
@techreport{bui2026secondwall,
  title       = {{The Second Wall: AI Subscription Prices, Skilled Wages and the Politics of Access in 23 Countries}},
  author      = {{Bureau for Universal Intelligence}},
  institution = {Bureau for Universal Intelligence},
  type        = {Working Paper},
  number      = {001},
  year        = {2026},
  month       = dec
}
```
