---
title: "The Second Wall: AI Subscription Prices, Skilled Wages and the Politics of Access in 23 Countries"
author: "Bureau for Universal Intelligence"
series: "Working Paper No. 001"
date: "25 December 2026"
bibliography: BUI_WP001.bib
---

# The Second Wall: AI Subscription Prices, Skilled Wages and the Politics of Access in 23 Countries

**Bureau for Universal Intelligence, Working Paper No. 001. 25 December 2026.**

## Abstract

ChatGPT Plus lists at a median of ${{price_income_elasticity.ChatGPT Plus.median_usd|.0f}} across {{wide_n}} countries. The local checkout price comes to {{D.USA.pwr_plus_dev_pct|.2f}}% of a month's median developer pay in the United States, {{D.IND.pwr_plus_dev_pct|.1f}}% in India and {{D.NGA.pwr_plus_dev_pct|.1f}}% in Nigeria. For the $200 Pro tier the corresponding shares of monthly gross pay are {{D.USA.pwr_pro200_dev_pct|.1f}}%, {{D.IND.pwr_pro200_dev_pct|.0f}}% and {{D.NGA.pwr_pro200_dev_pct|.0f}}%.

Of the 23 countries in the wage comparison, {{T.H1.n}} have data on Claude usage. The rank correlation between the share of pay needed for Plus and Claude usage per head is {{T.H1.rho|.2f}}. After accounting for GDP per capita, the correlation is {{T.H1.partial_given_gdp|.2f}}. National income also predicts requests for cheaper access and for safer AI at least as well as the price-to-wage ratio does. I cannot isolate a price effect.

Across {{E2_builders_lower_prices.all.n|,}} published interviews with Claude users, people who last used AI for software or automation were {{E2_builders_lower_prices.all.mh_rd_pp|.1f}} percentage points more likely to ask for lower prices than other users in the same country. In countries with GDP per capita below $13,000, English-language respondents asking for lower prices mentioned regional pricing {{REGPUB|.1f}} times as often as public provision or free access for everyone. Both comparisons are exploratory.

## 1. The question

I'm a law student in Brazil. I use AI to write, do research and build software, including the site where this paper appears. I wanted to know what the same tools would cost me if I lived in the United States.

On 25 December 2026, a month of ChatGPT Pro cost ${{D.BRA.pro200_checkout_usd|.2f}} here at the day's exchange rate. The US checkout price was ${{D.USA.pro200_checkout_usd|.0f}}. Measured in hours of work, the comparison goes the other way. At the median gross rate of pay for a software developer, a month of Pro took {{D.BRA.pro200_hours_of_dev_work|.1f}} hours in Brazil and {{D.USA.pro200_hours_of_dev_work|.1f}} hours in the United States.

There's a catch in using a developer's pay to answer my own question. A student can write software every day without earning a developer's salary. I chose that benchmark because it lets me compare people doing broadly similar work across countries. It tells me very little about a student's budget.

Oh compares a $20 subscription with per-capita income and finds a gap from 0.65% in the median high-income economy to 29% in the median low-income one [@oh2026localised]. Popescu-Apreutesei and Iosupescu calculate hours of work for 43 OECD and EU countries. Their AI Hours measure uses modelled net earnings for a single, childless employee at the national average wage [@popescu2026aihours]. My 23-country comparison uses surveyed median gross developer pay. Comparing those hours directly would mix differences in occupation with differences in tax treatment.

Buying the first subscription gets a developer through one barrier. ChatGPT Plus includes a coding agent, but it limits how much work the agent can do [@openai2026pricing; @openai2026limits]. When the allowance runs out, the developer can wait, switch tools or pay for more use. The cost of that last option is what I call the second wall.

How much that upgrade matters depends on the alternatives. Bergemann, Bonatti and Smolin explain why a seller of tokens might offer a menu of subscriptions [@bergemann2026menu]. On the API market, where a buyer can pay by the token, Demirer and co-authors find that open models cost 90% less than comparable closed ones [@demirer2025emerging].

A country where subscriptions are cheap relative to pay is also likely to have other advantages. High-income countries already host 77% of global colocation data-centre capacity [@worldbank2025dptr]. The IMF's model projects more than twice the growth gain from AI in advanced economies as in low-income countries [@cerutti2025gap].

Before collecting the data, I decided to test whether knowing the local subscription price and the local wage would tell me more about usage than knowing GDP per capita alone.

The interviews let me ask a second question. The UN Secretary-General has recommended a fund with initial commitments of about $3 billion over two to four years [@unsg2026challenges]. OpenAI has proposed a "Right to AI" [@openai2026industrial]. Anthropic has discussed AI levies, digital dividends and sovereign wealth funds in the event of severe labour-market disruption [@anthropic2026framework]. When users tell an AI company that its product costs too much, how often do they ask for a public remedy?

## 2. Data and method

### 2.1 Data

**Prices.** OpenAI's pricing page reads a public configuration file for each country [@openai2026pricing]. On 25 December 2026 I collected the monthly price, currency and tax treatment of each tier in {{wide_n}} countries. Where the file says tax is added at checkout and gives a rate, I add it. If the rate is missing, I leave the listed price unchanged. The panel gives a separate estimate using statutory tax rates where available. Local prices are converted at that day's market rate [@erapi2026]. Claude and Google prices come from Apple storefronts and Google's country pages and serve as cross-checks.

**Skilled pay.** I pooled responses from employed professional developers in the 2024, 2025 and 2026 Stack Overflow surveys [@stackoverflow2024; @stackoverflow2025; @stackoverflow2026]. For each country I divided median annual gross compensation by twelve. I used the survey's nominal US dollar amounts. Pooled samples run from {{D.USA.dev_wage_n_2024_2026|,}} in the United States to {{D.MDG.dev_wage_n_2024_2026}} in Madagascar. Madagascar, Ethiopia ({{thin_pay.countries.ETH}}) and Saudi Arabia ({{thin_pay.countries.SAU}}) fall below 30 and are marked † in Table 1 and Figure 1. I also use the ILO's average gross monthly earnings of professionals, ISCO-08 major group 2 [@ilostat2026]. The two measures rank the {{rho_dev_vs_professional_wage.n}} countries almost identically (Spearman ρ = {{rho_dev_vs_professional_wage.rho|.2f}}). In Nigeria the median pay reported by developers is several times the average for the wider group of professionals.

**Usage.** The Anthropic Economic Index divides each country's share of Claude.ai conversations by its share of the world's working-age population [@anthropic2026aei]. An index of 1 means the two shares match. I use monthly observations from April 2024 to October 2026. Free, Pro and Max accounts are pooled. Ethiopia is absent.

**Interviews.** Between 29 September and 7 October 2026 Anthropic interviewed 490,074 Claude users and asked, among other things, what they would want the company to do differently [@anthropic2026halfmillion]. Anthropic published country shares for the full sample and released 187,098 transcripts [@anthropic2026transcripts]. The published "access" category includes requests for features and higher limits. For the country comparison I use its narrower category of requests motivated mainly by cost, alongside requests for safer development. For the individual comparison I use requests for lower prices in the transcripts. I could match {{E2_builders_lower_prices.all.n|,}} published interviews to a country.

**Payment.** I could find no country breakdown of the share of users paying for ChatGPT. The closest evidence comes from the nine-country Reuters Institute survey [@reuters2026genai], UK bank and card records [@datta2026whopays], and reported global totals.

### 2.2 Separating price from income

Suppose OpenAI charged exactly $20 everywhere. Dividing $20 by each country's median monthly developer pay would rank countries in precisely the reverse order of pay. I could get a striking correlation with usage even if nobody ever looked at the price.

In practice I divide the local checkout price by median gross monthly developer pay. The price varies so little that the example comes close. Across 23 countries the rank correlation between the Plus price-to-wage ratio and GDP per capita is {{rho_pwr_vs_gdp|.2f}}.

Income also tells us something about the supply of software jobs, schooling, bandwidth and electricity. Mousa estimates that about 600 million people in sub-Saharan Africa lack electricity [@Mousa2026Leapfrog]. I set a rule in advance. If GDP per capita alone correlates at least as strongly with an outcome as the price-to-wage ratio does, I treat the separate effect of price as unidentified.

I expected countries with a higher ratio to have less Claude usage per head (H1), more requests for access on cost grounds (H2) and fewer requests for safer AI (H3). I also expected coding to account for a larger share of the remaining use (H4). I calculated Spearman rank correlations and permutation p-values using 20,000 draws. I applied the Holm correction across the four tests, using 0.05 as the threshold for support. I also recalculated each correlation leaving out one country at a time and computed partial rank correlations to account for income.

The plan left two choices open. I took the latest available month, October 2026, and used the cost category for H2. Table 2 reports two other readings of H2. The choice of month turns out to matter for H4. Only the four primary tests were specified in advance. I treat the additional analyses as exploratory. The original plan and amendments are in `data/prespec.json`. I added the small-sample checks after seeing the results.

### 2.3 How many users actually pay?

The figure I wanted was the share of weekly ChatGPT users in each country who pay for their own subscription. The closest I could get was a pair of global totals. On 2 December 2026 OpenAI told reporters it had 1.2 billion weekly users and more than 100 million paying subscribers [@techcrunch2026payers]. I could confirm the weekly figure on the company's site [@openai2026wallet]. The subscriber count comes from press reports and includes businesses [@techish2026payers].

Table 3 asks what would be possible with exactly 100 million payers. Dividing by 1.2 billion gives {{bounds.global_average|.1%}}. Even that calculation treats every subscription as belonging to a different weekly user. It cannot tell us how many people pay out of their own pockets. I also ran the calculation with 120 million payers ({{bounds.global_average_120m|.0%}}). I chose that figure because OpenAI reported in September 2026 that more than nine in ten weekly users of its products had free access [@openai2026impact]. The dates and product coverage differ, so both totals are scenarios.

To distribute the 1.2 billion users across countries, I used Microsoft's Q1 2026 estimates of generative AI use among 15–64-year-olds and World Bank population data for the same age group [@microsoft2026q1; @worldbank2026wdi]. I assigned each of {{bounds.economies}} supported economies the same share of ChatGPT users as its share of estimated AI users across those economies. The choice of quarter may matter. Microsoft's Q2 report puts the North–South gap in adoption at 12.6 percentage points, up from 10.6 in late 2025 [@microsoft2026diffusion].

India illustrates the calculation. It accounts for {{bounds_india_11pct.india_share_used|.0%}} of estimated AI users. Even if all 100 million paying subscribers were in India, at most {{bounds.by_country.IND.upper_no_assumption|.0%}} of its estimated ChatGPT users would pay. For nearly every other country the same calculation gives an uninformative ceiling of 100%. Without any restriction on where payers live, the lower bound for each country in the panel is zero.

Now suppose the share paying never falls as GDP per capita rises. If a given share pays in India, at least that share must pay in every richer country. Dividing 100 million by the estimated number of ChatGPT users in India and all richer countries puts the Indian ceiling at {{bounds.by_country.IND.upper_monotone|.1%}}. Applying the same rule gives {{bounds.by_country.NGA.upper_monotone|.1%}} for Nigeria and {{bounds.by_country.BRA.upper_monotone|.1%}} for Brazil.

OpenAI reported more than 100 million weekly ChatGPT users in India on 18 February 2026 and more than 900 million worldwide on 27 February [@openai2026indiausers; @openai2026worldusers]. Dividing the two thresholds gives about 11%. The dates differ and both counts are lower limits, so the actual share remains unknown. Giving India 11% of users and distributing the rest proportionally raises the first ceiling to {{bounds_india_11pct.upper_no_assumption|.0%}}. The second barely moves, to {{bounds_india_11pct.upper_monotone|.1%}}.

**Table 3. Upper bounds on the share of weekly ChatGPT users who pay, by country**

{{TABLE3}}

*The first numeric column estimates users of any generative AI service. The next three columns use each country's share of that total to allocate ChatGPT users. “Income-monotone” means the share paying never falls as income rises. The last column reports separate measures of payment for AI from the Reuters Institute, UK bank records, US card records and Bitkom [@reuters2026genai; @datta2026whopays; @lds2026nber; @bitkom2026]. Their sample populations differ. NA means no estimate was available.*

The assumption behind the second ceiling looks doubtful in Argentina. In the Reuters survey, 10% of Argentine adults said they had personally paid for AI, twice the British share. Yet Plus cost {{reuters.ARG.plus_pct_monthly_gdp_pc|.1f}}% of monthly GDP per head in Argentina and {{reuters.GBR.plus_pct_monthly_gdp_pc|.1f}}% in Britain. Across the nine countries the rank correlation between income and the share paying was {{reuters_rho_income.rho|.2f}} (p = {{reuters_rho_income.p|.2f}}). Argentina was the poorest country surveyed and the only one in Latin America.

The survey asks adults about paying for AI generally. The bounds concern weekly ChatGPT users, so the survey cannot directly test the assumption. Even estimates for the same country depend on how payment is recorded. In the United States, 13% of adults reported paying in the survey, against 2.9% in a study using card records [@lds2026nber]. In Britain the survey and bank estimates were both about 5%.

## 3. Subscription prices, wages and usage

### 3.1 A flat price list

Figure 2 compares list prices with GDP per capita. Across countries, the fitted price of Plus rises by only {{price_income_elasticity.ChatGPT Plus.elasticity|.2f}}% for each 1% of national income per head. Of {{wide_n}} countries, {{price_income_elasticity.ChatGPT Plus.n_usd_priced}} are simply billed in dollars. The income elasticity of the Plus price is {{price_income_elasticity.ChatGPT Plus.elasticity|.3f}} (standard error {{price_income_elasticity.ChatGPT Plus.se|.3f}}). For the $200 tier it is {{price_income_elasticity.ChatGPT Pro 200.elasticity|.3f}}, and for the $100 and $500 tiers about {{price_income_elasticity.ChatGPT Pro 500.elasticity|.2f}}. Go, which may carry advertising, has an elasticity of {{price_income_elasticity.ChatGPT Go.elasticity|.2f}} and a range from ${{price_income_elasticity.ChatGPT Go.min_usd|.2f}} to ${{price_income_elasticity.ChatGPT Go.max_usd|.2f}}.

Take two countries whose incomes per head differ by a factor of ten. The fitted prices in the poorer country are about 9% lower for Plus and 29% lower for Go. At checkout, Plus costs more than 2% of monthly GDP per head in {{two_percent_line.ChatGPT Plus.above_2pct}} of {{two_percent_line.ChatGPT Plus.countries}} countries, Go in {{two_percent_line.ChatGPT Go.above_2pct}} and the $200 tier in {{two_percent_line.ChatGPT Pro 200.above_2pct}}. I use 2% for comparison only. The Broadband Commission's affordability target for entry-level broadband divides by monthly gross national income per capita and covers low- and middle-income countries [@broadbandcommission2018target2].

![Figure 2. ChatGPT list price against income](../figures/fig2_price_vs_income.svg)

The most expensive Plus list price in the sample is Colombia's. The local price of 99,900 pesos converts to ${{D.COL.plus_list_usd|.2f}}, above the list prices in Hungary, Denmark and Britain. The Philippines, Canada and Brazil are among the cheapest. A peso price left unchanged as the exchange rate moved could produce the Colombian result. A single day's prices cannot tell me whether that happened. In a study of US retailers, DellaVigna and Gentzkow estimate that the median chain gave up $16 million a year in profit by charging nearly uniform prices [@dellavigna2019uniform].

The cheaper Go plan excludes the stronger GPT-5.6 Sol model and offers only limited access to the Codex coding agent [@openai2026go]. The tier whose price varies most with income also offers the least access to the coding agent among the paid plans. Anthropic's price list has no paid tier below Pro [@anthropic2026plans].

### 3.2 Two walls

A month of Plus in Nigeria takes {{D.NGA.plus_hours_of_dev_work|.1f}} hours of median gross developer pay. That's almost what it takes to buy the $200 Pro plan in Brazil ({{D.BRA.pro200_hours_of_dev_work|.1f}} hours). The Nigerian checkout price for Plus is ${{D.NGA.plus_checkout_usd|.2f}}.

**Table 1. ChatGPT prices as a share of one month's median gross developer pay**

{{TABLE1}}

*Pay is the pooled 2024–2026 Stack Overflow median in nominal US dollars before tax. A dagger marks fewer than 30 pay responses in Madagascar (n = {{thin_pay.countries.MDG}}), Ethiopia (n = {{thin_pay.countries.ETH}}) and Saudi Arabia (n = {{thin_pay.countries.SAU}}). Read their rows as rough indications only. The last column uses ILO average gross monthly earnings of professionals in the latest survey year, 2017 to 2025 depending on country. Singapore is a median for full-time residents. Morocco has no ILO series and Madagascar's is excluded because it falls below the statutory minimum wage. Checkout prices include tax where OpenAI's file states a rate.*

![Figure 1. Price as a share of monthly developer pay](../figures/fig1_price_to_developer_pay.svg)

Plus costs a median Brazilian developer {{D.BRA.pwr_plus_dev_pct|.2f}}% of monthly pay and an Indian one {{D.IND.pwr_plus_dev_pct|.1f}}%. In working time, that is {{D.IND.plus_hours_of_dev_work|.1f}} hours a month in India, {{D.BRA.plus_hours_of_dev_work|.1f}} in Brazil and {{D.USA.plus_hours_of_dev_work|.1f}} in the United States, assuming 40 hours a week for 52 weeks a year. In Indonesia the figure is {{D.IDN.plus_hours_of_dev_work|.1f}} hours.

The last column switches from developers in the Stack Overflow survey to professionals in the ILO series. Plus then takes {{D.NGA.pwr_plus_professional_pct|.0f}}% of the average Nigerian professional's pay, {{D.EGY.pwr_plus_professional_pct|.0f}}% of the Egyptian's and {{D.PAK.pwr_plus_professional_pct|.0f}}% of the Pakistani's. Part of the difference may come from who answers an English-language developer survey.

To see the cost of higher limits, keep the pay measure fixed and move across the Pro columns. The $100 tier takes {{D.USA.pwr_pro100_dev_pct|.1f}}% of median monthly developer pay in the United States, {{D.IND.pwr_pro100_dev_pct|.0f}}% in India and {{D.NGA.pwr_pro100_dev_pct|.0f}}% in Nigeria. The $200 tier takes {{D.USA.pwr_pro200_dev_pct|.1f}}% of median monthly developer pay in the United States, {{D.BRA.pwr_pro200_dev_pct|.1f}}% in Brazil, {{D.IND.pwr_pro200_dev_pct|.0f}}% in India, {{D.IDN.pwr_pro200_dev_pct|.0f}}% in Indonesia and {{D.NGA.pwr_pro200_dev_pct|.0f}}% in Nigeria. The $500 tier costs {{D.NGA.pwr_pro500_dev_pct|.0f}}% of monthly developer pay in Nigeria and {{D.NPL.pwr_pro500_dev_pct|.0f}}% in Nepal.

One Nigerian respondent in the software and automation group gave both figures in a single answer [@anthropic2026transcripts]. "Anthropic $20 plan is #33500 here in Nigeria. My salary monthly is roughly above #45,000."

An assistant professor in Egypt reported earning 11,000 Egyptian pounds and said they could not pay "for the full version every month". An Indian respondent paying ₹2,000 a month said it was 10% of their salary. A Brazilian, writing about the larger plans, said the 20x tier could take more than 20% of a well-paid developer's salary. A teacher in Cameroon said a monthly plan "costs a quarter of my salary" in the report's translation from French [@anthropic2026halfmillion]. Most of these examples come from people asking for lower prices. I have no way to estimate from them how common those bills are.

### 3.3 Token limits across languages

I took translations of the same sentences from FLORES-200 and counted the tokens in each language with two OpenAI encodings [@flores2022; @tiktoken2026]. With `o200k`, Hindi needs {{D.IND.tokens_vs_english_o200k|.2f}} times the English count, Urdu {{D.PAK.tokens_vs_english_o200k|.2f}}, Arabic {{D.EGY.tokens_vs_english_o200k|.2f}}, Portuguese {{D.BRA.tokens_vs_english_o200k|.2f}} and Amharic {{D.ETH.tokens_vs_english_o200k|.2f}}. The earlier encoding, `cl100k`, gave ratios of {{D.IND.tokens_vs_english_cl100k|.1f}} for Hindi and {{D.EGY.tokens_vs_english_cl100k|.1f}} for Arabic, in line with the penalties reported by Petrov and co-authors and by Ahia and co-authors in 2023 [@petrov2023unfairness; @ahia2023cost]. Yoruba uses the Latin alphabet and still takes 2.13 times as many tokens as English under `o200k`.

A longer prompt costs a subscriber nothing extra if it fits inside the allowance. It matters when the next request would take the user over the limit. OpenAI counts tokens towards shared ChatGPT and Codex limits [@openai2026limits]. The same difference also affects how much text fits in a context window and what an API customer pays for input. I could not repeat the count for Claude without an API account. Anthropic reports that its tokenizer from version 4.7 onwards produces about 30% more tokens for the same text [@anthropic2026tokenizer].

### 3.4 Pre-specified tests

**Table 2. Pre-specified hypotheses**

{{TABLE2}}

*Spearman rank correlations. H1 and H4 use October 2026 usage data and exclude Ethiopia. H2 and H3 use interviews from 29 September to 7 October 2026. All four use December 2026 prices. Other readings of H2 give ρ = {{H2_alt_access.rho|.2f}} for the published access share (n = {{H2_alt_access.n}}) and {{H2_alt_lower_prices_public.rho|.2f}} for asking for lower prices in public interviews. The Holm column adjusts permutation p-values for four tests. Madagascar (n = {{thin_pay.countries.MDG}}), Ethiopia ({{thin_pay.countries.ETH}}) and Saudi Arabia ({{thin_pay.countries.SAU}}) have fewer than 30 pay responses. Without them the first ρ column reads {{thin_pay.prespecified_rho.H1.rho|.2f}}, {{thin_pay.prespecified_rho.H2.rho|.2f}}, {{thin_pay.prespecified_rho.H3.rho|.2f}} and {{thin_pay.prespecified_rho.H4.rho|.2f}} (n = {{thin_pay.prespecified_rho.H1.n}}).*

Three of the four correlations have the sign I expected and survive adjustment for multiple tests. Where Plus takes a larger share of developer pay, Claude use per head is lower (ρ = {{T.H1.rho|.2f}}). Interviewees in those countries complain about cost more (ρ = {{T.H2.rho|.2f}}) and ask for safety less (ρ = {{T.H3.rho|.2f}}). All three signs hold when I omit each country in turn. Replacing developer pay with the ILO's professional earnings gives {{professional_wage_version.H1.rho|.2f}}, {{professional_wage_version.H2.rho|.2f}} and {{professional_wage_version.H3.rho|.2f}}.

The correlation for Claude usage goes from {{T.H1.rho|.2f}} to {{T.H1.partial_given_gdp|.2f}} once I account for GDP per capita. The partial correlations for cost and safety requests are {{T.H2.partial_given_gdp|.2f}} and {{T.H3.partial_given_gdp|.2f}}. None is statistically distinguishable from zero in this sample.

In the reverse calculation, income retains partial correlations of {{T.H1.partial_gdp_given_pwr|.2f}}, {{T.H2.partial_gdp_given_pwr|.2f}} and {{T.H3.partial_gdp_given_pwr|.2f}} after accounting for the price-to-wage ratio. Income alone does at least as well on all three outcomes. Under the rule in Section 2.2, I cannot attribute any of the three patterns to the subscription price.

![Figure 3. Cost complaints and safety requests against income](../figures/fig3_cost_and_safety_vs_income.svg)

Across {{E4_wide.H1.n_wage}} countries with at least ten developer pay responses, the ratio's partial correlation with usage after accounting for income is {{E4_wide.H1.partial_pwr_given_gdp|.2f}} (p = {{E4_wide.H1.p_partial|p}}). In a regression of cost complaints on log income, adding the log price of Plus gives an imprecise estimate (coefficient {{E1_cost_share.gdp_plus.ln_plus_price.b|.2f}}, p = {{E1_cost_share.gdp_plus.ln_plus_price.p|p}}, n = {{E1_cost_share.gdp_plus.n}}).

The choice of measure matters for one result. With log income in the equation, the log price-to-wage ratio predicts cost complaints across {{E1b_cost_share_skilled_wage.both.n}} countries (coefficient {{E1b_cost_share_skilled_wage.both.ln_pwr_dev.b|.2f}}, p = {{E1b_cost_share_skilled_wage.both.ln_pwr_dev.p|p}}). The rank version of the same test gives a partial correlation of only {{E4_wide.H2.partial_pwr_given_gdp|.2f}}. I would want to see this finding hold up under both methods before relying on it.

The fourth prediction failed its test in October 2026. The share of Claude use devoted to coding had little relation to the ratio (ρ = {{T.H4.rho|.2f}}, Holm p = {{T.H4.p_holm|p}}). India's share was {{D.IND.claude_coding_share_pct_2026_10|.0f}}% against {{D.USA.claude_coding_share_pct_2026_10|.0f}}% in the United States. I had based that prediction on Anthropic's September 2025 report, which found that over half of Indian usage was coding [@anthropic2025uneven]. Within the current release, which applies one method to every month, the correlation was {{E8_coding_over_time.2025-08.rho|.2f}} in August 2025, when India stood at {{E8_coding_over_time.2025-08.IND|.0f}}%, and {{E8_coding_over_time.2026-10.rho|.2f}} in October 2026.

October was an unusual month. The monthly correlation was negative from April to August 2024, turned positive that autumn, and from December 2024 to September 2026 stayed in the range {{E8_range.lo|.2f}} to {{E8_range.hi|.2f}}. Averaging the twelve months before October gives ρ = {{E8_coding_12m_to_sep_2026.rho|.2f}}, and {{E8_coding_12m_to_sep_2026.partial_given_gdp|.2f}} once income is held fixed. Using that longer window would have brought the coding result into line with the other three.

I also checked whether desktop use was higher in countries where Plus takes more of a month's pay. StatCounter's desktop share of web traffic [@statcounter2026] has no relation to the ratio (ρ = {{DESK_PWR|.2f}}) and is, if anything, negatively related to coding share (ρ = {{DESK_COD|.2f}}). That measure covers all browsing, so it tests the claim only loosely.

### 3.5 Change over time

I have one day's prices and more than two years of monthly usage data. Between October 2025 and October 2026 the usage index rose {{E5_change.change_pct.SAU|.0f}}% in Saudi Arabia, {{E5_change.change_pct.ARG|.0f}}% in Argentina, {{E5_change.change_pct.BRA|.0f}}% in Brazil and {{E5_change.change_pct.PAK|.0f}}% in Pakistan. It fell {{E5_change.change_pct.KEN_abs|.0f}}% in Kenya, {{E5_change.change_pct.NGA_abs|.0f}}% in Nigeria and {{E5_change.change_pct.USA_abs|.0f}}% in the United States, where the fall partly reflects growth elsewhere because the index is relative. The change has little correlation with the ratio (ρ = {{E5_change.rho_pwr_vs_log_change|.2f}}, n = {{E5_change.n}}).

Brazil's index went from {{E5_change.series.BRA.2025-01|.2f}} in January 2025 to {{E5_change.series.BRA.2026-10|.2f}} in October 2026 on a scale where 1 represents usage proportional to the working-age population. Without a price history I cannot say how much of the increase coincided with a change in price.

For India I could date one change in billing. Anthropic introduced rupee prices in mid-July 2026, starting at ₹2,000 with tax included [@businesstoday2026india]. The index averaged {{india_rupee_price_july_2026.pre_mean|.2f}} over the three months before July and {{india_rupee_price_july_2026.post_mean|.2f}} over the three months from August. With no comparison group, and with free ChatGPT promotions running in the same market, this shows only that no large jump followed.

## 4. Who asks for lower prices?

A developer who repeatedly runs out of tokens might be the first person to ask for a cheaper plan and the most expensive customer to serve. Before turning to the interviews, I looked at how much the companies disclose about the cost of serving that customer.

### 4.1 Why a vendor might keep prices high

**Capacity is scarce and expensive.** In the nine months to September 2026 Alphabet spent $132 billion on property and equipment and Meta $83 billion. Microsoft spent $116 billion in its fiscal year to June [@alphabet2026capex; @meta2026capex; @msft2026capex]. If every available machine is busy serving full-price customers, a discounted sale displaces a full-price one. Capital spending alone tells me little about how often that happens.

**Heavy users can cost more than they pay.** Sam Altman said in January 2025 that OpenAI was losing money on the $200 plan because people used it more than expected [@altman2025losing]. When Anthropic introduced weekly limits that July it cited one customer who had consumed tens of thousands of dollars of model usage on a $200 plan [@anthropic2025weekly]. GitHub has since moved Copilot to token-based billing, calling the old model unsustainable [@github2026billing]. A discount on unlimited use would leave the vendor exposed to exactly this risk.

**Resale.** Steam tightened its rules in 2020 after buyers used VPNs to reach cheaper regions [@steam2020vpn], and Google checks the sign-up country for YouTube Premium [@youtube2024vpn]. An intermediary can resell model access one request at a time. Anthropic reports that three laboratories used about 24,000 fraudulent accounts to generate more than 16 million exchanges with Claude, and that one proxy network ran over 20,000 such accounts at once [@anthropic2026distill]. In China, resellers offer Claude at as little as 10% of the official price [@chinatalk2026tokens]. The account counts illustrate the scale of the networks. How much of a regional discount resellers would capture remains unknown.

**Buyers compare prices.** A vendor may resist a discount in one country if it expects customers elsewhere to demand the same terms. Dubois, Gandhi and Vasserman estimate the effect of formally linking prices for medicines. In their model, tying American prices to foreign ones would raise foreign prices far more than it cut American ones [@dubois2022bargaining]. I know of no equivalent estimate for AI subscriptions.

**Customers can wait.** Epoch estimates that the cost of a fixed level of capability falls roughly thirteenfold each year [@EmbersonRoodman2026Price]. Someone who can wait for a cheaper model may eventually do the same job for very little money.

### 4.2 What does it cost to serve one more subscriber?

Anthropic's S-1/A of 10 November 2026 reports revenue of ${{anthropic_9m_2026.usd_bn.revenue|.3f}} billion for the nine months to September 2026 and, in Note 8, a cost of revenue of ${{anthropic_9m_2026.usd_bn.cost_of_revenue|.3f}} billion [@anthropic2026s1a; @anthropic2026prospectus]. That is a gross margin of {{anthropic_9m_2026.gross_margin|.1%}}, against {{anthropic_9m_2026.gross_margin_9m_2025|.1%}} in the same months of 2025. I calculated both margins from unaudited GAAP figures. Fortune put OpenAI's compute margin on paying users at 70% in October 2025 [@fortune2025compute]. The companies use different measures. Neither figure tells me what happens when a single subscriber starts running a coding agent all day.

Anthropic's total spending on computing and infrastructure came to ${{anthropic_9m_2026.usd_bn.compute|.3f}} billion, which leaves a margin of {{anthropic_9m_2026.margin_after_all_compute|.0%}} before staff, marketing and other costs. Research and development expenses came to ${{anthropic_9m_2026.usd_bn.rnd|.3f}} billion, including some of the same computing costs. Adding those two expense figures would count part of the bill twice. Anthropic reported a GAAP operating loss of ${{anthropic_9m_2026.usd_bn.operating_loss|.3f}} billion, {{anthropic_9m_2026.operating_margin|.1%}} of revenue.

Two accounting details matter here. Subscriptions make up {{anthropic_9m_2026.subscription_share|.0%}} of revenue. The company-wide margin combines subscriptions with other lines of business. Note 8 puts "compute and infrastructure costs associated with providing free access" in sales and marketing, without giving the amount. My {{anthropic_9m_2026.gross_margin|.1%}} calculation therefore excludes the cost of free use.

With spare capacity, a new sale above the cost of serving the buyer can help pay for training. To work out whether a cheaper plan would do that, I would need to know how much its buyers use and how many would otherwise have paid full price. Section 6 uses UK transactions to put a number on the second question.

Resale can also run in unexpected directions. A reseller guide reports that Claude can cost more in Nigeria than in the United States [@cheapregions2026]. Steam attributed its retreat from local pricing in Argentina and Turkey to currency volatility [@steam2023usd].

How long a buyer can afford to wait depends on the job. Gundlach and co-authors find that while the price of a given benchmark score falls five to tenfold a year, the price of running the frontier model rises 3 to 18 times a year [@Gundlach2026Progress]. Those trends can coexist if the tasks people hand to the newest model keep getting more expensive.

### 4.3 Software work and the choice of vendor

**Requests for lower prices.** I counted someone as a “builder” if the interview tagged their last use of AI as “Software and automation” [@anthropic2026transcripts]. A teacher who used AI to write code could qualify. A programmer who last used it to plan a holiday could fall in the comparison group. Within the same country, builders asked for lower prices {{E2_builders_lower_prices.all.mh_rd_pp|.1f}} percentage points more often than others (standard error {{E2_builders_lower_prices.all.rd_se_pp|.2f}}, pooled odds ratio {{E2_builders_lower_prices.all.mh_or|.2f}}, 95% interval {{E2_builders_lower_prices.all.or_lo|.2f}} to {{E2_builders_lower_prices.all.or_hi|.2f}}, n = {{E2_builders_lower_prices.all.n|,}}).

The gap is positive in {{E2_builders_lower_prices.all.countries_positive}} of the {{E2_builders_lower_prices.all.countries_30plus}} countries with at least 30 people in each group. It is {{E2_builders_lower_prices.gdp_pc_below_13k.mh_rd_pp|.1f}} points in countries with GDP per capita under $13,000 and {{E2_builders_lower_prices.gdp_pc_13k_plus.mh_rd_pp|.1f}} points above that line. Builders also ask for higher usage limits more often. In the lower-income group, {{E2_builders_lower_prices.gdp_pc_below_13k.raw_exposed_pct|.0f}}% of builders ask for lower prices.

The interview comparison uses no wage data. Excluding the three countries with the smallest wage samples moves the estimated difference from {{thin_pay.builders_all.mh_rd_pp|.2f}} to {{thin_pay.builders_drop3.mh_rd_pp|.2f}} points (standard error {{thin_pay.builders_drop3.rd_se_pp|.2f}}, positive in {{thin_pay.builders_drop3.countries_positive}} of {{thin_pay.builders_drop3.countries_30plus}} countries). Keeping only countries with at least 30 pay responses in the wider sample gives {{thin_pay.builders_pay30.mh_rd_pp|.2f}} points, positive in {{thin_pay.builders_pay30.countries_positive}} of {{thin_pay.builders_pay30.countries_30plus}}.

![Figure 4. Builders: price requests and Chinese model use](../figures/fig4_builders.svg)

**Use of Chinese models.** The 2026 Stack Overflow survey asked respondents, professional or not, which model vendors they had used. In {{E6_chinese_vendor.n_countries}} countries with at least 25 answers, the share naming a Chinese vendor rises with the price-to-wage ratio (ρ = {{E6_chinese_vendor.rho|.2f}}). Where Plus costs at least 1% of monthly developer pay, {{E6_chinese_vendor.pooled_pct_pwr_ge_1pct|.0f}}% had used one; elsewhere, {{E6_chinese_vendor.pooled_pct_pwr_lt_1pct|.0f}}%. The first group includes just {{E6N|d}} countries, and India supplies {{E6IND|d}} of its {{E6TOT|d}} answers.

Here the price-to-wage ratio does better than income alone. Holding income fixed, the ratio keeps a partial correlation of {{E6_chinese_vendor.partial_given_gdp|.2f}} (p = {{E6_chinese_vendor.p_partial|p}}). After accounting for the ratio, the partial correlation with income is {{E6_chinese_vendor.partial_gdp_given_pwr|.2f}}. The result is similar with thresholds of 15 and 40 answers. No country with under 30 pay responses enters. The p-value is uncorrected.

Dropping price from the calculation makes almost no difference. The partial correlation for inverse pay alone, given income, is {{E6_decomposition.inverse_pay_given_income|.3f}} against {{E6_decomposition.ratio_given_income|.3f}} for the ratio. For price alone, after accounting for income and pay, the partial correlation is {{E6_decomposition.price_given_income_and_pay|.2f}} (p = {{E6_decomposition.p_price_given_income_and_pay|.2f}}). This is a comparison of countries. The survey result does not tell me whether the lower-paid people within a country are the ones choosing Chinese vendors.

Chinese models account for 67% of tokens used on OpenRouter by companies classified as being in the Global South [@cnbc2026openrouter]. Derivatives of Alibaba's Qwen made up 69% of new fine-tunes by February 2026, up from 1% two years before [@atom2026]. A respondent can use several vendors. For the more specific question of switching tools because of cost, the country association with the price-to-wage ratio largely disappears after accounting for income (partial ρ = {{E6_switched_for_cost.partial_given_gdp|.2f}}).

**Missing users.** A study of unofficial resellers found 17 "shadow APIs" used in 187 academic papers and attributed them to high prices, payment barriers and regional restrictions [@shadow2026]. The Economic Index assigns no country to conversations arriving through VPNs, proxies or data centres, so the more a country's users depend on workarounds, the smaller it looks in the vendor's own statistics. That is an inference from the published method. Its size is unknown.

**Whose preferences count?** One possible cost to a lab is the feedback it never gets from people who cannot afford the service. PRISM, which set out to be representative, still over-represents white, educated and Western raters [@prism2024], and model answers sit closest to opinion in the United States and similar countries [@goqa2023]. The link to subscription prices is missing. A study that recruits raters can have a skewed sample even if nobody pays to participate.

### 4.4 Requests for safety in the same interviews

Within countries, the odds of asking for safer AI were {{E3_lower_prices_vs_safer.mh_or|.2f}} times as high among respondents who requested lower prices as among everyone else. The estimate is similar below and above the $13,000 income threshold ({{E3_lower_prices_vs_safer_by_income.below_13k.mh_or|.2f}} and {{E3_lower_prices_vs_safer_by_income.above_13k.mh_or|.2f}}).

I repeated the comparison using requests for higher usage limits in place of requests for lower prices. The odds ratio for safety was then {{E3_benchmark_raise_limits_vs_safer.mh_or|.2f}}. Someone naming one change may simply be less likely to name a second. The software group, for instance, asks for lower prices more often and also asks for safer AI slightly more often, by {{E2c_builders_safer.mh_rd_pp|.1f}} percentage points. I would hesitate to infer how much people care about safety from which request they make first.

## 5. Who should pay for access?

### 5.1 What public money buys

The UN Secretary-General's July 2025 report floated $1 billion to $3 billion for AI capacity-building. The August 2026 report recommends about $3 billion over two to four years [@unsg2025financing; @unsg2026challenges]. I found no corresponding pledge or General Assembly decision. National programmes are further along. The IndiaAI Mission, with a budget of over ₹10,300 crore, offers more than 38,000 GPUs at ₹65 an hour [@indiaai2026]. Brazil's plan calls for R$23 billion in investment between 2024 and 2028 [@brazil2025pbia]. The European Union has opened a tender for up to seven AI gigafactories [@eurohpc2026].

A government can rent out time on a GPU without giving anyone a subscription to a coding agent. The distinction matters in the countries that Lehdonvirta, Wu and Hawkins describe as a "Compute Desert" [@lehdonvirta2024compute]. At India's subsidised rate, one month of ChatGPT Plus buys {{scale.india_gpu_hours_per_plus_month|.0f}} GPU-hours. The buyer still has to obtain a model and set it up. For a sense of scale, $3 billion would buy {{scale.plus_subscription_years_from_3bn_m|.1f}} million people one year of Plus at the US list price.

The labs' own proposals start elsewhere. OpenAI's paper calls for a baseline of capability through free or low-cost access points and commits no price [@openai2026industrial]. Anthropic's framework ties levies and dividends to unemployment, with the United States in view [@anthropic2026framework]. Neither mentions the price of its own $20 plan abroad.

### 5.2 What users asked Anthropic to do

An Indonesian respondent suggested borrowing a practice from Valve's Steam store. A respondent in India asked for "geography-specific pricing". Another reckoned that adjusting the $200 plan for purchasing power would bring the price down from ₹20,000 to ₹4,000 [@anthropic2026transcripts].

To find out how often people also asked for public provision, I searched the respondents' words in {{ENGN|,}} English-language interviews. Before running the search I predicted that people asking for lower prices would mention public provision more often than other users in the same country. After reading a sample of matches, I tightened the patterns for public provision and regional pricing. Table 4 reports both versions.

**Table 4. Requests for lower prices and other proposals in English interviews**

{{TABLE4}}

*Keyword matches in respondents' own words, English interviews only. In a manual check, about 11 of 40 matches for the broad public provision pattern were relevant, compared with 28 of 40 for the strict pattern. For regional pricing, about 34 of 40 strict matches were relevant. The within-country difference is a Mantel–Haenszel estimate in percentage points (pp), with its standard error (SE) in parentheses. The last two columns cover all respondents in each income group. The breakdown by both income and price request appears in `data/results.json`.*

The stricter search for public provision matched {{E7_governance_keywords.public_provision_strict.price_complainers.pct|.2f}}% of interviews with people asking for lower prices. That exceeds the share among others in the same country by {{E7_governance_keywords.public_provision_strict.mh_rd_pp|.2f}} percentage points (standard error {{E7_governance_keywords.public_provision_strict.mh_se_pp|.2f}}). Even the stricter search counts a request to make AI free for everyone. Someone making that request may have no view at all about who should pay for it.

Among people asking for lower prices in countries with GDP per capita under $13,000, {{E7_governance_keywords.regional_pricing_strict.poor_price_complainers.pct|.1f}}% bring up regional or country-based pricing and {{E7_governance_keywords.public_provision_strict.poor_price_complainers.pct|.1f}}% public provision. In the higher-income group the order reverses, {{E7_governance_keywords.regional_pricing_strict.rich_price_complainers.pct|.1f}}% against {{E7_governance_keywords.public_provision_strict.rich_price_complainers.pct|.1f}}%.

Basic income is mentioned by {{E7_governance_keywords.ubi.gdp_13k_plus.pct|.1f}}% of respondents in richer countries and {{E7_governance_keywords.ubi.gdp_below_13k.pct|.1f}}% in poorer ones, and slightly less by people asking for lower prices than by others. Taxing AI barely registers.

One question in the interview asked what Anthropic should do differently. That wording gave respondents a good reason to propose something Anthropic could do, such as changing its prices. I don't know what the same people would have asked of their finance minister.

### 5.3 From a customer request to a government decision

Brazil and India both account for substantial ChatGPT traffic among middle-income countries [@worldbank2025factsheet]. Both have committed public money to AI. The interviews give me no reason to attribute either decision to consumer pressure. Brazil's plan gives sovereignty and development as its reasons [@brazil2025pbia].

Kim, Tadepalli and Levine raise a different problem. In their trade model, wages can converge across countries even as the gap in total income widens. Much of the income from owning AI capital goes to richer countries [@KimTadepalliLevine2026Inequality]. A country could reach full price parity and still send its AI rents abroad.

### 5.4 Compute credits and company scrip

Altman has floated a "compute budget" for everyone on Earth [@altman2025three]. Petreski puts the value of an equal share of the world's AI computing capacity at roughly $61 to $93 per person a year. The terms of redemption matter too. In Petreski's words, "A payment that only its issuer redeems is scrip" [@petreski2026compute]. OpenAI's $200 plan comes with $200 of its own API credits [@openai2026pro], and its policy research programme offers up to $1 million in API credits [@openai2026ipage]. A compute benefit should be redeemable with any qualifying vendor, open-weight hosts included, and priced in money. A voucher redeemable at only one company guarantees that company the sale.

Greenblatt raises the opposite worry, that local and open AI will not be competitive with the large labs, so that subsidising it buys second-best capability [@Greenblatt2025Mitigating]. With a portable voucher, the holder could decide month by month whether the additional capability justifies the price. That still leaves the question of which vendors would agree to participate.

## 6. Could a cheaper plan pay for itself?

### 6.1 What a token costs

The cost of processing text depends in part on how much of a model has to run for each token. DeepSeek-V3 uses 37 billion of its 671 billion parameters per token [@DeepSeekAI2024V3]. Smaller models can also learn from larger ones. A 32-billion-parameter model distilled from DeepSeek-R1 scored 72.6% on AIME 2024 [@DeepSeekAI2025R1]. A different approach, representing weights with very few bits, let a native 1-bit model with 2 billion parameters run on a CPU at 29 milliseconds per token with 0.4 GB of memory outside its embeddings [@Ma2025BitNet].

The number of tokens required to express the same thought can change too. Training a tokenizer to narrow the gap between languages reduced inequality in token counts by up to 89% in one study [@foroutan2025parity].

On 25 December 2026, GPT-6 Luna and Claude Haiku 5.5 each listed at $0.10 per million input tokens and $0.50 per million output tokens. For Haiku, prompts above 100,000 tokens cost five times as much. At the shorter prompt length, a million input tokens cost $4 on Opus 5.6 and $8 on GPT-6.3 Astra or Fable 5.2. DeepSeek priced a million V4.1 Flash input tokens at $0.15 off-peak and $0.30 at peak times [@openai2026api; @anthropic2026pricing; @deepseek2026pricing].

### 6.2 What a coding task costs

Bai and co-authors put the average coding task performed by an agent at 2.0 million tokens, about 1,700 times a single round of reasoning [@Bai2026Agents]. For a rough comparison I priced all 2.0 million tokens as Sonnet 5.6 input. The bill ranges from ${{agentic_task.Claude Sonnet 5.6.usd_all_cached|.2f}}, if every token is a cache hit, to ${{agentic_task.Claude Sonnet 5.6.usd_all_uncached_input|.2f}}, if none is. The upper figure is {{agentic_task.Claude Sonnet 5.6.hours.USA.1|.2f}} hours of median developer pay in the United States, {{agentic_task.Claude Sonnet 5.6.hours.IND.1|.2f}} in India and {{agentic_task.Claude Sonnet 5.6.hours.NGA.1|.1f}} in Nigeria. An actual bill would depend on the mix of input, output and cache hits.

Do people use enough extra tokens when prices fall to spend more overall? Demirer and co-authors estimate short-run price elasticities just above one and see limited scope for a Jevons effect [@demirer2025emerging]. The OpenRouter study finds usage only 0.5 to 0.7% higher where prices are 10% lower, though spending on some very cheap models rises as prices fall. Average prompts have grown fourfold [@Aubakirova2026OpenRouter]. A buyer budgeting for a particular job needs both the price per token and the number of tokens the job will consume.

### 6.3 How many buyers would trade down?

The most useful clue comes from British bank accounts. Among buyers of ChatGPT Go in the UK study, 70.2% had never paid for AI before and 11.9% moved down from a dearer ChatGPT plan [@datta2026whopays]. The first group clearly brought in new money. For the remaining buyers, a past payment to an AI company tells me little about what they would have spent on ChatGPT that month.

Let *G* and *L* be the monthly prices, net of tax, of the low and standard tiers, *k* the monthly cost of serving a low-tier user, and *r* the number of buyers who trade down for each buyer who is new to the vendor's paid base. If the cost of serving a customer who switches stays the same, the low tier raises profit when *G* − *k* > *r*(*L* − *G*).

In the UK data *r* is 0.119/0.881, or 0.14, if everyone who did not trade down counts as new revenue. Counting only those who had never paid gives 0.17. Table 5 uses the first calculation. Using the second cuts the monthly budget for serving each new customer in India to ${{IND17|.2f}}.

**Table 5. What a cheap tier can afford**

{{TABLE5}}

*Monthly prices from OpenAI's checkout files, net of any included tax. Token quantities use API input list prices on 25 December 2026. Output tokens cost five times as much for these models. A list price is a benchmark for the buyer. The vendor's marginal cost is unknown.*

Before serving costs, India's break-even downgrade ratio of {{INDBREAK|.2f}} exceeds both British estimates. Under the first calculation, the monthly budget of ${{cannibalisation.IND.max_serving_cost_usd|.2f}} buys about {{cannibalisation.IND.mtok_uncached_sonnet|.1f}} million uncached Sonnet input tokens at list prices, less than half the token count of an average agentic task. This benchmark cannot establish OpenAI's marginal cost or explain why it sets Go's limits.

### 6.4 A trial of a smaller allowance

**Meter the discount.** I would start with a fixed monthly allowance. If a customer pays $2 for $5 worth of tokens, reselling them at list price would leave $3 per verified account per month. At the scale of the 20,000-account network described in Section 4, that leaves $60,000 a month before the costs of running the accounts. A related proposal by Bergemann, Bonatti and Smolin lets the buyer allocate a budget across models priced at marginal cost [@bergemann2026menu].

I'd offer a smaller allowance on a stronger model at the same price as Go and track both usage and downgrades. Either could exhaust the budget in Table 5.

A local payment method, a phone number and a work history could deter resale but also exclude legitimate users. The $3 calculation assumes one allowance per account. Alongside account pooling and proxy use, I would record how often the checks turned away a legitimate buyer.

Quarterly exchange-rate checks could flag discrepancies like Colombia's. I have no estimate of the cost of updating prices.

For a fixed set of translated sentences in FLORES, Hindi needed {{D.IND.tokens_vs_english_o200k|.1f}} times as many tokens as English and Amharic needed {{D.ETH.tokens_vs_english_o200k|.1f}} times as many. Before adjusting allowances by language, I would check how well those ratios carry over to prompts that mix code and prose.

### 6.5 If a public agency pays

I would let recipients spend a monthly balance with any participating vendor that charges the list price or less. A year of Plus for 100,000 builders is $24 million at the US list price, about {{INDSHARE|.1f}}% of the outlay of India's AI Mission. If a vendor offered the same volume of metered use off-peak at half price, the bill would fall to $12 million ({{INDSHARE_HALF|.2f}}%). I have no data on how long buyers would have to wait for spare capacity.

Anthropic's November filing describes a related choice for the company itself. Anthropic contributed 846,840,960 Class N shares to its Public Benefit Fund, equivalent to 5% of fully diluted shares on the filing's June 2026 basis. The company lists wider access for underserved communities as one possible use of its resources (p. 149). It also warns that free access could displace paid subscriptions (p. 82) [@anthropic2026s1a].

Suppose I already pay for a subscription and a public voucher covers it next month. I can follow every rule, keep the voucher to myself and leave the programme paying for exactly the access I already had. A pilot would need to count existing subscribers who switch as well as first-time buyers.

## 7. Limits of the evidence and tests for a follow-up study

### 7.1 Limitations

Anyone who stayed away from Claude because of the price is missing from the interview sample. I can count requests for a lower price among existing users. I cannot count the people the price kept out. There is also a mismatch between vendors. I use OpenAI prices in the {{wide_n}}-country analysis and Anthropic data for usage and requests. In most of the 23 countries, Claude Pro on iOS and ChatGPT Plus have similar prices, but the products, limits and routes to purchase differ.

OpenAI has run free-trial promotions of Go in India [@openai2026goindia], so Indian paid-plan counts and price responses are hard to read.

Developer pay is self-reported by people who answer a survey in English, which may favour the well paid. It is also gross. I found no comparable net series and enter net pay as missing. The three marked medians rest on fewer than 30 people. ILO earnings for Nepal date from 2017 and for Kenya from 2019. I use nominal pay because the customer has to meet the actual bill at the prevailing exchange rate. The panel also reports pay at purchasing-power parity.

A language model tagged the requests in the interviews. I searched for the policy terms in English only, which may favour wealthier or more educated respondents in countries such as India and Egypt. I made no adjustment for multiple testing in the exploratory comparisons in Sections 4 and 5.

I relied on press or analyst accounts for the ChatGPT payer count, the US card-data figure and the rupee launch date. The originals were unavailable or blocked automated access. I checked Anthropic's financial figures against Note 8 and the statement of operations in its amended registration statement, then compared them with the tables in the final prospectus. For the papers by Demirer and colleagues and by Dubois and colleagues, I relied on the abstracts.

### 7.2 What remains unknown

A developer can ask for a lower price, buy the cheaper plan when it appears and get exactly the same amount of work done. I measure the request, have fragmentary evidence about the purchase and observe nothing about the work that follows. If models priced like Luna can soon do the same jobs as today's most expensive coding agents, the price of the $200 subscription may itself become a poor measure of access.

### 7.3 What would change my mind

These are thresholds I propose for future tests. I chose them after seeing the results above.

1. **A weak response to a price cut.** A vendor launches a frontier-model plan at under 1% of median developer pay in three or more countries where Plus now costs over 2%, and paid accounts per head rise by less than 25% relative to matched countries within six months.
2. **The vendor association fades.** In the 2027 Stack Overflow data, with 40 or more countries, the partial correlation between Chinese-vendor use and inverse developer pay, given income, is below 0.15. This tests the association with pay.
3. **A weak or reversed association with payment.** Representative surveys in eight or more low- and middle-income countries find that the share of AI users who pay has a rank correlation with the price-to-wage ratio above −0.3.
4. **Too many subscribers trade down.** Transaction data from India or Brazil show more than {{INDBREAK|.2f}} or {{BRABREAK|.2f}} downgrades, respectively, for each new payer. Those are break-even ratios before the cost of serving new buyers. Including that cost lowers both thresholds if the cost of serving switchers stays the same.
5. **Public provision overtakes regional pricing.** In the next interview wave, people asking for lower prices in countries with GDP per capita under $13,000 mention public provision more often than regional pricing, by the strict patterns in the published script.
6. **A coding task becomes cheaper.** The list price of 2.0 million uncached input tokens on a then-current frontier model drops below 0.1 hours of median Nigerian developer pay. At the December 2026 Opus 5.6 rate the same input costs {{agentic_task.Claude Opus 5.6.hours.NGA.1|.1f}} hours.

The first and fourth tests are the hardest for an outsider to run. Both require information about paying accounts that the vendors could publish by country.

## 8. Conclusion

If a vendor offers a cheaper plan in Brazil, I'd ask it to publish two figures alongside new sales. What share of buyers switched from a more expensive plan? Six months later, how much had paid accounts per head grown in Brazil relative to a comparable market where the offer never appeared?

A plan could sell well simply by moving existing customers onto a lower bill. Those customers would have good reason to welcome it. Whether anyone new got in is a separate question.

I can tell you that Pro costs {{D.BRA.pro200_hours_of_dev_work|.1f}} hours of median gross developer pay in Brazil. I still can't tell you how many more people here would buy it if it cost {{D.USA.pro200_hours_of_dev_work|.1f}} hours.

## Data and code

The country panel is in `data/bui_wp001_panel.csv`. Running `scripts/run_analysis.py` on the files in `data/raw` rebuilds the panel, tables, figures and most numerical results. Some inputs and simple calculations are entered directly. See `data/sources.json` for sources, dates and gaps and `data/canon.json` for 26 literature entries.

The 26 December 2026 revision added AI Hours to the literature review. The 27 December revision clarifies the payment scenarios and cites OpenAI's February user counts directly. The statistical estimates are unchanged.

## References

{{REFERENCES}}
