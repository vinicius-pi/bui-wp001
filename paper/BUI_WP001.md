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

ChatGPT Plus lists at a median of $20 across 130 countries. The local checkout price comes to 0.16% of a month's median developer pay in the United States, 1.4% in India and 7.2% in Nigeria. For the $200 Pro tier the corresponding shares of monthly gross pay are 1.6%, 14% and 68%.

Of the 23 countries in the wage comparison, 22 have data on Claude usage. The rank correlation between the share of pay needed for Plus and Claude usage per head is −0.83. After accounting for GDP per capita, the correlation is 0.02. National income also predicts requests for cheaper access and for safer AI at least as well as the price-to-wage ratio does. I cannot isolate a price effect.

Across 186,279 published interviews with Claude users, people who last used AI for software or automation were 3.6 percentage points more likely to ask for lower prices than other users in the same country. In countries with GDP per capita below $13,000, English-language respondents asking for lower prices mentioned regional pricing 4.6 times as often as public provision or free access for everyone. Both comparisons are exploratory.

## 1. The question

I'm a law student in Brazil. I use AI to write, do research and build software, including the site where this paper appears. I wanted to know what the same tools would cost me if I lived in the United States.

On 25 December 2026, a month of ChatGPT Pro cost $177.02 here at the day's exchange rate. The US checkout price was $200. Measured in hours of work, the comparison goes the other way. At the median gross rate of pay for a software developer, a month of Pro took 13.2 hours in Brazil and 2.8 hours in the United States.

There's a catch in using a developer's pay to answer my own question. A student can write software every day without earning a developer's salary. I chose that benchmark because it lets me compare people doing broadly similar work across countries. It tells me very little about a student's budget.

Oh compares a $20 subscription with per-capita income and finds a gap from 0.65% in the median high-income economy to 29% in the median low-income one [@oh2026localised]. Popescu-Apreutesei and Iosupescu calculate hours of work for 43 OECD and EU countries. Their AI Hours measure uses modelled net earnings for a single, childless employee at the national average wage [@popescu2026aihours]. My 23-country comparison uses surveyed median gross developer pay. Comparing those hours directly would mix differences in occupation with differences in tax treatment.

Buying the first subscription gets a developer through one barrier. ChatGPT Plus includes a coding agent, but it limits how much work the agent can do [@openai2026pricing; @openai2026limits]. When the allowance runs out, the developer can wait, switch tools or pay for more use. The cost of that last option is what I call the second wall.

How much that upgrade matters depends on the alternatives. Bergemann, Bonatti and Smolin explain why a seller of tokens might offer a menu of subscriptions [@bergemann2026menu]. On the API market, where a buyer can pay by the token, Demirer and co-authors find that open models cost 90% less than comparable closed ones [@demirer2025emerging].

A country where subscriptions are cheap relative to pay is also likely to have other advantages. High-income countries already host 77% of global colocation data-centre capacity [@worldbank2025dptr]. The IMF's model projects more than twice the growth gain from AI in advanced economies as in low-income countries [@cerutti2025gap].

Before collecting the data, I decided to test whether knowing the local subscription price and the local wage would tell me more about usage than knowing GDP per capita alone.

The interviews let me ask a second question. The UN Secretary-General has recommended a fund with initial commitments of about $3 billion over two to four years [@unsg2026challenges]. OpenAI has proposed a "Right to AI" [@openai2026industrial]. Anthropic has discussed AI levies, digital dividends and sovereign wealth funds in the event of severe labour-market disruption [@anthropic2026framework]. When users tell an AI company that its product costs too much, how often do they ask for a public remedy?

## 2. Data and method

### 2.1 Data

**Prices.** OpenAI's pricing page reads a public configuration file for each country [@openai2026pricing]. On 25 December 2026 I collected the monthly price, currency and tax treatment of each tier in 130 countries. Where the file says tax is added at checkout and gives a rate, I add it. If the rate is missing, I leave the listed price unchanged. The panel gives a separate estimate using statutory tax rates where available. Local prices are converted at that day's market rate [@erapi2026]. Claude and Google prices come from Apple storefronts and Google's country pages and serve as cross-checks.

**Skilled pay.** I pooled responses from employed professional developers in the 2024, 2025 and 2026 Stack Overflow surveys [@stackoverflow2024; @stackoverflow2025; @stackoverflow2026]. For each country I divided median annual gross compensation by twelve. I used the survey's nominal US dollar amounts. Pooled samples run from 10,073 in the United States to 10 in Madagascar. Madagascar, Ethiopia (17) and Saudi Arabia (29) fall below 30 and are marked † in Table 1 and Figure 1. I also use the ILO's average gross monthly earnings of professionals, ISCO-08 major group 2 [@ilostat2026]. The two measures rank the 21 countries almost identically (Spearman ρ = 0.92). In Nigeria the median pay reported by developers is several times the average for the wider group of professionals.

**Usage.** The Anthropic Economic Index divides each country's share of Claude.ai conversations by its share of the world's working-age population [@anthropic2026aei]. An index of 1 means the two shares match. I use monthly observations from April 2024 to October 2026. Free, Pro and Max accounts are pooled. Ethiopia is absent.

**Interviews.** Between 29 September and 7 October 2026 Anthropic interviewed 490,074 Claude users and asked, among other things, what they would want the company to do differently [@anthropic2026halfmillion]. Anthropic published country shares for the full sample and released 187,098 transcripts [@anthropic2026transcripts]. The published "access" category includes requests for features and higher limits. For the country comparison I use its narrower category of requests motivated mainly by cost, alongside requests for safer development. For the individual comparison I use requests for lower prices in the transcripts. I could match 186,279 published interviews to a country.

**Payment.** I could find no country breakdown of the share of users paying for ChatGPT. The closest evidence comes from the nine-country Reuters Institute survey [@reuters2026genai], UK bank and card records [@datta2026whopays], and reported global totals.

### 2.2 Separating price from income

Suppose OpenAI charged exactly $20 everywhere. Dividing $20 by each country's median monthly developer pay would rank countries in precisely the reverse order of pay. I could get a striking correlation with usage even if nobody ever looked at the price.

In practice I divide the local checkout price by median gross monthly developer pay. The price varies so little that the example comes close. Across 23 countries the rank correlation between the Plus price-to-wage ratio and GDP per capita is −0.89.

Income also tells us something about the supply of software jobs, schooling, bandwidth and electricity. Mousa estimates that about 600 million people in sub-Saharan Africa lack electricity [@Mousa2026Leapfrog]. I set a rule in advance. If GDP per capita alone correlates at least as strongly with an outcome as the price-to-wage ratio does, I treat the separate effect of price as unidentified.

I expected countries with a higher ratio to have less Claude usage per head (H1), more requests for access on cost grounds (H2) and fewer requests for safer AI (H3). I also expected coding to account for a larger share of the remaining use (H4). I calculated Spearman rank correlations and permutation p-values using 20,000 draws. I applied the Holm correction across the four tests, using 0.05 as the threshold for support. I also recalculated each correlation leaving out one country at a time and computed partial rank correlations to account for income.

The plan left two choices open. I took the latest available month, October 2026, and used the cost category for H2. Table 2 reports two other readings of H2. The choice of month turns out to matter for H4. Only the four primary tests were specified in advance. I treat the additional analyses as exploratory. The original plan and amendments are in `data/prespec.json`. I added the small-sample checks after seeing the results.

### 2.3 How many users actually pay?

The figure I wanted was the share of weekly ChatGPT users in each country who pay for their own subscription. The closest I could get was a pair of global totals. On 2 December 2026 OpenAI told reporters it had 1.2 billion weekly users and more than 100 million paying subscribers [@techcrunch2026payers]. I could confirm the weekly figure on the company's site [@openai2026wallet]. The subscriber count comes from press reports and includes businesses [@techish2026payers].

Table 3 asks what would be possible with exactly 100 million payers. Dividing by 1.2 billion gives 8.3%. Even that calculation treats every subscription as belonging to a different weekly user. It cannot tell us how many people pay out of their own pockets. I also ran the calculation with 120 million payers (10%). I chose that figure because OpenAI reported in September 2026 that more than nine in ten weekly users of its products had free access [@openai2026impact]. The dates and product coverage differ, so both totals are scenarios.

To distribute the 1.2 billion users across countries, I used Microsoft's Q1 2026 estimates of generative AI use among 15–64-year-olds and World Bank population data for the same age group [@microsoft2026q1; @worldbank2026wdi]. I assigned each of 136 supported economies the same share of ChatGPT users as its share of estimated AI users across those economies. The choice of quarter may matter. Microsoft's Q2 report puts the North–South gap in adoption at 12.6 percentage points, up from 10.6 in late 2025 [@microsoft2026diffusion].

India illustrates the calculation. It accounts for 23% of estimated AI users. Even if all 100 million paying subscribers were in India, at most 36% of its estimated ChatGPT users would pay. For nearly every other country the same calculation gives an uninformative ceiling of 100%. Without any restriction on where payers live, the lower bound for each country in the panel is zero.

Now suppose the share paying never falls as GDP per capita rises. If a given share pays in India, at least that share must pay in every richer country. Dividing 100 million by the estimated number of ChatGPT users in India and all richer countries puts the Indian ceiling at 9.5%. Applying the same rule gives 8.7% for Nigeria and 18.5% for Brazil.

OpenAI reported more than 100 million weekly ChatGPT users in India on 18 February 2026 and more than 900 million worldwide on 27 February [@openai2026indiausers; @openai2026worldusers]. Dividing the two thresholds gives about 11%. The dates differ and both counts are lower limits, so the actual share remains unknown. Giving India 11% of users and distributing the rest proportionally raises the first ceiling to 76%. The second barely moves, to 9.7%.

**Table 3. Upper bounds on the share of weekly ChatGPT users who pay, by country**

| Country | Estimated AI users, millions (ages 15–64) | No income restriction, 100M payers | Income-monotone, 100M payers | Income-monotone, 120M payers | Separate estimates of payment for AI |
|---|---:|---:|---:|---:|---|
| Madagascar | 2.1 | 100% (uninformative) | 8.4% | 10.0% | NA |
| Ethiopia | 6.0 | 100% (uninformative) | 8.5% | 10.2% | NA |
| Nigeria | 13.5 | 100% (uninformative) | 8.7% | 10.4% | NA |
| Nepal | 2.7 | 100% (uninformative) | 8.9% | 10.7% | NA |
| Pakistan | 17.3 | 100% (uninformative) | 9.0% | 10.8% | NA |
| Kenya | 3.0 | 100% (uninformative) | 9.3% | 11.2% | NA |
| India | 176.3 | 35.6% | 9.5% | 11.4% | NA |
| Egypt | 11.1 | 100% (uninformative) | 13.1% | 15.7% | NA |
| Morocco | 3.0 | 100% (uninformative) | 14.1% | 16.9% | NA |
| Indonesia | 27.5 | 100% (uninformative) | 14.4% | 17.3% | NA |
| Vietnam | 18.2 | 100% (uninformative) | 15.3% | 18.4% | NA |
| South Africa | 10.1 | 100% (uninformative) | 16.7% | 20.0% | NA |
| Colombia | 9.1 | 100% (uninformative) | 17.7% | 21.2% | NA |
| Peru | 3.8 | 100% (uninformative) | 18.2% | 21.8% | NA |
| Brazil | 28.1 | 100% (uninformative) | 18.5% | 22.1% | NA |
| Mexico | 17.9 | 100% (uninformative) | 20.6% | 24.8% | NA |
| Argentina | 6.7 | 100% (uninformative) | 22.1% | 26.5% | 10% of adults (survey) |
| Turkey | 10.2 | 100% (uninformative) | 22.9% | 27.5% | NA |
| Saudi Arabia | 8.0 | 100% (uninformative) | 26.0% | 31.2% | NA |
| UK | 18.6 | 100% (uninformative) | 46.1% | 55.3% | 5% of adults (survey); 5.1% (bank data) |
| Germany | 16.2 | 100% (uninformative) | 55.9% | 67.0% | 13% of AI users (survey) |
| United States | 69.0 | 90.9% | 80.8% | 97.0% | 13% of adults (survey); 2.9% (cards) |
| Singapore | 2.9 | 100% (uninformative) | 100% (uninformative) | 100% (uninformative) | NA |

*The first numeric column estimates users of any generative AI service. The next three columns use each country's share of that total to allocate ChatGPT users. “Income-monotone” means the share paying never falls as income rises. The last column reports separate measures of payment for AI from the Reuters Institute, UK bank records, US card records and Bitkom [@reuters2026genai; @datta2026whopays; @lds2026nber; @bitkom2026]. Their sample populations differ. NA means no estimate was available.*

The assumption behind the second ceiling looks doubtful in Argentina. In the Reuters survey, 10% of Argentine adults said they had personally paid for AI, twice the British share. Yet Plus cost 1.6% of monthly GDP per head in Argentina and 0.5% in Britain. Across the nine countries the rank correlation between income and the share paying was 0.36 (p = 0.34). Argentina was the poorest country surveyed and the only one in Latin America.

The survey asks adults about paying for AI generally. The bounds concern weekly ChatGPT users, so the survey cannot directly test the assumption. Even estimates for the same country depend on how payment is recorded. In the United States, 13% of adults reported paying in the survey, against 2.9% in a study using card records [@lds2026nber]. In Britain the survey and bank estimates were both about 5%.

## 3. Subscription prices, wages and usage

### 3.1 A flat price list

Figure 2 compares list prices with GDP per capita. Across countries, the fitted price of Plus rises by only 0.04% for each 1% of national income per head. Of 130 countries, 69 are simply billed in dollars. The income elasticity of the Plus price is 0.041 (standard error 0.005). For the $200 tier it is 0.041, and for the $100 and $500 tiers about 0.02. Go, which may carry advertising, has an elasticity of 0.15 and a range from $4.07 to $9.95.

Take two countries whose incomes per head differ by a factor of ten. The fitted prices in the poorer country are about 9% lower for Plus and 29% lower for Go. At checkout, Plus costs more than 2% of monthly GDP per head in 70 of 130 countries, Go in 26 and the $200 tier in 129. I use 2% for comparison only. The Broadband Commission's affordability target for entry-level broadband divides by monthly gross national income per capita and covers low- and middle-income countries [@broadbandcommission2018target2].

![Figure 2. ChatGPT list price against income](../figures/fig2_price_vs_income.svg)

The most expensive Plus list price in the sample is Colombia's. The local price of 99,900 pesos converts to $29.18, above the list prices in Hungary, Denmark and Britain. The Philippines, Canada and Brazil are among the cheapest. A peso price left unchanged as the exchange rate moved could produce the Colombian result. A single day's prices cannot tell me whether that happened. In a study of US retailers, DellaVigna and Gentzkow estimate that the median chain gave up $16 million a year in profit by charging nearly uniform prices [@dellavigna2019uniform].

The cheaper Go plan excludes the stronger GPT-5.6 Sol model and offers only limited access to the Codex coding agent [@openai2026go]. The tier whose price varies most with income also offers the least access to the coding agent among the paid plans. Anthropic's price list has no paid tier below Pro [@anthropic2026plans].

### 3.2 Two walls

A month of Plus in Nigeria takes 12.4 hours of median gross developer pay. That's almost what it takes to buy the $200 Pro plan in Brazil (13.2 hours). The Nigerian checkout price for Plus is $22.57.

**Table 1. ChatGPT prices as a share of one month's median gross developer pay**

| Country | Developer pay, US$/month (n) | Plus at checkout, US$ | Go | Plus | Pro 100 | Pro 200 | Pro 500 | Plus, % of professionals' pay |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| United States | 12,500 (10,073) | 20.00 | 0.06% | 0.16% | 0.8% | 1.6% | 4.0% | 0.2% |
| Singapore | 8,624 (113) | 23.09 | 0.10% | 0.27% | 1.2% | 2.7% | 6.2% | 0.4% |
| UK | 7,536 (2,899) | 25.56 | 0.12% | 0.34% | 1.5% | 3.4% | 7.5% | 0.5% |
| Germany | 6,713 (3,951) | 24.62 | 0.13% | 0.37% | 1.6% | 3.7% | 8.1% | 0.4% |
| Saudi Arabia† | 4,533 (29) | 24.00 | 0.21% | 0.53% | 2.5% | 5.3% | 12.6% | 0.8% |
| South Africa | 3,811 (311) | 22.50 | 0.22% | 0.59% | 2.7% | 5.9% | 13.6% | 2.0% |
| Argentina | 3,333 (214) | 20.00 | 0.18% | 0.60% | 3.0% | 6.0% | 15.0% | 1.9% |
| Brazil | 2,331 (1,160) | 17.69 | 0.30% | 0.76% | 4.0% | 7.6% | 19.7% | 1.5% |
| Mexico | 2,695 (317) | 23.28 | 0.21% | 0.86% | 3.7% | 8.7% | 18.4% | 2.6% |
| Colombia | 3,029 (174) | 29.18 | 0.20% | 0.96% | 3.5% | 9.6% | 17.6% | 3.1% |
| Turkey | 2,318 (325) | 24.00 | 0.26% | 1.04% | 5.2% | 10.4% | 25.9% | 1.5% |
| Peru | 2,200 (45) | 22.92 | 0.26% | 1.04% | 5.1% | 10.4% | 25.7% | 2.2% |
| India | 1,550 (2,040) | 21.51 | 0.28% | 1.39% | 7.4% | 13.8% | 36.7% | 4.9% |
| Kenya | 1,290 (67) | 20.00 | 0.39% | 1.55% | 7.8% | 15.5% | 38.8% | 6.5% |
| Morocco | 1,266 (48) | 20.00 | 0.43% | 1.58% | 7.9% | 15.8% | 39.5% | NA |
| Ethiopia† | 1,000 (17) | 20.00 | 0.50% | 2.00% | 10.0% | 20.0% | 50.0% | 11.1% |
| Vietnam | 991 (88) | 20.11 | 0.51% | 2.03% | 11.1% | 20.3% | 55.1% | 4.1% |
| Egypt | 856 (102) | 18.56 | 0.48% | 2.17% | 11.7% | 21.7% | 58.5% | 15.8% |
| Pakistan | 718 (218) | 20.61 | 0.71% | 2.87% | 14.1% | 25.1% | 70.5% | 16.2% |
| Madagascar† | 627 (10) | 20.00 | 0.80% | 3.19% | 15.9% | 31.9% | 79.7% | NA |
| Indonesia | 553 (139) | 18.94 | 0.74% | 3.43% | 18.5% | 34.3% | 92.3% | 8.1% |
| Nepal | 598 (61) | 22.60 | 0.95% | 3.78% | 18.9% | 37.8% | 94.5% | 11.2% |
| Nigeria | 315 (110) | 22.57 | 1.59% | 7.16% | 32.9% | 68.2% | 159.1% | 44.0% |

*Pay is the pooled 2024–2026 Stack Overflow median in nominal US dollars before tax. A dagger marks fewer than 30 pay responses in Madagascar (n = 10), Ethiopia (n = 17) and Saudi Arabia (n = 29). Read their rows as rough indications only. The last column uses ILO average gross monthly earnings of professionals in the latest survey year, 2017 to 2025 depending on country. Singapore is a median for full-time residents. Morocco has no ILO series and Madagascar's is excluded because it falls below the statutory minimum wage. Checkout prices include tax where OpenAI's file states a rate.*

![Figure 1. Price as a share of monthly developer pay](../figures/fig1_price_to_developer_pay.svg)

Plus costs a median Brazilian developer 0.76% of monthly pay and an Indian one 1.4%. In working time, that is 2.4 hours a month in India, 1.3 in Brazil and 0.3 in the United States, assuming 40 hours a week for 52 weeks a year. In Indonesia the figure is 5.9 hours.

The last column switches from developers in the Stack Overflow survey to professionals in the ILO series. Plus then takes 44% of the average Nigerian professional's pay, 16% of the Egyptian's and 16% of the Pakistani's. Part of the difference may come from who answers an English-language developer survey.

To see the cost of higher limits, keep the pay measure fixed and move across the Pro columns. The $100 tier takes 0.8% of median monthly developer pay in the United States, 7% in India and 33% in Nigeria. The $200 tier takes 1.6% of median monthly developer pay in the United States, 7.6% in Brazil, 14% in India, 34% in Indonesia and 68% in Nigeria. The $500 tier costs 159% of monthly developer pay in Nigeria and 95% in Nepal.

One Nigerian respondent in the software and automation group gave both figures in a single answer [@anthropic2026transcripts]. "Anthropic $20 plan is #33500 here in Nigeria. My salary monthly is roughly above #45,000."

An assistant professor in Egypt reported earning 11,000 Egyptian pounds and said they could not pay "for the full version every month". An Indian respondent paying ₹2,000 a month said it was 10% of their salary. A Brazilian, writing about the larger plans, said the 20x tier could take more than 20% of a well-paid developer's salary. A teacher in Cameroon said a monthly plan "costs a quarter of my salary" in the report's translation from French [@anthropic2026halfmillion]. Most of these examples come from people asking for lower prices. I have no way to estimate from them how common those bills are.

### 3.3 Token limits across languages

I took translations of the same sentences from FLORES-200 and counted the tokens in each language with two OpenAI encodings [@flores2022; @tiktoken2026]. With `o200k`, Hindi needs 1.57 times the English count, Urdu 1.66, Arabic 1.38, Portuguese 1.23 and Amharic 5.86. The earlier encoding, `cl100k`, gave ratios of 4.8 for Hindi and 3.0 for Arabic, in line with the penalties reported by Petrov and co-authors and by Ahia and co-authors in 2023 [@petrov2023unfairness; @ahia2023cost]. Yoruba uses the Latin alphabet and still takes 2.13 times as many tokens as English under `o200k`.

A longer prompt costs a subscriber nothing extra if it fits inside the allowance. It matters when the next request would take the user over the limit. OpenAI counts tokens towards shared ChatGPT and Codex limits [@openai2026limits]. The same difference also affects how much text fits in a context window and what an API customer pays for input. I could not repeat the count for Claude without an API account. Anthropic reports that its tokenizer from version 4.7 onwards produces about 30% more tokens for the same text [@anthropic2026tokenizer].

### 3.4 Pre-specified tests

**Table 2. Pre-specified hypotheses**

| Hypothesis (expected sign) | n | ρ with price-to-wage | Holm p | Leave-one-out range | ρ with log GDP per capita | Partial ρ, price-to-wage given GDP (p) | Partial ρ, GDP given price-to-wage |
|---|---:|---:|---:|---:|---:|---:|---:|
| H1: Claude usage per capita index (−) | 22 | −0.83 | <0.001 | −0.88 to −0.81 | 0.92 | 0.02 (0.926) | 0.70 |
| H2: Wants better access, mainly because of cost (+) | 23 | 0.85 | <0.001 | 0.83 to 0.87 | −0.88 | 0.32 (0.150) | −0.50 |
| H3: Wants safer AI (−) | 23 | −0.72 | <0.001 | −0.81 to −0.68 | 0.77 | −0.13 (0.552) | 0.40 |
| H4: Coding share of usage (+) | 22 | 0.15 | 0.501 | 0.07 to 0.32 | −0.16 | 0.02 (0.942) | −0.05 |

*Spearman rank correlations. H1 and H4 use October 2026 usage data and exclude Ethiopia. H2 and H3 use interviews from 29 September to 7 October 2026. All four use December 2026 prices. Other readings of H2 give ρ = 0.60 for the published access share (n = 23) and 0.85 for asking for lower prices in public interviews. The Holm column adjusts permutation p-values for four tests. Madagascar (n = 10), Ethiopia (17) and Saudi Arabia (29) have fewer than 30 pay responses. Without them the first ρ column reads −0.81, 0.84, −0.76 and 0.17 (n = 20).*

Three of the four correlations have the sign I expected and survive adjustment for multiple tests. Where Plus takes a larger share of developer pay, Claude use per head is lower (ρ = −0.83). Interviewees in those countries complain about cost more (ρ = 0.85) and ask for safety less (ρ = −0.72). All three signs hold when I omit each country in turn. Replacing developer pay with the ILO's professional earnings gives −0.87, 0.85 and −0.74.

The correlation for Claude usage goes from −0.83 to 0.02 once I account for GDP per capita. The partial correlations for cost and safety requests are 0.32 and −0.13. None is statistically distinguishable from zero in this sample.

In the reverse calculation, income retains partial correlations of 0.70, −0.50 and 0.40 after accounting for the price-to-wage ratio. Income alone does at least as well on all three outcomes. Under the rule in Section 2.2, I cannot attribute any of the three patterns to the subscription price.

![Figure 3. Cost complaints and safety requests against income](../figures/fig3_cost_and_safety_vs_income.svg)

Across 94 countries with at least ten developer pay responses, the ratio's partial correlation with usage after accounting for income is −0.20 (p = 0.057). In a regression of cost complaints on log income, adding the log price of Plus gives an imprecise estimate (coefficient −1.44, p = 0.217, n = 103).

The choice of measure matters for one result. With log income in the equation, the log price-to-wage ratio predicts cost complaints across 84 countries (coefficient 0.83, p = 0.007). The rank version of the same test gives a partial correlation of only 0.11. I would want to see this finding hold up under both methods before relying on it.

The fourth prediction failed its test in October 2026. The share of Claude use devoted to coding had little relation to the ratio (ρ = 0.15, Holm p = 0.501). India's share was 25% against 23% in the United States. I had based that prediction on Anthropic's September 2025 report, which found that over half of Indian usage was coding [@anthropic2025uneven]. Within the current release, which applies one method to every month, the correlation was 0.51 in August 2025, when India stood at 49%, and 0.15 in October 2026.

October was an unusual month. The monthly correlation was negative from April to August 2024, turned positive that autumn, and from December 2024 to September 2026 stayed in the range 0.39 to 0.60. Averaging the twelve months before October gives ρ = 0.48, and 0.04 once income is held fixed. Using that longer window would have brought the coding result into line with the other three.

I also checked whether desktop use was higher in countries where Plus takes more of a month's pay. StatCounter's desktop share of web traffic [@statcounter2026] has no relation to the ratio (ρ = 0.02) and is, if anything, negatively related to coding share (ρ = −0.34). That measure covers all browsing, so it tests the claim only loosely.

### 3.5 Change over time

I have one day's prices and more than two years of monthly usage data. Between October 2025 and October 2026 the usage index rose 154% in Saudi Arabia, 74% in Argentina, 45% in Brazil and 42% in Pakistan. It fell 33% in Kenya, 15% in Nigeria and 25% in the United States, where the fall partly reflects growth elsewhere because the index is relative. The change has little correlation with the ratio (ρ = −0.07, n = 22).

Brazil's index went from 0.47 in January 2025 to 1.20 in October 2026 on a scale where 1 represents usage proportional to the working-age population. Without a price history I cannot say how much of the increase coincided with a change in price.

For India I could date one change in billing. Anthropic introduced rupee prices in mid-July 2026, starting at ₹2,000 with tax included [@businesstoday2026india]. The index averaged 0.30 over the three months before July and 0.31 over the three months from August. With no comparison group, and with free ChatGPT promotions running in the same market, this shows only that no large jump followed.

## 4. Who asks for lower prices?

A developer who repeatedly runs out of tokens might be the first person to ask for a cheaper plan and the most expensive customer to serve. Before turning to the interviews, I looked at how much the companies disclose about the cost of serving that customer.

### 4.1 Why a vendor might keep prices high

**Capacity is scarce and expensive.** In the nine months to September 2026 Alphabet spent $132 billion on property and equipment and Meta $83 billion. Microsoft spent $116 billion in its fiscal year to June [@alphabet2026capex; @meta2026capex; @msft2026capex]. If every available machine is busy serving full-price customers, a discounted sale displaces a full-price one. Capital spending alone tells me little about how often that happens.

**Heavy users can cost more than they pay.** Sam Altman said in January 2025 that OpenAI was losing money on the $200 plan because people used it more than expected [@altman2025losing]. When Anthropic introduced weekly limits that July it cited one customer who had consumed tens of thousands of dollars of model usage on a $200 plan [@anthropic2025weekly]. GitHub has since moved Copilot to token-based billing, calling the old model unsustainable [@github2026billing]. A discount on unlimited use would leave the vendor exposed to exactly this risk.

**Resale.** Steam tightened its rules in 2020 after buyers used VPNs to reach cheaper regions [@steam2020vpn], and Google checks the sign-up country for YouTube Premium [@youtube2024vpn]. An intermediary can resell model access one request at a time. Anthropic reports that three laboratories used about 24,000 fraudulent accounts to generate more than 16 million exchanges with Claude, and that one proxy network ran over 20,000 such accounts at once [@anthropic2026distill]. In China, resellers offer Claude at as little as 10% of the official price [@chinatalk2026tokens]. The account counts illustrate the scale of the networks. How much of a regional discount resellers would capture remains unknown.

**Buyers compare prices.** A vendor may resist a discount in one country if it expects customers elsewhere to demand the same terms. Dubois, Gandhi and Vasserman estimate the effect of formally linking prices for medicines. In their model, tying American prices to foreign ones would raise foreign prices far more than it cut American ones [@dubois2022bargaining]. I know of no equivalent estimate for AI subscriptions.

**Customers can wait.** Epoch estimates that the cost of a fixed level of capability falls roughly thirteenfold each year [@EmbersonRoodman2026Price]. Someone who can wait for a cheaper model may eventually do the same job for very little money.

### 4.2 What does it cost to serve one more subscriber?

Anthropic's S-1/A of 10 November 2026 reports revenue of $33.242 billion for the nine months to September 2026 and, in Note 8, a cost of revenue of $4.812 billion [@anthropic2026s1a; @anthropic2026prospectus]. That is a gross margin of 85.5%, against 29.4% in the same months of 2025. I calculated both margins from unaudited GAAP figures. Fortune put OpenAI's compute margin on paying users at 70% in October 2025 [@fortune2025compute]. The companies use different measures. Neither figure tells me what happens when a single subscriber starts running a coding agent all day.

Anthropic's total spending on computing and infrastructure came to $18.808 billion, which leaves a margin of 43% before staff, marketing and other costs. Research and development expenses came to $19.240 billion, including some of the same computing costs. Adding those two expense figures would count part of the bill twice. Anthropic reported a GAAP operating loss of $1.260 billion, −3.8% of revenue.

Two accounting details matter here. Subscriptions make up 21% of revenue. The company-wide margin combines subscriptions with other lines of business. Note 8 puts "compute and infrastructure costs associated with providing free access" in sales and marketing, without giving the amount. My 85.5% calculation therefore excludes the cost of free use.

With spare capacity, a new sale above the cost of serving the buyer can help pay for training. To work out whether a cheaper plan would do that, I would need to know how much its buyers use and how many would otherwise have paid full price. Section 6 uses UK transactions to put a number on the second question.

Resale can also run in unexpected directions. A reseller guide reports that Claude can cost more in Nigeria than in the United States [@cheapregions2026]. Steam attributed its retreat from local pricing in Argentina and Turkey to currency volatility [@steam2023usd].

How long a buyer can afford to wait depends on the job. Gundlach and co-authors find that while the price of a given benchmark score falls five to tenfold a year, the price of running the frontier model rises 3 to 18 times a year [@Gundlach2026Progress]. Those trends can coexist if the tasks people hand to the newest model keep getting more expensive.

### 4.3 Software work and the choice of vendor

**Requests for lower prices.** I counted someone as a “builder” if the interview tagged their last use of AI as “Software and automation” [@anthropic2026transcripts]. A teacher who used AI to write code could qualify. A programmer who last used it to plan a holiday could fall in the comparison group. Within the same country, builders asked for lower prices 3.6 percentage points more often than others (standard error 0.15, pooled odds ratio 1.49, 95% interval 1.44 to 1.54, n = 186,279).

The gap is positive in 88 of the 107 countries with at least 30 people in each group. It is 4.4 points in countries with GDP per capita under $13,000 and 3.3 points above that line. Builders also ask for higher usage limits more often. In the lower-income group, 18% of builders ask for lower prices.

The interview comparison uses no wage data. Excluding the three countries with the smallest wage samples moves the estimated difference from 3.61 to 3.58 points (standard error 0.15, positive in 86 of 105 countries). Keeping only countries with at least 30 pay responses in the wider sample gives 3.55 points, positive in 65 of 73.

![Figure 4. Builders: price requests and Chinese model use](../figures/fig4_builders.svg)

**Use of Chinese models.** The 2026 Stack Overflow survey asked respondents, professional or not, which model vendors they had used. In 53 countries with at least 25 answers, the share naming a Chinese vendor rises with the price-to-wage ratio (ρ = 0.67). Where Plus costs at least 1% of monthly developer pay, 38% had used one; elsewhere, 21%. The first group includes just 10 countries, and India supplies 545 of its 954 answers.

Here the price-to-wage ratio does better than income alone. Holding income fixed, the ratio keeps a partial correlation of 0.35 (p = 0.011). After accounting for the ratio, the partial correlation with income is 0.03. The result is similar with thresholds of 15 and 40 answers. No country with under 30 pay responses enters. The p-value is uncorrected.

Dropping price from the calculation makes almost no difference. The partial correlation for inverse pay alone, given income, is 0.348 against 0.351 for the ratio. For price alone, after accounting for income and pay, the partial correlation is −0.12 (p = 0.39). This is a comparison of countries. The survey result does not tell me whether the lower-paid people within a country are the ones choosing Chinese vendors.

Chinese models account for 67% of tokens used on OpenRouter by companies classified as being in the Global South [@cnbc2026openrouter]. Derivatives of Alibaba's Qwen made up 69% of new fine-tunes by February 2026, up from 1% two years before [@atom2026]. A respondent can use several vendors. For the more specific question of switching tools because of cost, the country association with the price-to-wage ratio largely disappears after accounting for income (partial ρ = −0.08).

**Missing users.** A study of unofficial resellers found 17 "shadow APIs" used in 187 academic papers and attributed them to high prices, payment barriers and regional restrictions [@shadow2026]. The Economic Index assigns no country to conversations arriving through VPNs, proxies or data centres, so the more a country's users depend on workarounds, the smaller it looks in the vendor's own statistics. That is an inference from the published method. Its size is unknown.

**Whose preferences count?** One possible cost to a lab is the feedback it never gets from people who cannot afford the service. PRISM, which set out to be representative, still over-represents white, educated and Western raters [@prism2024], and model answers sit closest to opinion in the United States and similar countries [@goqa2023]. The link to subscription prices is missing. A study that recruits raters can have a skewed sample even if nobody pays to participate.

### 4.4 Requests for safety in the same interviews

Within countries, the odds of asking for safer AI were 0.31 times as high among respondents who requested lower prices as among everyone else. The estimate is similar below and above the $13,000 income threshold (0.30 and 0.30).

I repeated the comparison using requests for higher usage limits in place of requests for lower prices. The odds ratio for safety was then 0.23. Someone naming one change may simply be less likely to name a second. The software group, for instance, asks for lower prices more often and also asks for safer AI slightly more often, by 1.5 percentage points. I would hesitate to infer how much people care about safety from which request they make first.

## 5. Who should pay for access?

### 5.1 What public money buys

The UN Secretary-General's July 2025 report floated $1 billion to $3 billion for AI capacity-building. The August 2026 report recommends about $3 billion over two to four years [@unsg2025financing; @unsg2026challenges]. I found no corresponding pledge or General Assembly decision. National programmes are further along. The IndiaAI Mission, with a budget of over ₹10,300 crore, offers more than 38,000 GPUs at ₹65 an hour [@indiaai2026]. Brazil's plan calls for R$23 billion in investment between 2024 and 2028 [@brazil2025pbia]. The European Union has opened a tender for up to seven AI gigafactories [@eurohpc2026].

A government can rent out time on a GPU without giving anyone a subscription to a coding agent. The distinction matters in the countries that Lehdonvirta, Wu and Hawkins describe as a "Compute Desert" [@lehdonvirta2024compute]. At India's subsidised rate, one month of ChatGPT Plus buys 31 GPU-hours. The buyer still has to obtain a model and set it up. For a sense of scale, $3 billion would buy 12.5 million people one year of Plus at the US list price.

The labs' own proposals start elsewhere. OpenAI's paper calls for a baseline of capability through free or low-cost access points and commits no price [@openai2026industrial]. Anthropic's framework ties levies and dividends to unemployment, with the United States in view [@anthropic2026framework]. Neither mentions the price of its own $20 plan abroad.

### 5.2 What users asked Anthropic to do

An Indonesian respondent suggested borrowing a practice from Valve's Steam store. A respondent in India asked for "geography-specific pricing". Another reckoned that adjusting the $200 plan for purchasing power would bring the price down from ₹20,000 to ₹4,000 [@anthropic2026transcripts].

To find out how often people also asked for public provision, I searched the respondents' words in 93,372 English-language interviews. Before running the search I predicted that people asking for lower prices would mention public provision more often than other users in the same country. After reading a sample of matches, I tightened the patterns for public provision and regional pricing. Table 4 reports both versions.

**Table 4. Requests for lower prices and other proposals in English interviews**

| Mentioned in English interviews | Asks for lower prices | Everyone else | Within-country difference, pp (SE) | GDP per capita under $13,000 | $13,000 and over |
|---|---:|---:|---:|---:|---:|
| Regional or country-based pricing (strict) | 3.03% | 0.16% | +2.68 (0.17) | 1.02% | 0.15% |
| Same, broad pattern | 4.89% | 0.86% | +3.53 (0.22) | 2.52% | 0.63% |
| Public provision, right to AI, free for all (strict) | 1.25% | 0.45% | +0.85 (0.12) | 0.49% | 0.55% |
| Same, broad pattern | 2.91% | 1.96% | +1.11 (0.19) | 1.69% | 2.21% |
| Basic income | 0.52% | 0.92% | −0.14 (0.08) | 0.30% | 1.16% |
| Taxing AI | 0.01% | 0.06% | −0.04 (0.01) | 0.02% | 0.07% |

*Keyword matches in respondents' own words, English interviews only. In a manual check, about 11 of 40 matches for the broad public provision pattern were relevant, compared with 28 of 40 for the strict pattern. For regional pricing, about 34 of 40 strict matches were relevant. The within-country difference is a Mantel–Haenszel estimate in percentage points (pp), with its standard error (SE) in parentheses. The last two columns cover all respondents in each income group. The breakdown by both income and price request appears in `data/results.json`.*

The stricter search for public provision matched 1.25% of interviews with people asking for lower prices. That exceeds the share among others in the same country by 0.85 percentage points (standard error 0.12). Even the stricter search counts a request to make AI free for everyone. Someone making that request may have no view at all about who should pay for it.

Among people asking for lower prices in countries with GDP per capita under $13,000, 4.8% bring up regional or country-based pricing and 1.1% public provision. In the higher-income group the order reverses, 1.0% against 1.5%.

Basic income is mentioned by 1.2% of respondents in richer countries and 0.3% in poorer ones, and slightly less by people asking for lower prices than by others. Taxing AI barely registers.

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

Bai and co-authors put the average coding task performed by an agent at 2.0 million tokens, about 1,700 times a single round of reasoning [@Bai2026Agents]. For a rough comparison I priced all 2.0 million tokens as Sonnet 5.6 input. The bill ranges from $0.20, if every token is a cache hit, to $4.00, if none is. The upper figure is 0.06 hours of median developer pay in the United States, 0.45 in India and 2.2 in Nigeria. An actual bill would depend on the mix of input, output and cache hits.

Do people use enough extra tokens when prices fall to spend more overall? Demirer and co-authors estimate short-run price elasticities just above one and see limited scope for a Jevons effect [@demirer2025emerging]. The OpenRouter study finds usage only 0.5 to 0.7% higher where prices are 10% lower, though spending on some very cheap models rises as prices fall. Average prompts have grown fourfold [@Aubakirova2026OpenRouter]. A buyer budgeting for a particular job needs both the price per token and the number of tokens the job will consume.

### 6.3 How many buyers would trade down?

The most useful clue comes from British bank accounts. Among buyers of ChatGPT Go in the UK study, 70.2% had never paid for AI before and 11.9% moved down from a dearer ChatGPT plan [@datta2026whopays]. The first group clearly brought in new money. For the remaining buyers, a past payment to an AI company tells me little about what they would have spent on ChatGPT that month.

Let *G* and *L* be the monthly prices, net of tax, of the low and standard tiers, *k* the monthly cost of serving a low-tier user, and *r* the number of buyers who trade down for each buyer who is new to the vendor's paid base. If the cost of serving a customer who switches stays the same, the low tier raises profit when *G* − *k* > *r*(*L* − *G*).

In the UK data *r* is 0.119/0.881, or 0.14, if everyone who did not trade down counts as new revenue. Counting only those who had never paid gives 0.17. Table 5 uses the first calculation. Using the second cuts the monthly budget for serving each new customer in India to $1.16.

**Table 5. What a cheap tier can afford**

| Country | Go net of tax, US$ | Plus net of tax, US$ | Break-even ratio of downgrades to new buyers | Serving budget at UK downgrade rate, US$/month | Uncached input that budget buys: GPT-6 Luna / Sonnet 5.6 / GPT-6.3 Astra (million tokens) |
|---|---:|---:|---:|---:|---:|
| United States | 8.00 | 20.00 | 0.67 | 6.38 | 63.8 / 3.19 / 0.80 |
| UK | 7.46 | 21.30 | 0.54 | 5.59 | 55.9 / 2.79 / 0.70 |
| India | 3.64 | 18.22 | 0.25 | 1.67 | 16.7 / 0.83 / 0.21 |
| Brazil | 7.08 | 17.69 | 0.67 | 5.65 | 56.5 / 2.82 / 0.71 |
| Nigeria | 4.64 | 20.90 | 0.29 | 2.45 | 24.5 / 1.22 / 0.31 |

*Monthly prices from OpenAI's checkout files, net of any included tax. Token quantities use API input list prices on 25 December 2026. Output tokens cost five times as much for these models. A list price is a benchmark for the buyer. The vendor's marginal cost is unknown.*

Before serving costs, India's break-even downgrade ratio of 0.25 exceeds both British estimates. Under the first calculation, the monthly budget of $1.67 buys about 0.8 million uncached Sonnet input tokens at list prices, less than half the token count of an average agentic task. This benchmark cannot establish OpenAI's marginal cost or explain why it sets Go's limits.

### 6.4 A trial of a smaller allowance

**Meter the discount.** I would start with a fixed monthly allowance. If a customer pays $2 for $5 worth of tokens, reselling them at list price would leave $3 per verified account per month. At the scale of the 20,000-account network described in Section 4, that leaves $60,000 a month before the costs of running the accounts. A related proposal by Bergemann, Bonatti and Smolin lets the buyer allocate a budget across models priced at marginal cost [@bergemann2026menu].

I'd offer a smaller allowance on a stronger model at the same price as Go and track both usage and downgrades. Either could exhaust the budget in Table 5.

A local payment method, a phone number and a work history could deter resale but also exclude legitimate users. The $3 calculation assumes one allowance per account. Alongside account pooling and proxy use, I would record how often the checks turned away a legitimate buyer.

Quarterly exchange-rate checks could flag discrepancies like Colombia's. I have no estimate of the cost of updating prices.

For a fixed set of translated sentences in FLORES, Hindi needed 1.6 times as many tokens as English and Amharic needed 5.9 times as many. Before adjusting allowances by language, I would check how well those ratios carry over to prompts that mix code and prose.

### 6.5 If a public agency pays

I would let recipients spend a monthly balance with any participating vendor that charges the list price or less. A year of Plus for 100,000 builders is $24 million at the US list price, about 2.2% of the outlay of India's AI Mission. If a vendor offered the same volume of metered use off-peak at half price, the bill would fall to $12 million (1.08%). I have no data on how long buyers would have to wait for spare capacity.

Anthropic's November filing describes a related choice for the company itself. Anthropic contributed 846,840,960 Class N shares to its Public Benefit Fund, equivalent to 5% of fully diluted shares on the filing's June 2026 basis. The company lists wider access for underserved communities as one possible use of its resources (p. 149). It also warns that free access could displace paid subscriptions (p. 82) [@anthropic2026s1a].

Suppose I already pay for a subscription and a public voucher covers it next month. I can follow every rule, keep the voucher to myself and leave the programme paying for exactly the access I already had. A pilot would need to count existing subscribers who switch as well as first-time buyers.

## 7. Limits of the evidence and tests for a follow-up study

### 7.1 Limitations

Anyone who stayed away from Claude because of the price is missing from the interview sample. I can count requests for a lower price among existing users. I cannot count the people the price kept out. There is also a mismatch between vendors. I use OpenAI prices in the 130-country analysis and Anthropic data for usage and requests. In most of the 23 countries, Claude Pro on iOS and ChatGPT Plus have similar prices, but the products, limits and routes to purchase differ.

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
4. **Too many subscribers trade down.** Transaction data from India or Brazil show more than 0.25 or 0.67 downgrades, respectively, for each new payer. Those are break-even ratios before the cost of serving new buyers. Including that cost lowers both thresholds if the cost of serving switchers stays the same.
5. **Public provision overtakes regional pricing.** In the next interview wave, people asking for lower prices in countries with GDP per capita under $13,000 mention public provision more often than regional pricing, by the strict patterns in the published script.
6. **A coding task becomes cheaper.** The list price of 2.0 million uncached input tokens on a then-current frontier model drops below 0.1 hours of median Nigerian developer pay. At the December 2026 Opus 5.6 rate the same input costs 4.4 hours.

The first and fourth tests are the hardest for an outsider to run. Both require information about paying accounts that the vendors could publish by country.

## 8. Conclusion

If a vendor offers a cheaper plan in Brazil, I'd ask it to publish two figures alongside new sales. What share of buyers switched from a more expensive plan? Six months later, how much had paid accounts per head grown in Brazil relative to a comparable market where the offer never appeared?

A plan could sell well simply by moving existing customers onto a lower bill. Those customers would have good reason to welcome it. Whether anyone new got in is a separate question.

I can tell you that Pro costs 13.2 hours of median gross developer pay in Brazil. I still can't tell you how many more people here would buy it if it cost 2.8 hours.

## Data and code

The country panel is in `data/bui_wp001_panel.csv`. Running `scripts/run_analysis.py` on the files in `data/raw` rebuilds the panel, tables, figures and most numerical results. Some inputs and simple calculations are entered directly. See `data/sources.json` for sources, dates and gaps and `data/canon.json` for 26 literature entries.

The 26 December 2026 revision added AI Hours to the literature review. The 27 December revision clarifies the payment scenarios and cites OpenAI's February user counts directly. The statistical estimates are unchanged.

## References

- [Aubakirova2026OpenRouter] Malika Aubakirova, Alex Atallah, Chris Clark, Justin Summerville, Anjney Midha (2026). *State of AI: An Empirical 100 Trillion Token Study with OpenRouter*. arXiv / OpenRouter + a16z. <https://arxiv.org/abs/2601.10088>
- [Bai2026Agents] Longju Bai, Zhemin Huang, Huimin Zeng, Xingyao Wang, Jiao Sun, Kai-Wei Chang, Rada Mihalcea, Erik Brynjolfsson, Alex Pentland, Jiaxin Pei (2026). *How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks*. arXiv (v4 2026-12-10). <https://arxiv.org/abs/2604.22750>
- [DeepSeekAI2024V3] DeepSeek-AI (2024). *DeepSeek-V3 Technical Report*. arXiv (v2 2025-02-18). <https://arxiv.org/abs/2412.19437>
- [DeepSeekAI2025R1] DeepSeek-AI, Daya Guo, Dejian Yang (2025). *DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning*. arXiv (v1 text quoted). <https://arxiv.org/abs/2501.12948>
- [EmbersonRoodman2026Price] Luke Emberson, David Roodman (2026). *The plunging price of thought*. Epoch AI. <https://epoch.ai/publications/the-plunging-price-of-thought>
- [Greenblatt2025Mitigating] Ryan Greenblatt (2025). *The best approaches for mitigating "the intelligence curse" (or gradual disempowerment); my quick guesses at the best object-level interventions*. LessWrong. <https://www.lesswrong.com/posts/BXW2bqxmYbLuBrm7E/the-best-approaches-for-mitigating-the-intelligence-curse-or>
- [Gundlach2026Progress] Hans Gundlach, Jayson Lynch, Matthias Mertens, Neil Thompson (2026). *The Price of Progress: Price Performance and the Future of AI*. arXiv (v2; v1 2025-11-28). <https://arxiv.org/abs/2511.23455>
- [KimTadepalliLevine2026Inequality] Oliver Kim, Karthik Tadepalli, Joseph Levine (2026). *What Will AI Do To Global Inequality?*. EA Forum (crosspost 2026-09-08; original Global Developments). <https://forum.effectivealtruism.org/posts/oZy86oCmANNJzfwpu/what-will-ai-do-to-global-inequality>
- [Ma2025BitNet] Shuming Ma, Hongyu Wang, Shaohan Huang, Xingxing Zhang, Ying Hu, Ting Song, Yan Xia, Furu Wei (2025). *BitNet b1.58 2B4T Technical Report*. arXiv. <https://arxiv.org/abs/2504.12285>
- [Mousa2026Leapfrog] Deena Mousa (2026). *AI won't be the next leapfrog miracle*. EA Forum (crosspost from Under Development). <https://forum.effectivealtruism.org/posts/KfGAA2xoYmHzSwAfC/ai-won-t-be-the-next-leapfrog-miracle>
- [ahia2023cost] Ahia et al. (2023). *Do All Languages Cost the Same? Tokenization in the Era of Commercial Language Models*. Accessed 2026-12-25. <https://arxiv.org/html/2305.13707>
- [alphabet2026capex] Alphabet / SEC EDGAR (2026). *Alphabet XBRL PaymentsToAcquirePropertyPlantAndEquipment*. Accessed 2026-12-25. <https://data.sec.gov/api/xbrl/companyconcept/CIK0001652044/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json>
- [altman2025losing] Fortune (2025). *Sam Altman says OpenAI is losing money on Pro subscriptions*. Accessed 2026-12-25; secondary source. <https://fortune.com/2025/01/07/sam-altman-openai-chatgpt-pro-subscription-losing-money-tech/>
- [altman2025three] Sam Altman (2025). *Three Observations*. Personal blog. <https://blog.samaltman.com/three-observations>
- [anthropic2025uneven] Anthropic (2025). *Anthropic Economic Index report: Uneven geographic and enterprise AI adoption*. Accessed 2026-12-25. <https://www.anthropic.com/research/anthropic-economic-index-september-2025-report>
- [anthropic2025weekly] Anthropic, quoted by Simon Willison (2025). *A quote from Anthropic (28 July 2025 weekly limits)*. Accessed 2026-12-25; secondary source. <https://simonwillison.net/2025/Jul/28/anthropic/>
- [anthropic2026aei] Anthropic (2026). *Anthropic Economic Index data, release-2026-10 v1.0 (claude_ai.csv, streamed in full; README; manifest.json)*. Accessed 2026-12-25. <https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/main/v1.0/claude_ai.csv>
- [anthropic2026distill] Anthropic (2026). *Detecting and preventing distillation attacks*. Accessed 2026-12-25. <https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks>
- [anthropic2026framework] Anthropic (2026). *Anthropic's Economic Policy Framework*. Company policy paper. <https://www-cdn.anthropic.com/files/4zrzovbb/website/9ea607a5dd67c168093829b701f3a0a6d21156d5.pdf>
- [anthropic2026halfmillion] Anthropic (The Anthropic Institute) (2026). *What half a million people want from AI (report PDF)*. Accessed 2026-12-25. <https://www.anthropic.com/institute/your-thoughts-on-ai/analysis/what-half-a-million-people-want-from-ai.pdf>
- [anthropic2026plans] Anthropic (n.d.). *Claude Plans & pricing*. Accessed 2026-12-25. <https://claude.com/pricing>
- [anthropic2026pricing] Claude (n.d.). *Claude pricing*. Accessed 2026-12-25. <https://platform.claude.com/docs/en/about-claude/pricing>
- [anthropic2026prospectus] Anthropic, PBC / SEC EDGAR (2026). *Final prospectus (Form 424B4), Class A common stock*. Accessed 2026-12-25. <https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm>
- [anthropic2026s1a] Anthropic, PBC / SEC EDGAR (2026). *Amendment No. 2 to Form S-1 (S-1/A), with notes to the financial statements*. Accessed 2026-12-25. <https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/anthropicpbc-sx1ax2.htm>
- [anthropic2026tokenizer] Anthropic (n.d.). *Pricing*. Accessed 2026-12-25. <https://platform.claude.com/docs/en/about-claude/pricing>
- [anthropic2026transcripts] Anthropic (The Anthropic Institute) (2026). *Your thoughts on AI public transcripts v1 (transcripts.jsonl.zip, CC BY 4.0); shares computed by the collector from tags*. Accessed 2026-12-25. <https://www.anthropic.com/institute/your-thoughts-on-ai/download/transcripts.jsonl.zip>
- [atom2026] Lambert & Brand, arXiv:2604.07190 (2026). *The ATOM Report: Measuring the Open Language Model Ecosystem*. Accessed 2026-12-25. <https://arxiv.org/abs/2604.07190>
- [bergemann2026menu] Dirk Bergemann, Alessandro Bonatti, Alex Smolin (2026). *Menu Pricing of Large Language Models*. arXiv v2 / Cowles Discussion Paper 2502 (v1 2025-02-11 titled "The Economics of Large Language Models: Token Allocation, Fine-Tuning, and Optimal Pricing"). <https://arxiv.org/abs/2502.07736>
- [bitkom2026] Bitkom (2026). *Zahlungsbereitschaft fuer KI erhoeht*. Accessed 2026-12-25. <https://www.bitkom.org/Presse/Presseinformation/Zahlungsbereitschaft-fuer-KI-erhoeht>
- [brazil2025pbia] MCTI; CGEE (2025). *AI for the Good of All: Brazilian Artificial Intelligence Plan (PBIA)*. Accessed 2026-12-25. <https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/transformacaodigital/ai-for-the-good-of-all-2025.pdf>
- [broadbandcommission2018target2] Broadband Commission for Sustainable Development (ITU and UNESCO) (2018). *2025 Targets: Target 2, Affordability*. Accessed 2026-12-25. <https://www.broadbandcommission.org/advocacy-targets/2-affordability/>
- [businesstoday2026india] Business Today (2026). *Anthropic introduces India pricing for Claude AI plans*. Accessed 2026-12-25; secondary source. <https://www.businesstoday.in/technology/news/story/anthropic-introduces-india-pricing-for-claude-ai-plans-pricing-starts-at-542742-2026-07-14>
- [cerutti2025gap] Eugenio M. Cerutti, Antonio I. Garcia Pascual, Yosuke Kido, Longji Li, Giovanni Melina, Marina Mendes Tavares, Philippe Wingender (2025). *The Global Impact of AI: Mind the Gap*. IMF Working Paper 25/76. <https://www.imf.org/en/publications/wp/issues/2025/04/11/the-global-impact-of-ai-mind-the-gap-566129>
- [cheapregions2026] App Store Price Tracker (sells gift cards) (2026). *AI Subscription FAQ: ChatGPT and Claude via Cheap App Store Regions*. Accessed 2026-12-25; secondary source. <https://www.appstoreprice.org/en/blog/ai-subscription-faq>
- [chinatalk2026tokens] Zilan Qian, ChinaTalk (2026). *How to Buy Cheap Claude Tokens in China*. Accessed 2026-12-25; secondary source. <https://www.chinatalk.media/p/how-to-buy-cheap-claude-tokens-in>
- [cnbc2026openrouter] CNBC (OpenRouter, Vercel data) (2026). *Chinese AI models surge in global adoption*. Accessed 2026-12-25; secondary source. <https://www.cnbc.com/2026/09/26/china-ai-global-adoption.html>
- [datta2026whopays] Nikhil Datta, Peter John Lambert, Patrick Schneider (2026). *Who Pays for AI?*. Warwick Economics Research Papers 1640 / CAGE Working Paper 828. <https://warwick.ac.uk/fac/soc/economics/research/workingpapers/2026/twerp_1640-datta-et-al.pdf>
- [deepseek2026pricing] DeepSeek (n.d.). *DeepSeek Models & Pricing*. Accessed 2026-12-25. <https://api-docs.deepseek.com/quick_start/pricing>
- [dellavigna2019uniform] Stefano DellaVigna, Matthew Gentzkow (2019). *Uniform Pricing in US Retail Chains*. Author manuscript (NBER WP 23996). <https://eml.berkeley.edu/~sdellavi/wp/uniform-pricing.pdf>
- [demirer2025emerging] Mert Demirer, Andrey Fradkin, Nadav Tadelis, Sida Peng (2025). *The Emerging Market for Intelligence: Pricing, Supply, and Demand for LLMs*. NBER Working Paper 34608. <https://www.nber.org/papers/w34608>
- [dubois2022bargaining] Pierre Dubois, Ashvin Gandhi, Shoshana Vasserman (2022). *Bargaining and International Reference Pricing in the Pharmaceutical Industry*. NBER Working Paper 30053. <https://www.nber.org/papers/w30053>
- [erapi2026] ExchangeRate-API (2026). *Exchange rates, all currencies per USD*. Accessed 2026-12-25; secondary source. <https://open.er-api.com/v6/latest/USD>
- [eurohpc2026] EuroHPC JU (2026). *The EuroHPC JU launches the AI Gigafactories Call*. Accessed 2026-12-25. <https://www.eurohpc-ju.europa.eu/eurohpc-joint-undertaking-launches-ai-gigafactories-call-2026-07-30_en>
- [flores2022] Meta AI / NLLB (2022). *FLORES-200 dataset (flores200_dataset.tar.gz), dev+devtest*. Accessed 2026-12-25. <https://dl.fbaipublicfiles.com/nllb/flores200_dataset.tar.gz>
- [foroutan2025parity] Foroutan, Meister, Paul, Niklaus et al. (2025). *Parity-Aware Byte-Pair Encoding: Improving Cross-lingual Fairness in Tokenization (v3 2026-07-02)*. Accessed 2026-12-25. <https://arxiv.org/html/2508.04796>
- [fortune2025compute] Fortune (citing The Information) (2025). *OpenAI sees better margins on business sales, report says*. Accessed 2026-12-25; secondary source. <https://fortune.com/2025/12/21/openai-compute-margins-revenue-chatgpt-earnings-sam-altman/>
- [github2026billing] GitHub (2026). *GitHub Copilot is moving to usage-based billing*. Accessed 2026-12-25. <https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/>
- [goqa2023] Durmus et al. (Anthropic), arXiv:2306.16388 (2023). *Towards Measuring the Representation of Subjective Global Opinions in Language Models*. Accessed 2026-12-25. <https://arxiv.org/abs/2306.16388>
- [ilostat2026] ILO (ILOSTAT) (n.d.). *Average monthly earnings of employees by sex, occupation and currency*. Accessed 2026-12-25. <https://rplumber.ilo.org/data/indicator/?id=EAR_EMTA_SEX_OCU_CUR_NB_A&ref_area=USA+GBR+DEU+SGP+IND+BRA+MEX+IDN+VNM+PAK+ARG+COL+PER+TUR+NGA+ZAF+EGY+MAR+SAU+KEN+MDG+NPL+ETH&type=label&format=.csv&sex=SEX_T>
- [indiaai2026] Press Information Bureau, Government of India (2026). *20,000 additional GPUs power India's next phase of AI leadership*. Accessed 2026-12-25. <https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc2026217795001.pdf>
- [lds2026nber] Let's Data Science (NBER w35953; nber.org returned 403) (2026). *NBER paper finds 2.9% of US consumers pay for AI*. Accessed 2026-12-25; secondary source. <https://letsdatascience.com/news/nber-paper-finds-29-of-us-consumers-pay-for-ai-379c8f57>
- [lehdonvirta2024compute] Vili Lehdonvirta, Boxi Wu, Zoe Hawkins (2024). *Compute North vs. Compute South: The Uneven Possibilities of Compute-based AI Governance Around the Globe*. AAAI/ACM Conference on AI, Ethics, and Society (AIES), vol. 7, 828-838. <https://ora.ox.ac.uk/objects/uuid:6306c118-58ca-49ba-b7a0-4ee7b9423d5a>
- [meta2026capex] Meta / SEC EDGAR (2026). *Meta XBRL PaymentsToAcquirePropertyPlantAndEquipment*. Accessed 2026-12-25. <https://data.sec.gov/api/xbrl/companyconcept/CIK0001326801/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json>
- [microsoft2026diffusion] Microsoft AI Economy Institute (2026). *Global AI Diffusion: Q2 2026 Trends and Insights*. Company report. <https://www.microsoft.com/en-us/research/wp-content/uploads/2026/09/Microsoft-AI-Diffusion-Report-2026-Q2.pdf>
- [microsoft2026q1] Microsoft AI Economy Institute (2026). *Microsoft AI Diffusion Report 2026 Q1*. Accessed 2026-12-25. <https://www.microsoft.com/en-us/research/wp-content/uploads/2026/05/Microsoft-AI-Diffusion-Report-2026-Q1.pdf>
- [msft2026capex] Microsoft / SEC EDGAR (2026). *Microsoft XBRL PaymentsToAcquirePropertyPlantAndEquipment*. Accessed 2026-12-25. <https://data.sec.gov/api/xbrl/companyconcept/CIK0000789019/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment.json>
- [oh2026localised] TaeHwan Oh (2026). *Localised Entry, Global Frontier: How Generative-AI Subscriptions Are Priced Across Countries*. Preprint v3.1 with replication package (earlier SSRN 7535900); not peer reviewed; independent researcher. <https://github.com/Noah-TaeHwan/affording-generative-ai>
- [openai2026api] OpenAI (n.d.). *OpenAI API pricing*. Accessed 2026-12-25. <https://developers.openai.com/api/docs/pricing>
- [openai2026go] OpenAI (2026). *What is ChatGPT Go?*. Accessed 2026-12-25. <https://help.openai.com/en/articles/11989085-what-is-chatgpt-go>
- [openai2026goindia] OpenAI (2026). *ChatGPT Go India trial renewals and continuation offers*. Accessed 2026-12-25. <https://help.openai.com/en/articles/20001631-chatgpt-go-india-trial-renewals-and-continuation-offers>
- [openai2026impact] OpenAI (2026). *OpenAI Public Benefit Impact Report 2026*. Accessed 2026-12-25. <https://openai.com/index/pbc-impact-report-2026/>
- [openai2026indiausers] OpenAI (2026). *Introducing OpenAI for India*. Accessed 2026-12-27. <https://openai.com/index/openai-for-india/>
- [openai2026industrial] OpenAI (2026). *Industrial Policy for the Intelligence Age: Ideas to Keep People First*. Company policy paper (web page carries an update dated 2026-06-09). <https://cdn.openai.com/pdf/561e7512-253e-424b-9734-ef4098440601/Industrial%20Policy%20for%20the%20Intelligence%20Age.pdf>
- [openai2026ipage] OpenAI (2026). *Industrial policy for the Intelligence Age (web page)*. Accessed 2026-12-25. <https://openai.com/index/industrial-policy-for-the-intelligence-age/>
- [openai2026limits] OpenAI (n.d.). *Understanding ChatGPT and Codex shared usage limits*. Accessed 2026-12-25. <https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits>
- [openai2026pricing] OpenAI (n.d.). *ChatGPT pricing page*. Accessed 2026-12-25. <https://chatgpt.com/pricing/>
- [openai2026pro] OpenAI (2026). *About ChatGPT Pro tiers*. Accessed 2026-12-25. <https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers>
- [openai2026wallet] OpenAI (2026). *Introducing ChatGPT Wallet*. Accessed 2026-12-25. <https://openai.com/index/introducing-chatgpt-wallet/>
- [openai2026worldusers] OpenAI (2026). *Scaling AI for everyone*. Accessed 2026-12-27. <https://openai.com/index/scaling-ai-for-everyone/>
- [petreski2026compute] Vanja Petreski (2026). *Universal Basic Compute: What Your Share Would Be Worth*. Personal blog (not peer reviewed). <https://vanja.io/universal-basic-compute/>
- [petrov2023unfairness] Petrov, La Malfa, Torr, Bibi (Oxford) (2023). *Language Model Tokenizers Introduce Unfairness Between Languages*. Accessed 2026-12-25. <https://arxiv.org/pdf/2305.15425>
- [popescu2026aihours] Lilia-Eliana Popescu-Apreutesei, Mihai-Sorin Iosupescu (2026). *It’s Not Me, It’s You: The Unequal Labour Cost of Premium AI Across Countries*. SSRN working paper 7602177 (abstract reviewed). <https://ssrn.com/abstract=7602177>
- [prism2024] Kirk et al., arXiv:2404.16019 (2024). *The PRISM Alignment Dataset*. Accessed 2026-12-25. <https://arxiv.org/abs/2404.16019>
- [reuters2026genai] Reuters Institute (2026). *Generative AI and News Report 2026*. Accessed 2026-12-25. <https://reutersinstitute.politics.ox.ac.uk/sites/default/files/2026-10/Simon%20et%20al%20-%20Generative%20AI%20and%20News%20Report%202026%20FINAL.pdf>
- [shadow2026] Zhang et al., arXiv:2603.01919 (2026). *Real Money, Fake Models: Deceptive Model Claims in Shadow APIs*. Accessed 2026-12-25. <https://arxiv.org/abs/2603.01919>
- [stackoverflow2024] Stack Overflow (2024). *Stack Overflow Developer Survey 2024, public response data*. Accessed 2026-12-25. <https://github.com/StackExchange/Survey/raw/refs/heads/main/packages/archive/2024/results.csv>
- [stackoverflow2025] Stack Overflow (2025). *Stack Overflow Developer Survey 2025, public response data*. Accessed 2026-12-25. <https://github.com/StackExchange/Survey/raw/refs/heads/main/packages/archive/2025/results.csv>
- [stackoverflow2026] Stack Overflow (2026). *Stack Overflow Developer Survey 2026, public response data*. Accessed 2026-12-25. <https://github.com/StackExchange/Survey/raw/refs/heads/main/packages/archive/2026/survey_results_public.csv>
- [statcounter2026] StatCounter (2026). *Platform Comparison by country (CSV endpoint, statType_hidden=comparison)*. Accessed 2026-12-25. <https://gs.statcounter.com/chart.php?statType_hidden=comparison&region_hidden=US&device_hidden=desktop%2Bmobile%2Btablet%2Bconsole&csv=1>
- [steam2020vpn] TechPowerUp (2020). *Steam Updates Pricing Restrictions to Combat VPN-based Exploitation of Regional Pricing*. Accessed 2026-12-25; secondary source. <https://www.techpowerup.com/270490/steam-updates-pricing-restrictions-to-combat-vpn-based-exploitation-of-regional-pricing>
- [steam2023usd] PC Gamer (2023). *Valve is dropping local currency support for Turkey and Argentina*. Accessed 2026-12-25; secondary source. <https://www.pcgamer.com/valve-is-dropping-local-currency-support-for-turkey-and-argentina-amid-exchange-rate-volatility-moving-to-regionalized-usd-pricing-for-25-countries>
- [techcrunch2026payers] TechCrunch (reporting OpenAI's statement) (2026). *OpenAI rolls out Dots agent to ChatGPT Plus*. Accessed 2026-12-25; secondary source. <https://techcrunch.com/2026/12/02/openai-rolls-out-dots-agent-to-chatgpt-plus/>
- [techish2026payers] tech-ish (reporting OpenAI press briefing) (2026). *ChatGPT now has more than 100 million paying subscribers*. Accessed 2026-12-25; secondary source. <https://tech-ish.com/2026/12/02/chatgpt-100-million-paying-subscribers/>
- [tiktoken2026] OpenAI (n.d.). *tiktoken 0.12.0 encodings cl100k_base, o200k_base, o200k_harmony (installed locally)*. Accessed 2026-12-25. <https://github.com/openai/tiktoken>
- [unsg2025financing] UN Secretary-General (2025). *Innovative voluntary financing options for AI capacity-building (A/79/966)*. Accessed 2026-12-25. <https://www.un.org/digital-emerging-technologies/sites/www.un.org.digital-emerging-technologies/files/A_79_966-EN.pdf>
- [unsg2026challenges] United Nations Secretary-General (2026). *Unique challenges faced by developing countries in artificial intelligence capacity-building: Report of the Secretary-General (A/80/817)*. UN General Assembly document A/80/817. <https://documents.un.org/api/symbol/access?s=A/80/817&l=en>
- [worldbank2025dptr] World Bank (2025). *Digital Progress and Trends Report 2025: Strengthening AI Foundations (Overview)*. World Bank flagship report. <https://openknowledge.worldbank.org/server/api/core/bitstreams/d2ac1ea9-b70e-4080-b5de-8b31098e992f/content>
- [worldbank2025factsheet] World Bank (2025). *World Bank factsheet: Strengthening AI Foundations*. Accessed 2026-12-25. <https://www.worldbank.org/en/news/factsheet/2025/11/21/strengthening-ai-foundations-emerging-opportunities-for-developing-countries>
- [worldbank2026wdi] World Bank (n.d.). *World Bank WDI NY.GDP.PCAP.CD, all economies*. Accessed 2026-12-25. <https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.CD?format=json&mrnev=1&per_page=400>
- [youtube2024vpn] Android Authority (Google statement) (2024). *VPN workarounds for cheaper YouTube Premium subscriptions failing*. Accessed 2026-12-25; secondary source. <https://www.androidauthority.com/youtube-premium-vpn-cheap-subscription-clampdown-3452674/>
