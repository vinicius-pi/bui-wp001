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

ChatGPT Plus lists at a median of $20 across 130 countries, and its price rises by only 0.04% for each 1% of national income. Developer pay is nowhere near that flat. We join OpenAI's own checkout prices to developer pay, Anthropic's country usage data and its survey of 490,074 Claude users, for 23 countries in detail and up to 130 in the wider tests. Person-level results use the 186,279 published interviews matched to a country, and 93,372 English-language ones for the governance test. Four results follow. First, the $20 tier costs 0.16% of a month's median developer pay in the United States, 1.4% in India and 7.2% in Nigeria. For most salaried developers it is affordable. The steep wall stands at the $200 tier, which sells high-volume agentic use: 1.6%, 14% and 68%. Second, usage, cost complaints and safety requests all move with the price-to-wage ratio in the predicted direction, but national income predicts each of them at least as well, so these data do not identify a separate price effect. The predicted rise in coding share fails in the latest month. The third and fourth results are exploratory. Third, people who use AI to build software ask for lower prices more often than their compatriots, and lower-paid developers use Chinese model vendors more at the same national income; the price adds nothing once pay is known. Fourth, people who complain about price are slightly more likely than their compatriots to say AI should be public or free for all, but in poorer countries they bring up regional pricing 4.6 times as often. That is a remedy a firm can grant. Talk of basic income and AI taxes is concentrated in rich countries. The path from price exclusion to demands for public compute has a faint trace among users; any stronger version is an argument about states. We close with a pricing design that survives resale, and with numerical results that would overturn each claim.

## 1. The question

A frontier AI subscription is one of the few professional tools sold at nearly the same dollar price in Lagos and in San Francisco. Rent, labour and lunch adjust to local income. This does not. The consequence is easy to state and has rarely been measured: the same product is a rounding error for one engineer and a budget decision for another.

Two literatures sit on either side of that fact. One studies how AI firms set prices. Bergemann, Bonatti and Smolin show why a seller of tokens would offer a menu of committed budgets, which is what subscription tiers are [@bergemann2026menu]. Demirer and co-authors document an API market in which open models cost 90% less than comparable closed ones [@demirer2025emerging]. The other literature studies divergence between countries. The IMF's model has the growth gain in advanced economies more than double that in low-income countries [@cerutti2025gap], and the World Bank counts 77% of global colocation data-centre capacity in high-income countries [@worldbank2025dptr]. Neither asks what a subscription costs a skilled person who could use it to build something.

The closest prior work is Oh, who finds that a $20 plan costs 0.65% of per-capita income in the median high-income economy and 29% in the median low-income one, and that only capped entry tiers are localised [@oh2026localised]. We confirm the pricing result independently and change three things. We measure price against the pay of software developers, since per-capita income overstates the burden on exactly the people who build. We link price to what users say and do. And we test the political step: whether people priced out of private AI ask for public AI.

That last step matters because it is widely assumed. The UN Secretary-General has recommended a fund with initial commitments of about $3 billion over two to four years [@unsg2026challenges]. OpenAI has proposed a "Right to AI" [@openai2026industrial]. Anthropic has listed AI levies, digital dividends and sovereign wealth funds as options for severe labour-market scenarios [@anthropic2026framework]. If subscription pricing feeds such demands, a firm's price list is also a political document, and the people writing it should know.

## 2. Empirical strategy and unobserved-conversion bounds

### 2.1 Data

**Prices.** OpenAI's pricing page reads a public configuration file for each country [@openai2026pricing]. We read that file for 130 countries on 25 December 2026, taking the monthly price, currency and tax flag for each tier. Where the file says tax is added at checkout and gives a rate, we add it. Where it gives no rate we add nothing and report the statutory rate in a separate column of the panel. Local prices are converted at that day's market rate [@erapi2026]. Claude and Google prices come from Apple storefronts and Google's country pages and serve as cross-checks.

**Skilled pay.** Median annual compensation of employed professional developers comes from the public microdata of the Stack Overflow surveys of 2024, 2025 and 2026, pooled [@stackoverflow2024; @stackoverflow2025; @stackoverflow2026]. It is gross and nominal, converted to dollars by the survey. Pooled samples run from 10,073 in the United States to 10 in Madagascar; Madagascar, Ethiopia (17) and Saudi Arabia (29) fall below 30 and are marked † in Table 1 and Figure 1. As a second source we use the ILO's average gross monthly earnings of professionals, ISCO-08 major group 2 [@ilostat2026]. The two rank 21 countries almost identically (Spearman ρ = 0.92). The gap in level is informative: a respondent to an English-language developer survey in Lagos earns several times what the average Nigerian professional earns.

**Usage.** The Anthropic Economic Index publishes, for each month from April 2024 to October 2026, a country's share of Claude.ai conversations divided by its share of the world's working-age population [@anthropic2026aei]. A value of 1 means usage proportional to population. Free, Pro and Max accounts are pooled. Ethiopia is absent.

**Demands.** Between 29 September and 7 October 2026 Anthropic interviewed 490,074 Claude users and asked, among other things, what they would want the company to do differently [@anthropic2026halfmillion]. It publishes country shares for the full sample and 187,098 transcripts [@anthropic2026transcripts]. We use three measures: wanting AI developed more safely; wanting better access mainly because of cost; and, in the transcripts, asking for lower prices. "Access" in the published coding also covers features and usage limits, so the cost measure is the right one for affordability.

**Payment.** No vendor publishes paid conversion by country. We use the nine-country Reuters Institute survey [@reuters2026genai], UK bank and card records [@datta2026whopays], and reported global totals.

### 2.2 The ratio and its identification problem

Let the price-to-wage ratio for country *c* be the checkout price of a tier divided by median monthly developer pay. Because the numerator barely varies, the ratio is close to a rescaled inverse wage, and wages follow income. Across our 23 countries its rank correlation with GDP per capita is −0.89.

This is the central limitation of any cross-country study of flat pricing, and it was written into our test plan before the data were collected. A correlation between the ratio and an outcome cannot separate "this price is too high for these wages" from everything else that comes with being a poorer country: electricity, bandwidth, schooling, the local supply of software jobs. Mousa makes the point for sub-Saharan Africa, where about 600 million people lack electricity [@Mousa2026Leapfrog]. We therefore fixed a rule in advance. If income alone predicts an outcome as well as the ratio does, we report that price is not separately identified.

Four hypotheses were specified with signs. As the ratio rises, Claude usage per head falls (H1), cost-driven demands for access rise (H2), safety demands fall (H3), and the coding share of usage rises as only technical users persist (H4). We test each with a Spearman correlation, a 20,000-draw permutation p-value, a Holm correction across the four, leave-one-country-out ranges and partial correlations. Two choices were left open by the plan and made afterwards: the month (we use the latest, October 2026) and the exact access measure for H2 (we use the cost-driven one and report two others). Everything outside Table 2 is exploratory: the price elasticities, the wider samples, changes over time, all person-level comparisons, the Chinese-vendor result and the governance test. The plan and its later additions are in `data/prespec.json`, except the small-sample checks, added after the results were known.

### 2.3 Bounding paid conversion

How many people pay in each country? OpenAI told reporters on 2 December 2026 that ChatGPT has 1.2 billion weekly users and more than 100 million paying subscribers [@techcrunch2026payers]. The weekly figure is on the company's own site [@openai2026wallet]; we found the payer count in none of its publications. A spokesperson said it includes business subscriptions [@techish2026payers]. At exactly 100 million payers the ratio is 8.3%, and because consumer and business plans are bundled, that is an upper bound on the share of individual consumers who pay. OpenAI says over nine in ten weekly users of its products were on free access in September 2026, which would hold all payers under 10%, or 120 million [@openai2026impact]. The bounds below are conditional on the payer count. We allocate users across the 136 supported economies for which Microsoft publishes the share of 15–64-year-olds using generative AI [@microsoft2026q1; @worldbank2026wdi], assuming that ChatGPT's users are spread as AI users are. Microsoft's Q2 2026 report puts the North–South gap at 12.6 points, up from 10.6 in late 2025 [@microsoft2026diffusion].

With no further assumption, all payers could live in one country: for India, the largest user base, conversion is at most 36%, and for nearly every other country the bound is 100%. Suppose instead that conversion never falls as income rises. Every richer country must then convert at least as well as country *c*, so *c*'s rate cannot exceed the global number of payers divided by the users living at or above its income level. Table 3 gives the result. India is capped at 9.5%, Nigeria at 8.7%, Brazil at 18%. The lower bound is zero everywhere. The allocation probably gives India too many users: 23% of the total, where figures reported in February 2026 imply about 11% [@techcrunch2026india]. We saw that report only as a search result. At 11%, India's assumption-free bound loosens to 76% and its monotone bound barely moves, to 9.7%.

**Table 3. Bounds on the share of AI users who pay, by country**

| Country | AI users, millions (15–64) | Upper bound, no assumption | Upper bound, income-monotone | Same, 120M payers | Observed payer share |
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

*Bounds are conditional on the payer count; last column from the Reuters Institute, UK bank data, US card data and Bitkom [@reuters2026genai; @datta2026whopays; @lds2026nber; @bitkom2026]. AI users: Microsoft Q1 2026 share of ages 15–64 times World Bank population. Payers: more than 100 million, as OpenAI told reporters on 2 December 2026, against 1.2 billion weekly users [@techcrunch2026payers; @techish2026payers]. That count bundles consumer and business subscriptions, so 8.3% is an upper bound on individual consumers' paid conversion at 100 million payers, and the country bounds are loose in the same direction. The 120 million column applies OpenAI's September 2026 free-user share to 1.2 billion users [@openai2026impact]. The bound assumes ChatGPT users are distributed across countries as AI users are.*

Two features of the direct evidence limit what this table can show. The first is that instruments disagree. In the United States, 13% of adults told the Reuters survey they had paid personally, while card records reported in a recent NBER paper put the figure at 2.9% [@lds2026nber]; in the UK the survey and the bank data agree at about 5%. The second is that monotonicity itself fails in the only comparable cross-country survey. Ten percent of Argentine adults said they had paid personally, twice the British share, although ChatGPT Plus costs 1.6% of monthly GDP per head in Argentina and 0.5% in Britain. Across the nine countries the rank correlation between income and paying is 0.36 (p = 0.34). This is one online panel, in a country whose Claude usage rose 74% in a year. It is also the poorest of the nine and the only Latin American one.

## 3. The compute parity wall and the cross-country panel

### 3.1 A flat price list

Figure 2 plots what OpenAI charges against what countries earn. Of 130 countries, 69 are simply billed in dollars. The income elasticity of the Plus price is 0.041 (standard error 0.005). For the $200 tier it is 0.041, and for the $100 and $500 tiers about 0.02. Only the ad-supported Go tier bends, with an elasticity of 0.15 and a range from $4.07 to $9.95. A country with one tenth the income of another pays about 9% less for Plus and 29% less for Go. Against monthly GDP per head, Plus costs more than 2% in 70 of 130 countries, Go in 26 and the $200 tier in 129. The line is an analogue: the Broadband Commission's affordability target for entry-level broadband divides by monthly gross national income per capita and covers low- and middle-income countries [@broadbandcommission2018target2].

![Figure 2. ChatGPT list price against income](../figures/fig2_price_vs_income.svg)

The small variation that remains is mostly accident. The most expensive ChatGPT Plus in the sample is sold in Colombia, where 99,900 pesos converts to $29.18. The cheapest are in the Philippines, Canada and Brazil. A country poorer than Hungary, Denmark and Britain pays more than all three. The likeliest reason is that a price was set in pesos and the exchange rate later moved, though we have no price history to prove it. No theory of price discrimination produces that ordering. It looks like an unmaintained price list. DellaVigna and Gentzkow found the same habit in American retail chains, where near-uniform pricing cost the median chain $16 million a year in profit [@dellavigna2019uniform].

Go is a different product, and the difference is the point. It may carry advertising. It excludes the stronger GPT-5.6 Sol model and offers only limited access to the Codex coding agent [@openai2026go]. OpenAI localises the tier with the least agent access and holds the dollar price on every tier above it. Anthropic's price list has no paid tier below Pro [@anthropic2026plans].

### 3.2 Two walls

Table 1 sets the same prices against developer pay.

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

*Pay: Stack Overflow 2024–2026 pooled medians, gross, nominal, US$. † Fewer than 30 pay responses: Madagascar (n = 10), Ethiopia (n = 17) and Saudi Arabia (n = 29). Read their rows as rough indications only. Last column: ILO average gross monthly earnings of professionals in the latest survey year, 2017 to 2025 depending on country; Singapore is a median for full-time residents; Morocco has no ILO series and Madagascar's is excluded because it falls below the statutory minimum wage. Checkout prices include tax where OpenAI's file states a rate.*

![Figure 1. Price as a share of monthly developer pay](../figures/fig1_price_to_developer_pay.svg)

The first wall is lower than activists tend to say. Plus costs a median Brazilian developer 0.76% of monthly pay and an Indian one 1.4%. In working time, that is 2.4 hours a month in India, 1.3 in Brazil and 0.3 in the United States, taking a month as 173 paid hours. In Indonesia the figure is 5.9 hours and in Nigeria 12.4. The first wall is real for two groups. One is everybody outside the salaried software sector: the same subscription takes 44% of the average Nigerian professional's pay, 16% of the Egyptian's and 16% of the Pakistani's. The other is the student or self-taught builder with no salary, who does not appear in a wage survey at all.

The second wall is where the thesis bites. Coding agents are included at $20, in Claude Pro and in ChatGPT Plus, with limits. Vendors sell volume through plans at $100, $200 and $500. The $100 tier takes 0.8% of a developer's month in the United States, 7% in India and 33% in Nigeria. The $200 tier takes 1.6% of a developer's month in the United States, 8% in Brazil, 14% in India, 34% in Indonesia and 68% in Nigeria. The $500 tier costs more than a median Nigerian developer earns (159%), and 95% of a Nepali's pay.

Individual respondents describe far heavier burdens than the developer medians. Most come from people who asked for lower prices; they illustrate the problem and do not measure it. A Nigerian who last used AI for software wrote: "Anthropic $20 plan is #33500 here in Nigeria. My salary monthly is roughly above #45,000." An assistant professor in Egypt reported a salary of 11,000 pounds and could not pay "for the full version every month". An Indian respondent paying ₹2,000 a month said it was 10% of their salary. A Brazilian, writing about the larger plans, said the 20x tier could take more than 20% of a well-paid developer's salary. In Cameroon a teacher told the interviewer, in French, that a monthly plan "costs a quarter of my salary".

### 3.3 Tokens are not neutral either

A flat subscription hides a second price. Where usage is capped in tokens, a language that needs more tokens per sentence buys less work. We counted tokens for the same FLORES-200 sentences under the encodings OpenAI ships [@flores2022; @tiktoken2026]. With the current one, `o200k`, Hindi needs 1.57 times the English count, Urdu 1.66, Arabic 1.38, Portuguese 1.23 and Amharic 5.86. Progress has been large: the previous encoding charged Hindi 4.8 and Arabic 3.0, in line with the penalties reported by Petrov and co-authors and by Ahia and co-authors in 2023 [@petrov2023unfairness; @ahia2023cost]. Yoruba, written in Latin script, still pays 2.13, so script is a poor proxy for the penalty.

The effect is narrower than usually claimed. OpenAI now measures shared ChatGPT and Codex limits in tokens [@openai2026limits], but a user whose chats stay inside the plan pays nothing extra for a longer script. The penalty bites in the coding agent, in higher-effort reasoning, in the context window and on the API. Those are the second-wall products. We did not measure Claude, whose tokenizer is not published and needs an API account to query. Anthropic says that models from 4.7 on use a tokenizer producing about 30% more tokens for the same text [@anthropic2026tokenizer].

### 3.4 Pre-specified tests

**Table 2. Pre-specified hypotheses**

| Hypothesis (expected sign) | n | ρ with price-to-wage | Holm p | Leave-one-out range | ρ with log GDP per capita | Partial ρ, price-to-wage given GDP (p) | Partial ρ, GDP given price-to-wage |
|---|---:|---:|---:|---:|---:|---:|---:|
| H1: Claude usage per capita index (−) | 22 | −0.83 | <0.001 | −0.88 to −0.81 | 0.92 | 0.02 (0.926) | 0.70 |
| H2: Wants better access, mainly because of cost (+) | 23 | 0.85 | <0.001 | 0.83 to 0.87 | −0.88 | 0.32 (0.150) | −0.50 |
| H3: Wants safer AI (−) | 23 | −0.72 | <0.001 | −0.81 to −0.68 | 0.77 | −0.13 (0.552) | 0.40 |
| H4: Coding share of usage (+) | 22 | 0.15 | 0.501 | 0.07 to 0.32 | −0.16 | 0.02 (0.942) | −0.05 |

*Spearman correlations across the 23-country panel, October 2026. H1 and H4 lack Ethiopia. Other readings of H2 give ρ = 0.60 for the published access share (n = 23) and 0.85 for asking for lower prices in public interviews. Permutation p-values, Holm-adjusted across four tests. Madagascar (n = 10), Ethiopia (17) and Saudi Arabia (29) have fewer than 30 pay responses; without them the first ρ column reads −0.81, 0.84, −0.76 and 0.17 (n = 20).*

Three of four predictions hold in sign and survive correction. Countries where Plus takes a larger bite of skilled pay use Claude less per head (ρ = −0.83), complain about cost more (ρ = 0.85) and ask for safety less (ρ = −0.72). No single country drives any of them. Replacing developer pay with the ILO's professional earnings gives −0.87, 0.85 and −0.74.

The kill rule then applies. GDP per capita alone does at least as well in every case. Hold income fixed and the ratio's partial correlations fall to 0.02, 0.32 and −0.13, none distinguishable from zero with 23 countries. Hold the ratio fixed and income keeps partial correlations of 0.70, −0.50 and 0.40. Anthropic's own report shows the same two gradients against income with correlations near 0.89 in absolute value, and we have not improved on its explanatory variable.

![Figure 3. Cost complaints and safety requests against income](../figures/fig3_cost_and_safety_vs_income.svg)

Widening the sample does not rescue the price effect in general. Across 94 countries with at least ten developer pay responses, the ratio's partial correlation with usage is −0.20 (p = 0.057). In a regression of cost complaints on log income, adding the log price of Plus contributes nothing (coefficient −1.44, p = 0.217, n = 103), which is what one expects when the price hardly varies. One specification is kinder. With log income in the equation, the log price-to-wage ratio still predicts cost complaints across 84 countries (coefficient 0.83, p = 0.007). The rank version of the same test gives a partial correlation of only 0.11. That is a lead, not a result.

H4 fails. In October 2026 the coding share of Claude usage had no relation to the ratio (ρ = 0.15, Holm p = 0.501). India's share was 25% against 23% in the United States. The hypothesis came from Anthropic's September 2025 report, which found that over half of Indian usage was coding [@anthropic2025uneven]. Within the current release, which applies one method to every month, the correlation was 0.51 in August 2025, when India stood at 49%, and 0.15 in October 2026. We used the latest month, as for H1; the plan named none, and here the choice matters. The monthly correlation was negative from April to August 2024, turned positive that autumn, and from December 2024 to September 2026 stayed in the range 0.39 to 0.60. Averaging the twelve months before October gives ρ = 0.48, and 0.04 once income is held fixed. On that window H4 would have found its predicted sign and then failed the income test like the others. Technical use was concentrated in high-ratio countries for nearly two years and may be dissolving as general use spreads.

The thesis also predicted heavier desktop use where the ratio is high. StatCounter's desktop share of web traffic [@statcounter2026] has no relation to the ratio (ρ = 0.02) and is, if anything, negatively related to coding share (ρ = −0.34). That measure covers all browsing, so it tests the claim only loosely.

### 3.5 Change over time

We observe prices at one date, so the ratio is a level. Usage can be followed over time. Between October 2025 and October 2026 the usage index rose 154% in Saudi Arabia, 74% in Argentina, 45% in Brazil and 42% in Pakistan; it fell 33% in Kenya, 15% in Nigeria and 25% in the United States, where the fall partly reflects growth elsewhere because the index is relative. The change has no correlation with the ratio (ρ = −0.07, n = 22). Brazil's index went from 0.47 in January 2025 to 1.20 in October 2026 while Claude Pro there still costs about what it does elsewhere. We have no price history that could explain a rise of that size.

India offers one descriptive check. Anthropic introduced rupee prices in mid-July 2026, starting at ₹2,000 with tax included [@businesstoday2026india]. The index averaged 0.30 over the three months before and 0.31 over the three months from August. With no comparison group, and with free ChatGPT promotions running in the same market, this shows only that no large jump followed.

## 4. The positive-sum talent filter

The argument that exclusion also hurts the labs deserves to be made only after the labs' case has been put as well as they could put it.

### 4.1 The labs' case

**Capacity is scarce and expensive.** In the nine months to September 2026 Alphabet spent $132 billion on property and equipment and Meta $83 billion; Microsoft spent $116 billion in its fiscal year to June [@alphabet2026capex; @meta2026capex; @msft2026capex]. While capacity is the constraint, a discounted token sold in Hanoi is a full-price token not sold in Houston. Uniform pricing is then what a rationing seller should do.

**Heavy users can cost more than they pay.** Sam Altman said in January 2025 that OpenAI was losing money on the $200 plan because people used it more than expected [@altman2025losing]. When Anthropic introduced weekly limits that July it cited one customer who had consumed tens of thousands of dollars of model usage on a $200 plan [@anthropic2025weekly]. GitHub has since moved Copilot to token-based billing, calling the old model unsustainable [@github2026billing]. The builders this paper cares about are, by selection, the users most likely to be unprofitable at a flat price. A regional discount on an unmetered plan would aim the subsidy straight at them.

**Discounts leak.** Steam tightened its rules in 2020 after buyers used VPNs to reach cheaper regions [@steam2020vpn], and Google checks the sign-up country for YouTube Premium [@youtube2024vpn]. AI access is a better target than either, because it can be resold by the token. Anthropic reports that three laboratories used about 24,000 fraudulent accounts to generate more than 16 million exchanges with Claude, and that one proxy network ran over 20,000 such accounts at once [@anthropic2026distill]. In China, resellers offer Claude at as little as 10% of the official price [@chinatalk2026tokens]. A cheap Nigerian plan is a Nigerian plan for about one day.

**Linked prices rise towards the top.** Where rich buyers can point at a poor country's price, the seller's best response is to raise the low price. Dubois, Gandhi and Vasserman estimate exactly this for medicines: tying American prices to foreign ones would raise foreign prices far more than it cut American ones [@dubois2022bargaining]. A public campaign for one fair world price could end the discounts that exist.

**The poor have alternatives.** Fixed capability gets about 13 times cheaper each year by Epoch's estimate [@EmbersonRoodman2026Price], and open weights are free to download. On this view there is no exclusion, only a delay.

### 4.2 Where the case is weaker than it looks

The margin argument has aged. Anthropic's S-1/A of 10 November 2026 reports revenue of $33.242 billion for the nine months to September 2026 and, in Note 8, a cost of revenue of $4.812 billion [@anthropic2026s1a; @anthropic2026prospectus]. That is a gross margin of 85.5%, against 29.4% in the same months of 2025. The inputs are unaudited GAAP figures; the division is ours. OpenAI's compute margin on paying users was reported at 70% in October 2025 [@fortune2025compute]. Serving paid tokens is not a loss-making business in general. And the weekly limits Anthropic introduced in 2025 were expected to touch fewer than 5% of subscribers.

Research is where the money goes. Compute and infrastructure of every kind cost $18.808 billion, which leaves a margin of 43% before staff, marketing and other costs. Research and development took $19.240 billion, much of it the same compute, so the two lines overlap. The GAAP operating loss was $1.260 billion, −3.8% of revenue.

High margins on serving and a research bill that barely depends on the number of users make a flat dollar price look less like a wall set by marginal serving cost and more like the pricing of patented medicines: fixed costs recovered from those who can pay, and prices in poorer markets held up for fear of resale and comparison. Fixed costs alone would favour lower prices in poorer countries, since, when capacity is spare, any sale above serving cost helps to pay for training. Two cautions apply to this inference. The margin is company-wide and subscriptions are 21% of revenue, so it does not show what a subscription earns. And Note 8 books "compute and infrastructure costs associated with providing free access" under sales and marketing, without giving the amount, so 85.5% leaves out free use.

The leakage argument is strong against discounts on unmetered plans and weak against discounts on a small metered block. Section 6 turns that distinction into a design. We also found no measured evidence of regional abuse of AI subscriptions at scale. Even the reseller guides report that the gap can run backwards, with Claude dearer in Nigeria than in the United States [@cheapregions2026]. And Steam's retreat from local pricing in Argentina and Turkey, often cited as a VPN story, was explained by the company as a response to currency volatility [@steam2023usd].

The delay argument is right about yesterday's capability and wrong about the frontier. Gundlach and co-authors find that while the price of a given benchmark score falls five to tenfold a year, the price of running the frontier model rises 3 to 18 times a year [@Gundlach2026Progress]. A builder competing with people who have the current model is not consoled by last year's being free.

### 4.3 What exclusion costs the labs

**The filter catches builders (exploratory).** In the public interviews we can compare people within the same country by what they last used AI for. Those who last used it for software asked for lower prices 3.6 percentage points more often than others (standard error 0.15; pooled odds ratio 1.49, 95% interval 1.44 to 1.54; n = 186,279). The gap is positive in 88 of the 107 countries with at least 30 people in each group. It is 4.4 points in countries with GDP per capita under $13,000 and 3.3 points above that line. Builders also ask for higher usage limits more often. In poorer countries 18% of builders raise price unprompted.

Thin pay samples do not drive this. The test uses interviews, not pay, and dropping Madagascar, Ethiopia and Saudi Arabia moves it from 3.61 to 3.58 points (standard error 0.15; positive in 86 of 105 countries). Keeping only countries with at least 30 pay responses in the wider sample gives 3.55 points, positive in 65 of 73.

![Figure 4. Builders: price requests and Chinese model use](../figures/fig4_builders.svg)

**Lower-paid developers use Chinese models (exploratory).** The 2026 Stack Overflow survey asked respondents, professional or not, which model vendors they had used. In 53 countries with at least 25 answers, the share naming a Chinese vendor rises with the price-to-wage ratio (ρ = 0.67). Where Plus costs at least 1% of monthly developer pay, 38% had used one; elsewhere, 21%. The first group is only 10 countries, and India supplies 545 of its 954 answers. This is the one outcome where the ratio does better than income. Holding income fixed, the ratio keeps a partial correlation of 0.35 (p = 0.011). Holding the ratio fixed, income keeps 0.03. The result is similar with thresholds of 15 and 40 answers; no country with under 30 pay responses enters. The p-value is uncorrected, and since the ratio is mostly an inverse wage, the result says that developer pay matters beyond national income. Inverse pay alone, given income, gives 0.348 against 0.351 for the ratio; price, given income and pay, gives −0.12 (p = 0.39). That is what the talent-filter argument predicts. It does not prove that American price lists cause the choice.

It is corroborated from the supply side. Companies in the "Global South" on OpenRouter spend 67% of their tokens on Chinese models [@cnbc2026openrouter]. Derivatives of Alibaba's Qwen made up 69% of new fine-tunes by February 2026, up from 1% two years before [@atom2026]. Use of a Chinese vendor is rarely exclusive, and developers who switched tools specifically because of cost are more common in high-ratio countries only to the extent that those countries are poorer (partial ρ = −0.08).

**Grey markets hide users.** A study of unofficial resellers found 17 "shadow APIs" used in 187 academic papers and attributed them to high prices, payment barriers and regional restrictions [@shadow2026]. Such traffic is mislabelled by construction. The Economic Index assigns no country to conversations arriving through VPNs, proxies or data centres, so the more a country's users depend on workarounds, the smaller it looks in the vendor's own statistics. That is an inference from the published method. Its size is unknown.

**Lost signal is an argument without evidence.** It is often said that labs lose telemetry from excluded power users, and that preference data skews Western as a result. The skew is documented. PRISM, which set out to be representative, still over-represents white, educated and Western raters [@prism2024], and model answers sit closest to opinion in the United States and similar countries [@goqa2023]. We found nothing that ties the skew to who can pay. Raters are hired; they are not subscribers. We leave the claim out of our conclusions.

### 4.4 Price or safety, at the level of a person (exploratory)

The cross-country pattern invites a story in which people turn to safety once access is solved. Within countries, someone who asks for lower prices has about 0.31 times the odds of also asking for safer AI. That looks like a trade-off until one checks other requests: people who ask for higher usage limits have 0.23 times the odds. Respondents tend to name one thing. The odds ratio is the same in poorer countries (0.30) as in richer ones (0.30). And builders, who ask for lower prices more, also ask for safety slightly more, by 1.5 points. Low safety shares in Lagos or Cairo show which request comes first when there is room for one. They are no evidence of indifference.

## 5. From private pricing cliffs to public AI governance

### 5.1 The supply of proposals

There is no shortage of public remedies on paper. The Secretary-General's July 2025 report floated $1 billion to $3 billion for AI capacity-building; the August 2026 report recommends about $3 billion over two to four years [@unsg2025financing; @unsg2026challenges]. We found no pledge and no General Assembly decision. National programmes are further along. India's AI Mission, with an outlay of ₹10,300 crore, offers more than 38,000 GPUs at ₹65 an hour [@indiaai2026]. Brazil's plan foresees R$23 billion between 2024 and 2028 [@brazil2025pbia]. The European Union has opened a tender for up to seven AI gigafactories [@eurohpc2026].

These respond to a different shortage. They supply hardware to laboratories, start-ups and ministries, in line with the finding of Lehdonvirta, Wu and Hawkins that lower-middle- and low-income countries sit almost wholly in a "Compute Desert" [@lehdonvirta2024compute]. A developer in Pune who wants a coding agent does not rent an H100. At India's subsidised rate, one month of ChatGPT Plus buys 31 GPU-hours, and no frontier model to run on them. The UN figure is also small beside the retail market: $3 billion would buy 12.5 million people one year of Plus at the US list price, once.

The labs' own proposals start elsewhere. OpenAI's paper calls for a baseline of capability through free or low-cost access points and commits no price [@openai2026industrial]. Anthropic's framework ties levies and dividends to unemployment, with the United States in view [@anthropic2026framework]. Neither mentions the price of its own $20 plan abroad.

### 5.2 Do priced-out users ask for public AI? (exploratory)

If exclusion feeds demand for public provision, people who complain about price should be likelier than their compatriots to call for it. We searched the respondents' side of 93,372 English-language interviews for four themes. The test and its direction were written down before the search was run. The two patterns that mattered most turned out to be loose, so each was given a strict version after reading a sample of matches, and both are shown.

**Table 4. What price complainers mention**

| Mentioned in English interviews | Asks for lower prices | Everyone else | Within-country difference, pp (SE) | GDP per capita under $13,000 | $13,000 and over |
|---|---:|---:|---:|---:|---:|
| Regional or country-based pricing (strict) | 3.03% | 0.16% | +2.68 (0.17) | 1.02% | 0.15% |
| Same, broad pattern | 4.89% | 0.86% | +3.53 (0.22) | 2.52% | 0.63% |
| Public provision, right to AI, free for all (strict) | 1.25% | 0.45% | +0.85 (0.12) | 0.49% | 0.55% |
| Same, broad pattern | 2.91% | 1.96% | +1.11 (0.19) | 1.69% | 2.21% |
| Basic income | 0.52% | 0.92% | −0.14 (0.08) | 0.30% | 1.16% |
| Taxing AI | 0.01% | 0.06% | −0.04 (0.01) | 0.02% | 0.07% |

*Keyword matches on respondents' words, English interviews only. Read by hand, about 11 of 40 random matches of the broad public-provision pattern were on target, against 28 of 40 for the strict one; for regional pricing the strict pattern was on target in about 34 of 40. The within-country difference is a Mantel–Haenszel estimate across countries. Rates split by both income and price complaint, quoted in the text, are in `results.json`.*

The prediction gets partial support. Price complainers mention public provision more often than others in the same country, by 0.85 percentage points (standard error 0.12). The level is what limits the claim. Only 1.25% of them do so, and many of those simply say AI should be free for everyone, which is a price request in public language.

Where the wall is steepest, the balance tips further towards the firm. Among price complainers in countries with GDP per capita under $13,000, 4.8% bring up regional or country-based pricing and 1.1% public provision. In richer countries the order reverses, 1.0% against 1.5%. Basic income is mentioned by 1.2% of respondents in richer countries and 0.3% in poorer ones, and slightly less by price complainers than by others. Taxing AI barely registers. The governance vocabulary that labs and economists have built around distribution belongs to people in rich countries worried about jobs.

One caution applies to all of Table 4. The interviewer was Anthropic's, and one question asked what Anthropic should do differently. That steers answers towards what a company can do. A survey run by a government would tilt the other way.

The preference is spelled out in the transcripts. "[M]aybe you should make the price regionally , just like valve do with the steam," wrote a respondent in Indonesia. A respondent in India asked for "geography-specific pricing". Another worked out a purchasing-power price for the $200 plan, ₹4,000 against ₹20,000. These are requests made to a company, by customers, about a price.

### 5.3 A narrower claim

What survives is a two-step claim, and the evidence is strong only for the first step. Private pricing generates private grievances, concentrated among builders, with a remedy in the vendor's hands. Those grievances become governance only when some institution picks them up: a finance ministry that sees a dollar outflow, a competition authority, a development agency with a compute budget. Brazil and India, which the World Bank names as leading the middle-income share of ChatGPT traffic [@worldbank2025factsheet], are also two that have committed public money. We cannot say that one caused the other, and Brazil's plan gives sovereignty and development as its reasons.

Kim, Tadepalli and Levine offer the strongest reason to think price is the wrong target. In their trade model AI can compress wages across countries while widening the gap between them, because ownership of AI capital sits in rich countries [@KimTadepalliLevine2026Inequality]. Cheaper subscriptions do nothing about ownership. A country could reach full price parity and still send its AI rents abroad.

### 5.4 Compute credits and company scrip

Universal basic compute answers a question about ownership with an allotment of use. Altman has floated a "compute budget" for everyone on Earth [@altman2025three]. Petreski's objection is that "a payment that only its issuer redeems is scrip", and that an equal split of the world's AI compute would be worth roughly $61 to $93 per person a year [@petreski2026compute]. OpenAI's $200 plan comes with $200 of its own API credits [@openai2026pro], and its policy research programme offers up to $1 million in the same currency [@openai2026ipage]. A compute benefit should be redeemable with any qualifying vendor, open-weight hosts included, and priced in money. Otherwise a treasury in Nairobi would be buying market share for a company in San Francisco.

Greenblatt raises the opposite worry, that local and open AI will not be competitive with the large labs, so that subsidising it buys second-best capability [@Greenblatt2025Mitigating]. Portability handles both objections. The holder decides, month by month, whether the frontier is worth it.

## 6. Cost-floor breakthroughs and arbitrage-resistant mechanisms

### 6.1 What got cheap

Four engineering trends push the floor down. Sparse mixture-of-experts models activate a fraction of their weights: DeepSeek-V3 has 671 billion parameters and uses 37 billion per token [@DeepSeekAI2024V3]. Distillation moves reasoning into small models: a 32-billion-parameter distillation of DeepSeek-R1 scores 72.6% on AIME 2024 [@DeepSeekAI2025R1]. Extreme quantisation makes local use possible: a native 1-bit model with 2 billion parameters needs 0.4 GB of memory outside its embeddings and 29 milliseconds a token on a CPU [@Ma2025BitNet]. And tokenizers are converging: parity-aware training cuts inequality in token counts across languages by up to 89% [@foroutan2025parity].

The API price list shows the result. On 25 December 2026 OpenAI's GPT-6 Luna and Anthropic's Haiku 5.5 each cost $0.10 per million input tokens and $0.50 per million output (Haiku for prompts up to 100,000 tokens, five times more above that), a fortieth of Opus 5.6 and an eightieth of GPT-6.3 Astra or Fable 5.2. DeepSeek's V4.1 Flash is close behind at $0.15 off-peak and $0.30 at peak [@openai2026api; @anthropic2026pricing; @deepseek2026pricing].

### 6.2 What ate the savings

An agentic coding task consumes 2.0 million tokens on average, about 1,700 times a single round of reasoning [@Bai2026Agents]. At Sonnet 5.6's input price the input side alone costs between $0.20, if every token is a cache hit, and $4.00, if none is. The upper figure is 0.06 hours of median developer pay in the United States, 0.45 in India and 2.2 in Nigeria. It is the same second wall reached by another route.

On whether cheaper tokens raise total spending, the evidence is split. Demirer and co-authors estimate short-run price elasticities just above one and see limited scope for a Jevons effect [@demirer2025emerging]. The OpenRouter study finds usage only 0.5 to 0.7% higher where prices are 10% lower, with some Jevons behaviour among very cheap models, and average prompts that have grown fourfold [@Aubakirova2026OpenRouter]. Tokens per task are rising quickly whichever is right. Cost floors help people who want yesterday's task done. They have not lowered the price of keeping up.

### 6.3 Does a cheap tier cannibalise?

The usual objection to a cheaper plan is that existing subscribers will trade down. UK bank data now measure this. Of the people who bought ChatGPT Go, 70.2% had never paid for AI before and 11.9% moved down from a dearer ChatGPT plan [@datta2026whopays]. The authors conclude that the tier brought in new users more than it poached old ones.

A simple calculation carries that to other countries. Let *G* and *L* be the monthly prices, net of tax, of the low and standard tiers, *k* the monthly cost of serving a low-tier user, and *r* the number of buyers who trade down for each buyer who is new to the vendor's paid base. The low tier raises profit if *G* − *k* > *r*(*L* − *G*), ignoring any saving on serving those who leave Plus. In the UK data *r* is 0.119/0.881, or 0.14, if everyone who did not trade down counts as new revenue. Counting only those who had never paid gives 0.17. Table 5 applies 0.14; at 0.17, India's serving budget falls to $1.16.

**Table 5. What a cheap tier can afford**

| Country | Go net of tax, US$ | Plus net of tax, US$ | Break-even ratio of downgrades to new buyers | Serving budget at UK downgrade rate, US$/month | Uncached input that budget buys: GPT-6 Luna / Sonnet 5.6 / GPT-6.3 Astra (million tokens) |
|---|---:|---:|---:|---:|---:|
| United States | 8.00 | 20.00 | 0.67 | 6.38 | 63.8 / 3.19 / 0.80 |
| UK | 7.46 | 21.30 | 0.54 | 5.59 | 55.9 / 2.79 / 0.70 |
| India | 3.64 | 18.22 | 0.25 | 1.67 | 16.7 / 0.83 / 0.21 |
| Brazil | 7.08 | 17.69 | 0.67 | 5.65 | 56.5 / 2.82 / 0.71 |
| Nigeria | 4.64 | 20.90 | 0.29 | 2.45 | 24.5 / 1.22 / 0.31 |

*Prices from OpenAI's checkout files, net of any tax included in them. API input list prices, 25 December 2026; output tokens cost five times as much. List prices exceed the vendor's own marginal cost, so token quantities are conservative.*

Two conclusions follow. The cheap tier clears the bar comfortably in every country shown: India could absorb a downgrade ratio of 0.25, well above either British estimate, before serving costs. And the budget left for serving is thin. An Indian Go subscriber can be given about 0.8 million uncached Sonnet input tokens a month before the plan loses money at list prices, less than half of one average agentic task. That is an honest commercial reason why Go limits agent use, and it is the hardest constraint on every proposal below.

### 6.4 Mechanisms that survive resale

**Meter the discount.** Discount a fixed block of tokens and nothing beyond it. If the block is worth $5 at list price and sells for $2, a reseller gains at most $3 per verified account per month. Networks of 20,000 accounts exist, so that alone still allows $60,000 a month, and the cap has to be paired with verification. Bergemann, Bonatti and Smolin's optimal menu already has this form, a budget the buyer allocates across models priced at marginal cost [@bergemann2026menu]. Unmetered regional plans are the ones that leak.

**Sell fewer tokens of the good model.** Go gives a builder many tokens of a weaker model and an advertisement. A builder plan at the same price would give a small number of frontier-agent tokens. The serving budget in Table 5 is identical. The difference is who shows up: the first attracts casual chat, the second attracts people with something to build.

**Verify the builder and the payment instrument.** Eligibility can rest on a locally issued card or instant-payment account, a phone number, and evidence of work such as a repository history or enrolment. None is strong alone. The design works if together they cost a fraud ring more than $3 per account per month, which is an assumption a pilot should test.

**Index and maintain the price list.** Re-setting local prices each quarter against the exchange rate would cost nothing and would have caught Colombia.

**Normalise allowances by language.** Where limits are counted in tokens, count them in language-adjusted tokens. For Hindi this is a factor of 1.6. For Amharic it is 5.9 and would be expensive per user, though the number of users is small.

**Make public vouchers portable.** A public programme aimed at people should fund a monthly balance redeemable with any vendor that accepts the voucher at list price or better. This lets a small treasury act as a bulk buyer without choosing a champion. A year of Plus for 100,000 builders is $24 million at the US list price, about 2.2% of the outlay of India's AI Mission, and $12 million, 1.08%, as metered use at half price off-peak.

Anthropic's S-1/A states an intent to direct "a meaningful portion of our resources, which may include compute" toward broad access (p. 151) and lists "programs designed to make Claude accessible to underserved communities" (pp. 149, 243). It has placed 846,840,960 non-voting Class N shares, 5% of fully diluted shares, in an Anthropic Public Benefit Fund whose allocations its board controls, and the board may add up to 2% of outstanding shares at each 50% share-price milestone (pp. 13, 149). The same filing warns that "the availability of free tiers may cannibalize potential paid subscriptions" (p. 82) and names no developing-country programme [@anthropic2026s1a]. A non-transferable, metered voucher meets that objection: it can be neither resold nor used in place of a plan its holder would have bought.

We rank them by evidence. Price maintenance needs none. A metered builder tier rests on UK downgrade data that may not travel. Portable vouchers rest on argument alone and should be piloted before being scaled.

## 7. Limitations, cruxes and quantitative falsifiers

### 7.1 Limitations

The interviews and usage data come from one vendor and describe people already using its product. Whoever was priced out entirely, or never heard of Claude, is missing, which probably understates cost complaints in poor countries. Prices for the 130-country analysis come from another vendor, OpenAI. We assume the two face similar markets; Claude's iOS prices for Pro in our panel sit close to ChatGPT's in most countries.

OpenAI has run free-trial promotions of Go in India [@openai2026goindia], so Indian paid-plan counts and price responses are hard to read.

Developer pay is self-reported by people who answer a survey in English, which favours the well paid. It is also gross. We found no comparable net series and enter net pay as missing. The three marked medians rest on fewer than 30 people. ILO earnings for Nepal date from 2017 and for Kenya from 2019. All ratios are nominal, which is correct for an imported service priced in dollars; pay at purchasing-power parity is in the panel for readers who want it.

Requests in interviews were tagged by a language model. Our keyword test is English-only, which in India or Egypt selects richer and more educated respondents. The exploratory results in sections 4 and 5 were not corrected for the number of things we tried.

Several inputs are secondary: the ChatGPT payer count, the US card-data figure and the rupee launch date were read in press or analyst accounts because the originals refused automated access or are not public. Anthropic's accounts were read in its S-1/A, including Note 8, and match the table file of its final prospectus. Demirer and co-authors and Dubois and co-authors were read as abstracts.

### 7.2 Cruxes

Three disagreements decide how much of this paper matters. The first is whether the ratio measures price or poverty; our data mostly cannot tell, and Section 3.4 says so. The second is whether the second wall lasts. If agentic work of current quality runs at Luna prices within a year, the $200 tier becomes a luxury and the wall falls without anyone's help. If the frontier keeps getting dearer to run, it stands. The third is whether builders in poorer countries would do more with access than without it. Nothing here measures what they would build.

### 7.3 What would change our minds

1. **Price does not bind.** A vendor launches a frontier-model plan at under 1% of median developer pay in three or more countries where Plus now costs over 2%, and paid accounts per head rise by less than 25% relative to matched countries within six months.
2. **The Chinese-vendor result is noise.** In the 2027 Stack Overflow data, with 40 or more countries, the partial correlation between Chinese-vendor use and inverse developer pay, given income, is below 0.15. The test is of pay; price adds nothing once pay is known.
3. **Exclusion is overstated.** Representative surveys in eight or more low- and middle-income countries find that the share of AI users who pay has a rank correlation with the price-to-wage ratio above −0.3. Argentina is one point in this direction already.
4. **Cheap tiers cannibalise.** Transaction data from India or Brazil show more than 0.25 or 0.67 downgrades, respectively, for each new payer. Those are break-evens before serving costs, so the true thresholds are lower.
5. **The governance link is stronger than we say.** In the next interview wave, price complainers in countries under $13,000 mention public provision more often than regional pricing, by the strict patterns in our script.
6. **The second wall is falling.** The list price of an average agentic coding task on a then-current frontier model drops below 0.1 hours of median Nigerian developer pay. At uncached Opus 5.6 input prices it is 4.4 hours today.

Each can be checked by someone else with public data, except the first and fourth, which a vendor could settle tomorrow by publishing numbers it already has.

## 8. Conclusion

The common complaint about AI pricing is half right. Twenty dollars does not shut out most salaried developers in Brazil or India. It is a heavy cost for people on ordinary professional pay in Nigeria, Egypt or Pakistan, and the tiers that sell agentic work by volume take a large share of developer pay in the poorest countries here. Lower-paid developers use Chinese models more, an effect of pay rather than of the price list, and those who complain about price ask the vendor for regional pricing far more often than they ask for a public alternative. For now the remedy is commercial: a small metered allowance of the good model at a price tied to local pay. If the labs leave that undone, someone with a public budget may eventually do it for them, on worse terms for everybody.

## Data and code

The panel is `data/bui_wp001_panel.csv`. `scripts/run_analysis.py` rebuilds the panel, tables, figures and almost every computed number in the text from files in `data/raw`; a few inputs and simple derivations are typed in. Sources, access dates and gaps are in `data/sources.json`; the 25 reviewed works, each with what it gets right and what it misses, are in `data/canon.json`.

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
- [openai2026industrial] OpenAI (2026). *Industrial Policy for the Intelligence Age: Ideas to Keep People First*. Company policy paper (web page carries an update dated 2026-06-09). <https://cdn.openai.com/pdf/561e7512-253e-424b-9734-ef4098440601/Industrial%20Policy%20for%20the%20Intelligence%20Age.pdf>
- [openai2026ipage] OpenAI (2026). *Industrial policy for the Intelligence Age (web page)*. Accessed 2026-12-25. <https://openai.com/index/industrial-policy-for-the-intelligence-age/>
- [openai2026limits] OpenAI (n.d.). *Understanding ChatGPT and Codex shared usage limits*. Accessed 2026-12-25. <https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits>
- [openai2026pricing] OpenAI (n.d.). *ChatGPT pricing page*. Accessed 2026-12-25. <https://chatgpt.com/pricing/>
- [openai2026pro] OpenAI (2026). *About ChatGPT Pro tiers*. Accessed 2026-12-25. <https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers>
- [openai2026wallet] OpenAI (2026). *Introducing ChatGPT Wallet*. Accessed 2026-12-25. <https://openai.com/index/introducing-chatgpt-wallet/>
- [petreski2026compute] Vanja Petreski (2026). *Universal Basic Compute: What Your Share Would Be Worth*. Personal blog (not peer reviewed). <https://vanja.io/universal-basic-compute/>
- [petrov2023unfairness] Petrov, La Malfa, Torr, Bibi (Oxford) (2023). *Language Model Tokenizers Introduce Unfairness Between Languages*. Accessed 2026-12-25. <https://arxiv.org/pdf/2305.15425>
- [prism2024] Kirk et al., arXiv:2404.16019 (2024). *The PRISM Alignment Dataset*. Accessed 2026-12-25. <https://arxiv.org/abs/2404.16019>
- [reuters2026genai] Reuters Institute (2026). *Generative AI and News Report 2026*. Accessed 2026-12-25. <https://reutersinstitute.politics.ox.ac.uk/sites/default/files/2026-10/Simon%20et%20al%20-%20Generative%20AI%20and%20News%20Report%202026%20FINAL.pdf>
- [shadow2026] Zhang et al., arXiv:2603.01919 (2026). *Real Money, Fake Models: Deceptive Model Claims in Shadow APIs*. Accessed 2026-12-25. <https://arxiv.org/abs/2603.01919>
- [stackoverflow2024] Stack Overflow (2024). *Stack Overflow Developer Survey 2024, public response data*. Accessed 2026-12-25. <https://github.com/StackExchange/Survey/raw/refs/heads/main/packages/archive/2024/results.csv>
- [stackoverflow2025] Stack Overflow (2025). *Stack Overflow Developer Survey 2025, public response data*. Accessed 2026-12-25. <https://github.com/StackExchange/Survey/raw/refs/heads/main/packages/archive/2025/results.csv>
- [stackoverflow2026] Stack Overflow (2026). *Stack Overflow Developer Survey 2026, public response data*. Accessed 2026-12-25. <https://github.com/StackExchange/Survey/raw/refs/heads/main/packages/archive/2026/survey_results_public.csv>
- [statcounter2026] StatCounter (2026). *Platform Comparison by country (CSV endpoint, statType_hidden=comparison)*. Accessed 2026-12-25. <https://gs.statcounter.com/chart.php?statType_hidden=comparison&region_hidden=US&device_hidden=desktop%2Bmobile%2Btablet%2Bconsole&csv=1>
- [steam2020vpn] TechPowerUp (2020). *Steam Updates Pricing Restrictions to Combat VPN-based Exploitation of Regional Pricing*. Accessed 2026-12-25; secondary source. <https://www.techpowerup.com/270490/steam-updates-pricing-restrictions-to-combat-vpn-based-exploitation-of-regional-pricing>
- [steam2023usd] PC Gamer (2023). *Valve is dropping local currency support for Turkey and Argentina*. Accessed 2026-12-25; secondary source. <https://www.pcgamer.com/valve-is-dropping-local-currency-support-for-turkey-and-argentina-amid-exchange-rate-volatility-moving-to-regionalized-usd-pricing-for-25-countries>
- [techcrunch2026india] TechCrunch reporting (2026). *OpenAI India weekly users (search result)*. Accessed 2026-12-25; secondary source. <https://techcrunch.com/?p=3094890>
- [techcrunch2026payers] TechCrunch (reporting OpenAI's statement) (2026). *OpenAI rolls out Dots agent to ChatGPT Plus*. Accessed 2026-12-25; secondary source. <https://techcrunch.com/2026/12/02/openai-rolls-out-dots-agent-to-chatgpt-plus/>
- [techish2026payers] tech-ish (reporting OpenAI press briefing) (2026). *ChatGPT now has more than 100 million paying subscribers*. Accessed 2026-12-25; secondary source. <https://tech-ish.com/2026/12/02/chatgpt-100-million-paying-subscribers/>
- [tiktoken2026] OpenAI (n.d.). *tiktoken 0.12.0 encodings cl100k_base, o200k_base, o200k_harmony (installed locally)*. Accessed 2026-12-25. <https://github.com/openai/tiktoken>
- [unsg2025financing] UN Secretary-General (2025). *Innovative voluntary financing options for AI capacity-building (A/79/966)*. Accessed 2026-12-25. <https://www.un.org/digital-emerging-technologies/sites/www.un.org.digital-emerging-technologies/files/A_79_966-EN.pdf>
- [unsg2026challenges] United Nations Secretary-General (2026). *Unique challenges faced by developing countries in artificial intelligence capacity-building: Report of the Secretary-General (A/80/817)*. UN General Assembly document A/80/817. <https://documents.un.org/api/symbol/access?s=A/80/817&l=en>
- [worldbank2025dptr] World Bank (2025). *Digital Progress and Trends Report 2025: Strengthening AI Foundations (Overview)*. World Bank flagship report. <https://openknowledge.worldbank.org/server/api/core/bitstreams/d2ac1ea9-b70e-4080-b5de-8b31098e992f/content>
- [worldbank2025factsheet] World Bank (2025). *World Bank factsheet: Strengthening AI Foundations*. Accessed 2026-12-25. <https://www.worldbank.org/en/news/factsheet/2025/11/21/strengthening-ai-foundations-emerging-opportunities-for-developing-countries>
- [worldbank2026wdi] World Bank (n.d.). *World Bank WDI NY.GDP.PCAP.CD, all economies*. Accessed 2026-12-25. <https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.CD?format=json&mrnev=1&per_page=400>
- [youtube2024vpn] Android Authority (Google statement) (2024). *VPN workarounds for cheaper YouTube Premium subscriptions failing*. Accessed 2026-12-25; secondary source. <https://www.androidauthority.com/youtube-premium-vpn-cheap-subscription-clampdown-3452674/>
