---
title: "The Second Wall: AI Subscription Prices, Skilled Wages and the Politics of Access in 23 Countries"
author: "Bureau for Universal Intelligence"
series: "Working Paper No. 001"
date: "25 December 2026"
revised: "30 December 2026"
bibliography: BUI_WP001.bib
---

# The Second Wall: AI Subscription Prices, Skilled Wages and the Politics of Access in 23 Countries

**Bureau for Universal Intelligence, Working Paper No. 001. 25 December 2026.**

## Abstract

Of the 23 countries for which I have wage data, I have Claude usage data for 22. The rank correlation between Claude usage per capita and the percentage of pay needed to buy ChatGPT Plus is −0.83, but controlling for GDP per capita it’s 0.02.

The median list price of ChatGPT Plus across the 130 countries I looked at is $20 a month. At local checkout prices that’s 0.16% of median gross monthly developer pay in the US, 1.4% in India and 7.2% in Nigeria. The $200 version of ChatGPT Pro costs the equivalent of 1.6%, 14% and 68%, respectively. I don’t think these data identify a price effect. GDP per capita does at least as good a job of predicting usage, requests for cheaper access and requests for safer AI.

Of the 186,279 Claude users whose published interviews I could match to a country, those whose most recent use of AI was for software or automation were 3.6 percentage points more likely to request cheaper AI than were other Claude users in their country. In countries with GDP per capita under $13,000, Claude users requesting cheaper AI in English mentioned regionally differentiated prices 4.6 times as often as free AI for all, a right to AI or publicly provided AI. Both of these last results are exploratory.

## 1. The question

ChatGPT Pro costs $200 a month in the US. In Brazil, where I live, it cost, on 25 December 2026 and at that day’s exchange rate, the equivalent of $177.02. But in terms of effort, Pro is more expensive in Brazil. At median developer wages it costs the equivalent of 13.2 hours of work a month here, versus 2.8 in the US.

I’m a law student who uses AI a lot for research, writing and programming (the website this paper is on, for instance, is AI-built), so it struck me as worth finding out what AI would cost me a month if I lived in the US. I use programmer wages because, although I program a lot, I don’t make programmer money. It’s the best way I’ve found of comparing like with like across countries, albeit a poor guide to what things cost me.

ChatGPT Plus gets developers past the first wall. It comes with a coding agent, albeit one with limits on how much you can use it [@openai2026limits; @openai2026pricing]. Once they’ve used up what they’re allowed to do with it, developers can try again later, use something else or pay to keep going. What it costs to keep going is what I call the second wall.

How important the second wall is will depend on the alternatives. See Bergemann, Bonatti and Smolin [@bergemann2026menu] on why token vendors might want to offer subscription plans. On the API side, where tokens can be purchased directly, Demirer et al. [@demirer2025emerging] find open models are 90% cheaper than similar closed models.

Oh [@oh2026localised] compares the price of ChatGPT Plus to average incomes, finding it ranges from 0.65% of a month’s income in the typical rich country to 29% in the typical poor one. Popescu-Apreutesei and Iosupescu [@popescu2026aihours] do something similar for 43 OECD and EU countries. Their ‘AI Hours’ are based on modelled net earnings for a hypothetical single worker without children earning the average wage. I use median gross developer pay as reported by developers themselves.

Countries where subscriptions are cheap relative to wages may well have other advantages, too. High-income countries are home to 77% of the world’s colocation data centre capacity [@worldbank2025dptr] and the IMF expects AI to increase growth by more than twice as much in advanced as in low-income economies [@cerutti2025gap]. Before looking at the data my hypothesis was that, compared to just knowing GDP per capita, knowing the price of ChatGPT and local wages would tell me more about AI usage.

The UN Secretary-General has called for an AI fund, initially backed by about $3bn in contributions over two to four years [@unsg2026challenges]. OpenAI has floated the idea of a ‘Right to AI’ [@openai2026industrial] and Anthropic that of AI taxes, dividends and wealth funds should AI significantly disrupt labour markets [@anthropic2026framework]. If people tell AI companies their products are too expensive, how often do they suggest publicly backed solutions?

## 2. Data and method

### 2.1 Data

OpenAI publishes the prices it charges in different countries in a configuration file which can be publicly accessed [@openai2026pricing]. On 25 December 2026 I scraped the prices, currencies and whether taxes are included for each ChatGPT subscription in 130 countries, adding on the tax where this is charged at point of sale and a rate provided. Where I had no rate I left the price alone. An alternative calculation using statutory tax rates where possible is in the country data.

I converted local-currency prices into dollars using exchange rates on that day [@erapi2026]. To sanity-check my numbers I compared them to Google and Claude subscription prices scraped from Google’s country-specific pages and Apple’s app stores, respectively.

Usage of Claude I measure using the Anthropic Economic Index, which divides a country’s share of Claude.ai conversations by its share of the global working-age population [@anthropic2026aei]. So 1 indicates a country’s usage is in line with what we’d expect given its working-age population. I use monthly data pooling Max, Pro and free accounts from April 2024 to October 2026. Ethiopia is missing.

To get a sense of what developers earn I pooled responses from employed professional developers to the 2024, 2025 and 2026 Stack Overflow Developer Surveys [@stackoverflow2024; @stackoverflow2025; @stackoverflow2026] and divided median annual gross compensation, in dollars as reported, by 12. Sample sizes range from 10,073 in the US to 10 in Madagascar. I’ve flagged Madagascar, Ethiopia (n = 17) and Saudi Arabia (n = 29) with a † in Figure 1 and Table 1, as I have fewer than 30 responses for each.

As an alternative I use the ILO’s average gross monthly earnings of professionals (ISCO-08 major group 2) [@ilostat2026]. Across the 21 countries for which I have both measures, Spearman’s rank correlation between them is 0.92. In Nigeria, for instance, developer-reported median wages are several times the average for professionals more broadly.

From 29 September to 7 October 2026 Anthropic interviewed 490,074 people who use Claude, asking them, inter alia, how Anthropic could improve [@anthropic2026halfmillion]. It published the distribution of responses by country for all interviews and the full text of 187,098 of them [@anthropic2026transcripts]. Of the latter I was able to match 186,279 to a country.

Someone who asks Anthropic for a new feature or a higher usage limit counts as wanting better ‘access’. For comparisons across countries I use Anthropic’s narrower category of people wanting better access mainly because of cost, as well as its category for people wanting AI developed more safely. For comparisons across individuals I use the ‘Lower prices’ tag in the published interviews.

I’m not aware of data on the proportion of ChatGPT users who pay for it broken down by country. The next best things I’ve got are global figures, data from UK bank and card transactions and a Reuters Institute survey covering nine countries [@datta2026whopays; @reuters2026genai].

### 2.2 Isolating the effect of prices from income

If ChatGPT Plus cost $20 a month everywhere then the ratio of the price of ChatGPT Plus to wages would just be $20 times the inverse of wages. We could find a correlation with AI usage without anyone paying attention to the price of ChatGPT!

In fact the price of Plus doesn’t vary all that much. Across the 23 countries the rank correlation between GDP per capita and the ratio of the checkout price of Plus to median gross monthly developer pay is −0.89. I’ll refer to the latter as the price-to-wage ratio.

Income per person is going to be correlated with, e.g., the supply of work that can be done using software, access to computers, education, electricity (an estimated 600 million people in sub-Saharan Africa don’t have it [@Mousa2026Leapfrog]) and so on. So before looking at the data I specified that if GDP per capita is at least as strongly correlated with an outcome as the price-to-wage ratio is, I wouldn’t claim to have isolated an effect of price net of income.

I hypothesised that where Plus takes a larger share of pay, people would use Claude less per capita (H1), ask more often for better access on financial grounds (H2), ask less often for AI to be developed more safely (H3) and devote a greater proportion of their Claude usage to coding (H4). What I call coding here is Anthropic’s somewhat broader category of computer and mathematical occupations.

I calculate Spearman’s rank correlations and use 20,000 permutations to get p-values, applying Holm’s correction for the four tests. I count a result as supporting a hypothesis if it has the expected sign and the adjusted p-value is below 0.05. I also leave each country out in turn and calculate partial rank correlations controlling for income.

I didn’t specify in advance which month to use or whether to use the broader or narrower definition of access for H2. I use the most recent month, October 2026, and the narrower definition. I report the alternatives in Section 3.4. I treat the rest of the analysis as exploratory. My original specification and subsequent amendments, including the checks on small samples I added after seeing the results, are in `data/prespec.json`.

### 2.3 How many people pay for ChatGPT?

The statistic I’m after is the fraction of people who use ChatGPT in a given country each week who also pay for ChatGPT. The best I can do is use overall statistics. As of 2 December 2026 OpenAI reportedly had over 100m paying ChatGPT subscribers [@techcrunch2026payers; @techish2026payers], including businesses, and 1.2bn people using ChatGPT each week, the latter of which I could also find on OpenAI’s website [@openai2026wallet].

If there are 100m paying ChatGPT subscribers then that’s 8.3% of 1.2bn weekly ChatGPT users, although this assumes each subscription corresponds to a different weekly user and doesn’t tell us the fraction who pay personally. If instead there are 120m paying subscribers, that’s 10%. I chose the latter figure because in September 2026 OpenAI said over 90% of people using its products each week used them for free [@openai2026impact]. These are only back-of-the-envelope scenarios given the different reference dates and products covered.

To make this a bit more concrete I gave each of 136 economies the same share of weekly ChatGPT users as its share of all the generative AI users I could count across those economies. I used Microsoft’s estimates of the fraction of 15–64-year-olds using generative AI in the first quarter of 2026 [@microsoft2026q1] and World Bank population data [@worldbank2026wdi]. How well this describes ChatGPT usage I don’t know. Even the gap Microsoft estimates in generative AI usage between the ‘Global North’ and ‘Global South’ went from 10.6 percentage points in late 2025 to 12.6 in the second quarter of 2026 [@microsoft2026diffusion].

On this reckoning India accounts for 23% of ChatGPT users. Suppose every single one of the 100m paying subscribers lived in India. Even then at most 36% of the people I’ve assigned to India would pay. For almost every other country this exercise tells me that at most 100% pay, which I knew already. The lower bound in each country is zero.

If I further assume that the fraction of ChatGPT users who pay doesn’t decrease with GDP per capita, then if some fraction of ChatGPT users in India pay, at least that fraction of users in each richer country must also pay. Dividing 100m by the estimated number of ChatGPT users in India *and in every richer country* gives an upper bound of 9.5% for India (8.7% for Nigeria and 18.5% for Brazil).

OpenAI said on 18 February 2026 that over 100m people in India used ChatGPT each week and on 27 February that over 900m people did so worldwide [@openai2026indiausers; @openai2026worldusers]. Dividing one lower limit by the other gives 11%, which needn’t be India’s share even if both figures referred to the same day. But say it was 11%. Giving India that share and apportioning the rest as before raises the first upper bound from 36% to 76% and the second only from 9.5% to 9.7%.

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

*The first column of figures estimates users of any generative AI service aged 15–64, in millions. I use each country’s share of that total to apportion 1.2bn weekly ChatGPT users. The next three columns give upper bounds. With the income restriction, the fraction paying can stay the same or rise as GDP per capita rises. A bound of 100% tells us nothing. The last column gives separate estimates from surveys and payment records [@bitkom2026; @datta2026whopays; @lds2026nber; @reuters2026genai]. NA means I have no estimate.*

I have some doubts about my second assumption. Of the nine countries in the Reuters survey the poorest, Argentina, is the only one in Latin America. There 10% of adults said they’d personally paid for AI, twice the fraction in the UK, although Plus costs 1.6% of monthly GDP per capita in Argentina and 0.5% in the UK. Across the nine countries the rank correlation between income and the fraction paying is 0.36 (p = 0.34).

The Reuters Institute asked adults about paying for AI generally. To test my assumption I’d have to ask weekly ChatGPT users about paying for ChatGPT. In the US, for instance, 13% of adults said they paid for AI, as against 2.9% going by card records [@lds2026nber]. In the UK the survey and bank figures both happen to be about 5%.

## 3. Subscription prices, wages and usage

### 3.1 What does OpenAI charge where?

Of the 130 countries for which I have prices, 69 are billed in US dollars. The highest list price I found for ChatGPT Plus was in Colombia. At the exchange rate on the day I looked, 99,900 Colombian pesos came to $29.18, more than I’d have paid in Hungary, Denmark or the UK. Brazil, Canada and the Philippines were among the cheapest.

I’d be wary of concluding OpenAI particularly wants to charge Colombians a lot for ChatGPT. Leaving the price in pesos alone and letting the exchange rate do the work could have much the same effect. I have precisely one day’s prices.

![Figure 2. ChatGPT list price against income](../figures/fig2_price_vs_income.svg)

Say I live in a country with a tenth the GDP per capita of yours. Fitting a line to the log prices and log incomes in Figure 2, I’d expect to pay about 9% less than you for Plus and 29% less for Go. The income elasticity of the list price is 0.041 for Plus (SE 0.005), 0.041 for the $200 plan, about 0.02 for the $100 and $500 plans and 0.15 for Go, which ranges from $4.07 to $9.95.

At checkout Plus costs over 2% of monthly GDP per capita in 70 of 130 countries, Go in 26 and the $200 plan in 129. I borrowed the 2% from the Broadband Commission [@broadbandcommission2018target2], whose target is for entry-level broadband in low- and middle-income countries and uses GNI per capita. I use it simply as a point of comparison.

DellaVigna and Gentzkow [@dellavigna2019uniform] estimate that the median US retail chain they studied forwent $16m a year in profits by charging much the same price across stores. I’d be interested in the corresponding figure for ChatGPT. Go, the plan whose price varies most with income, may show ads, excludes GPT-5.6 Sol and gives limited access to Codex [@openai2026go]. Anthropic has no paid plan cheaper than Pro [@anthropic2026plans].

### 3.2 Two walls

For about as much work as it takes a Brazilian developer to buy a month of Pro (13.2 hours), a Nigerian developer can buy a month of Plus (12.4 hours, or $22.57). I’ve assumed a 40-hour week, 52 weeks a year, throughout.

Of course, if I’ve already paid for Plus, what I’m interested in is how much more I’d have to pay to keep going. Switching to the $200 plan would cost me an additional $159.33 a month in Brazil and $180 in the US. At median developer wages that’s 11.8 hours of additional work here and 2.5 there.

**Table 1. ChatGPT prices as a share of one month’s median gross developer pay**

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

*I’ve pooled the 2024–2026 Stack Overflow surveys. Pay is in nominal US dollars before tax. † Fewer than 30 responses in Madagascar (n = 10), Ethiopia (17) and Saudi Arabia (29). The last column uses ILO average monthly gross earnings of professionals, 2017–2025 depending on country. Singapore reports a median for full-time residents. Morocco has no series and I excluded Madagascar’s because it fell below the statutory minimum wage. Checkout prices include tax where OpenAI specifies a rate.*

![Figure 1. Price as a share of monthly developer pay](../figures/fig1_price_to_developer_pay.svg)

I’d have to work 1.3 hours a month for Plus at the Brazilian developer median, as against 0.3 in the US, 2.4 in India and 5.9 in Indonesia. For the $200 plan the corresponding fractions of a month’s pay are 7.6%, 1.6%, 14% and 34%. The $100 plan alone costs 0.8% in the US, 7% in India and 33% in Nigeria. The $500 plan would cost 95% of a month’s pay in Nepal and 159% in Nigeria.

In Nigeria even my choice of occupation makes a rather large difference. Plus takes 7.2% of the median developer’s pay and 44% of the average professional’s. The latter figure is 16% in Egypt and 16% in Pakistan. I suspect part of what I’m picking up here is who answers a survey of developers in English.

One Nigerian respondent, whose last use of AI was for software or automation, gave both the price and what they earn in the same answer [@anthropic2026transcripts].

“Anthropic $20 plan is #33500 here in Nigeria. My salary monthly is roughly above #45,000.”

An assistant professor in Egypt earning 11,000 Egyptian pounds said they couldn’t pay ‘for the full version every month’. An Indian paying ₹2,000 a month said it was 10% of their salary. A Brazilian reckoned the 20x plan could take over 20% of a well-paid developer’s salary [@anthropic2026transcripts]. A teacher in Cameroon said a subscription ‘costs a quarter of my salary’ (in Anthropic’s translation from French) [@anthropic2026halfmillion]. Given where I went looking for these examples, mostly among people asking for lower prices, I’ve no idea how typical they are.

### 3.3 What if I write in Portuguese?

I took the same set of sentences in English and Portuguese from FLORES-200 and counted the tokens using OpenAI’s `o200k` encoding [@flores2022; @tiktoken2026]. In English I got 52,421 tokens. In Portuguese I got 64,248. Say I’m paying by the token to have the text summarised. Before the model has written a word of the summary I’ve already spent about 23% more on the Portuguese version.

Relative to English I get 1.23 times as many tokens in Portuguese, 1.38 in Arabic, 1.57 in Hindi, 1.66 in Urdu, 2.13 in Yoruba (which also uses the Latin alphabet) and 5.86 in Amharic. With the older `cl100k` encoding I got 4.8 for Hindi and 3.0 for Arabic, much as Petrov et al. and Ahia et al. found in 2023 [@ahia2023cost; @petrov2023unfairness].

If I’ve paid for a month’s use and both versions fit in my allowance, of course, the extra cost to me of writing in Portuguese is zero. It’s when I try to do something else with what’s left of the allowance that I might notice the difference. ChatGPT and Codex share usage limits to which tokens count [@openai2026limits]. There’s also the question of how much text I can fit in the context window to begin with.

I couldn’t repeat the exercise for Claude without an API account. Anthropic says that, for the same text, its tokeniser from version 4.7 onwards produces about 30% more tokens than its predecessor [@anthropic2026tokenizer].

### 3.4 How well did I do?

**Table 2. Pre-specified hypotheses**

| Hypothesis (expected sign) | n | ρ with price-to-wage | Holm p | Leave-one-out range | ρ with log GDP per capita | Partial ρ, price-to-wage given GDP (p) | Partial ρ, GDP given price-to-wage |
|---|---:|---:|---:|---:|---:|---:|---:|
| H1: Claude usage per capita index (−) | 22 | −0.83 | <0.001 | −0.88 to −0.81 | 0.92 | 0.02 (0.926) | 0.70 |
| H2: Wants better access, mainly because of cost (+) | 23 | 0.85 | <0.001 | 0.83 to 0.87 | −0.88 | 0.32 (0.150) | −0.50 |
| H3: Wants safer AI (−) | 23 | −0.72 | <0.001 | −0.81 to −0.68 | 0.77 | −0.13 (0.552) | 0.40 |
| H4: Coding share of usage (+) | 22 | 0.15 | 0.501 | 0.07 to 0.32 | −0.16 | 0.02 (0.942) | −0.05 |

*Spearman rank correlations. H1 and H4 use October 2026 data and exclude Ethiopia. H2 and H3 use interviews from 29 September to 7 October. Prices are from December. The Holm column adjusts permutation p-values for four tests. For H2 I get ρ = 0.60 using the broader access category (n = 23) and 0.85 using requests for lower prices in the public interviews. Dropping Madagascar, Ethiopia and Saudi Arabia, with fewer than 30 pay responses each, gives −0.81, 0.84, −0.76 and 0.17 in the first ρ column (n = 20).*

Had I stopped at the first column of correlations in Table 2, I’d have thought I’d done rather well. The more of a developer’s pay it takes to buy Plus, the less people use Claude per capita (ρ = −0.83), the more often they ask for better access on cost grounds (0.85) and the less often they ask for safer AI (−0.72). All three survive the Holm correction. I can drop any one country and keep all three signs. Substituting the ILO figures for developer wages I get −0.87, 0.85 and −0.74.

But I’d have done at least as well on all three counts had I saved myself the trouble of collecting prices and wages and just looked up GDP per capita.

Take usage, where I get a correlation of −0.83. Controlling for GDP per capita I get 0.02. If instead I control for how much of a month’s pay Plus costs, the correlation between GDP per capita and usage is still 0.70. For the two sorts of requests I get partial correlations of 0.32 and −0.13 for the price-to-wage ratio, and −0.50 and 0.40 for income. None of the three partial correlations for the ratio is statistically distinguishable from zero here. By my own criterion in Section 2.2 I haven’t isolated a price effect.

![Figure 3. Cost complaints and safety requests against income](../figures/fig3_cost_and_safety_vs_income.svg)

Do I just have too few countries? With 94 countries for which I have at least ten pay responses, the partial correlation between the price-to-wage ratio and usage, controlling for income, is −0.19 (p = 0.073). I also regressed the share asking for better access mainly because of cost on log GDP per capita and the log price of Plus. The coefficient on price is −1.44 (p = 0.217, n = 103).

If I divide the price by developer pay before taking logs I do get a statistically significant coefficient (0.85, p = 0.007), though I’m now down to 84 countries. But taking ranks in the same 84 countries gives a partial correlation of only 0.12. I’d be more inclined to make something of this result if it didn’t depend quite so much on how I ran the test.

As for H4, I’d based my guess in part on Anthropic’s September 2025 report that over half the use of Claude in India was for coding [@anthropic2025uneven]. By October 2026 I get 25% for India and 23% for the US. Across countries ρ = 0.15 (Holm p = 0.501).

It turns out I picked a particularly bad month for my hypothesis. Using the release that applies the same method to every month, I get 49% for India in August 2025 and a correlation across countries of 0.51. The correlation was negative from April to August 2024, turned positive later that year and stayed between 0.39 and 0.60 from December 2024 right through September 2026.

I looked this up *after* seeing the October result. Had I used the average coding share over the preceding twelve months I’d have got ρ = 0.48. Controlling for income I’d have got 0.04, much the same problem as with my other three hypotheses.

I also tried looking at how much browsing people do on a desktop [@statcounter2026], thinking it might tell me something about the sort of work they do on Claude. The desktop share of web traffic is practically uncorrelated with the price-to-wage ratio (ρ = 0.02) and, if anything, negatively correlated with coding share (ρ = −0.34). StatCounter covers browsing in general, so this is a fairly loose check.

### 3.5 Changes in usage

Brazil’s usage index went from 0.47 in January 2025 to 1.20 in October 2026. I’d have liked to know what happened to the price of a subscription in Brazil in the meantime. I have over two years of monthly usage data and one day’s prices.

Between October 2025 and October 2026 the index rose 154% in Saudi Arabia, 74% in Argentina, 45% in Brazil and 42% in Pakistan and fell 33% in Kenya, 15% in Nigeria and 25% in the US. American usage could perfectly well have gone up in absolute terms and its index down, had usage elsewhere grown faster. The correlation between the price-to-wage ratio and the change in log usage index is −0.07 (n = 22).

For India I could put a date to one change. Anthropic introduced rupee prices in mid-July 2026, starting at ₹2,000 inclusive of tax [@businesstoday2026india]. India’s index averaged 0.30 in the three months before July and 0.31 in the three months from August. I can’t see much of a jump. I’ve no comparison group, though, and OpenAI was also offering free use of Go in India [@openai2026goindia].

## 4. Who asks for lower prices?

### 4.1 What if I use up my allowance?

Say I pay $200 a month for a coding agent, use up my allowance and write to the company suggesting they let me use it more for the same $200. I’d be quite interested in knowing how much, if anything, the company is making out of me as it is.

In January 2025 Sam Altman said OpenAI was losing money on Pro because people used it more than expected [@altman2025losing]. When Anthropic introduced weekly limits in July it gave the example of someone who’d used tens of thousands of dollars’ worth of Claude on a $200 subscription [@anthropic2025weekly]. GitHub has since moved Copilot to billing by the token, saying the old arrangement was unsustainable [@github2026billing].

Even a customer who more than covers the cost of serving them may be a bad deal if serving them means turning down someone willing to pay more. In the nine months to September 2026 Alphabet spent $132bn on property and equipment and Meta $83bn. Microsoft spent $116bn in its financial year to June [@alphabet2026capex; @meta2026capex; @msft2026capex]. I can’t tell from these rather sizeable sums how often a firm would actually have to turn anyone down.

Suppose, though, that OpenAI has capacity to spare and would be happy to charge me less in Brazil. Why would anyone in the US continue to pay $200 if they could buy my subscription off me for less? Steam tightened its rules in 2020 after people used VPNs to shop in cheaper countries [@steam2020vpn]. Google checks where people sign up for YouTube Premium [@youtube2024vpn].

With an AI subscription I needn’t even sell anyone the account. I could sell the answers one at a time. Anthropic reports that three labs used about 24,000 fraudulent accounts to generate over 16m exchanges with Claude and that a single proxy network ran over 20,000 accounts at once [@anthropic2026distill]. In China resellers offer Claude for as little as a tenth of the official price [@chinatalk2026tokens]. I don’t know how much of a discount intended for Brazilians would end up going to resellers. For that matter a reseller guide puts the price of Claude *higher* in Nigeria than in the US [@cheapregions2026]. Steam says it was currency volatility that led it to give up pricing in pesos in Argentina and in lira in Turkey [@steam2023usd].

A US customer could of course just ask for the Brazilian price. In pharmaceuticals, where the link between prices can be formalised, Dubois, Gandhi and Vasserman [@dubois2022bargaining] find in their model that tying American prices to foreign ones would raise foreign prices by much more than it would cut American ones. I know of no corresponding estimate for AI subscriptions.

### 4.2 What does it cost to serve one more subscriber?

In Anthropic’s amended registration statement of 10 November 2026 I found $33.242bn in revenue for the nine months to September and, in Note 8, $4.812bn in cost of revenue [@anthropic2026prospectus; @anthropic2026s1a]. From these unaudited GAAP figures I get a gross margin of 85.5%, up from 29.4% in the same nine months of 2025. Fortune put OpenAI’s ‘compute margin’ on paying users at 70% in October 2025 [@fortune2025compute]. That figure is for paying users only and uses a different definition of cost.

I’d be making quite a leap if I concluded from the former figure that Anthropic could afford to give me an 85.5% discount. For one thing, subscriptions account for 21% of revenue. For another, where in the accounts would I find what I cost Anthropic if I used Claude for free? Under sales and marketing, it turns out. That’s where Note 8 puts ‘compute and infrastructure costs associated with providing free access’, without saying how much they came to.

Subtracting *all* $18.808bn spent on compute and infrastructure from revenue leaves 43% before salaries, marketing and other expenses. I can’t then subtract all $19.240bn of R&D expenditure, as I’d be subtracting some of the same compute twice. Anthropic reported a GAAP operating loss of $1.260bn (operating margin −3.8%).

With spare capacity, a new subscriber paying more than they cost to serve helps pay for training. How much I’d use on a cheaper plan and how much I’d have paid in its absence are both missing from the accounts.

I could also wait. Epoch estimates that a given level of capability gets about 13 times cheaper a year [@EmbersonRoodman2026Price]. Gundlach et al. [@Gundlach2026Progress] get a five- to tenfold fall in the cost of attaining a given benchmark score and a three- to eighteenfold *increase* in the cost of running the frontier model. If all I want done next year is what I got done this year, waiting may well be worth my while.

### 4.3 Software work and the choice of vendor

Had Anthropic interviewed me just after I’d used AI to work on this website I’d probably have counted as a ‘builder’ in Figure 4. Had it interviewed me just after I’d used AI to read a judgment I mightn’t have. All I go by is whether the last use was tagged ‘Software and automation’ [@anthropic2026transcripts].

In 186,279 interviews, comparing people in the same country, builders were 3.6 percentage points more likely than others to ask for lower prices (SE 0.15, pooled odds ratio 1.49, 95% confidence interval 1.44 to 1.54). They were also 3.3 points more likely to ask for higher usage limits.

![Figure 4. Builders: price requests and Chinese model use](../figures/fig4_builders.svg)

In 88 of the 107 countries with at least 30 people in each group, builders ask for lower prices more often than other users. The left panel shows the countries in Table 1 with at least 50 in each group. Below $13,000 in GDP per capita, 18% of builders ask for lower prices and the difference is 4.4 percentage points. At or above $13,000 it’s 3.3 points.

No wages enter that comparison. Still, dropping the three countries with fewer than 30 pay responses in Table 1 moves the difference from 3.61 to 3.58 points (SE 0.15, positive in 86 of 105 countries). Restricting the wider sample to countries with at least 30 pay responses gives 3.55 points (positive in 65 of 73).

The 2026 Stack Overflow survey [@stackoverflow2026] asked people, whether or not they programmed for a living, whose models they’d used. Where Plus costs at least 1% of a month’s developer pay, 38% of respondents had used a model from a Chinese company, as against 21% elsewhere. The former figure is based on just 10 countries and India accounts for 545 of the 954 answers.

Across 54 countries with at least 25 answers each, the correlation between the fraction naming a Chinese vendor and the price-to-wage ratio is 0.67. Here, for once, the ratio does better than income. Controlling for GDP per capita I get 0.36 (p = 0.009, unadjusted). Going the other way I get 0.02. I get similar results requiring 15 or 40 answers. All 54 countries have at least 30 pay responses.

I then tried leaving the price of ChatGPT out of my measure of how expensive ChatGPT is. Instead of dividing the price by developer pay I divided 1 by developer pay. To three decimal places the partial correlation went from 0.357 to 0.345.

For price on its own, controlling for both income and pay, I get −0.09 (p = 0.50). I can’t even tell from this comparison whether, *within* Brazil, say, it’s the worse-paid developers who use Chinese models more often.

A respondent could perfectly well have used both ChatGPT and a Chinese model. When I look at the fraction who say they switched tools because of cost, the partial correlation with my ratio, controlling for income, is −0.09. On OpenRouter, Chinese models account for 67% of tokens used by companies classified as being in the Global South [@cnbc2026openrouter]. Derivatives of Alibaba’s Qwen went from 1% of new fine-tunes to 69% in the two years to February 2026 [@atom2026]. Neither figure tells me who switched or why.

Where a user lives can itself be hard to tell. A study found 17 unofficial ‘shadow APIs’ used in 187 academic papers and cited prices, difficulties paying and regional restrictions as reasons for using them [@shadow2026]. Anthropic’s Economic Index assigns no country to conversations coming through VPNs, proxies or data centres [@anthropic2026aei]. To the extent people in a country rely on these to get access, I’ll undercount usage there. By how much I don’t know.

It’s sometimes suggested that a firm pricing people out also forgoes their feedback. PRISM, for instance, over-represents white, educated and Western raters despite aiming for a representative sample [@prism2024], and model answers are closest to opinion in the US and countries like it [@goqa2023]. But one could quite easily get an unrepresentative sample of people to rate model answers without charging any of them a cent. I haven’t found evidence tying either result to subscription prices.

### 4.4 Do the same people ask for safer AI?

Comparing respondents in the same country, the odds of asking for safer AI among those asking for lower prices were 0.31 times the odds among everyone else. Splitting countries at $13,000 in GDP per capita I get, to two decimal places, 0.30 below and 0.30 above.

Now suppose I’d been interested in whether people who keep running out of tokens care about safety. Substituting requests for higher usage limits for requests for lower prices I get an even smaller odds ratio (0.23). I’d be reluctant to read that much into what someone happens to ask Anthropic to change. Anthropic could tag as many as six things in an answer. Having gone to some trouble to explain one complaint, though, I might well leave it at that.

Take the people who last used AI for software, for instance. As a group they ask for lower prices 3.6 percentage points more often than the rest and for safer AI 1.5 points more often.

## 5. Who should pay for access?

### 5.1 What public money buys

At the rate the IndiaAI Mission charges, the price of a month of ChatGPT Plus in India would rent me a GPU for 31 hours [@indiaai2026]. I’d still have to get hold of a model and set it up. If what I wanted was to spend this afternoon having a coding agent work on my website, I’m not at all sure how much I’d get done.

India’s programme has a budget of over ₹10,300 crore and offers over 38,000 GPUs at ₹65 an hour [@indiaai2026]. Brazil’s plan calls for R$23bn in investment between 2024 and 2028 [@brazil2025pbia] and the EU has opened a tender for up to seven AI gigafactories [@eurohpc2026]. Where to put the machines is a question in its own right, particularly for countries in what Lehdonvirta, Wu and Hawkins [@lehdonvirta2024compute] call a ‘Compute Desert’.

The UN Secretary-General’s July 2025 report suggested $1bn to $3bn for AI capacity-building and the August 2026 report recommends about $3bn over two to four years [@unsg2025financing; @unsg2026challenges]. I couldn’t find a corresponding pledge or General Assembly decision. Just to give an idea of the sum involved, at the US list price $3bn would pay for a year of Plus for 12.5m people.

I was curious what OpenAI’s proposed ‘Right to AI’ [@openai2026industrial] would entitle me to in Brazil. The paper envisages a basic level of access for free or at low cost, without quoting a price. Anthropic’s proposal [@anthropic2026framework] relates levies and dividends to unemployment, with the US in mind. I couldn’t find in either paper a discussion of what the firm charges for its own $20 subscription abroad.

### 5.2 What users asked Anthropic to do

An Indonesian suggested Anthropic might do as Valve does with Steam. An Indian asked for ‘geography-specific pricing’ and another reckoned that adjusting the $200 plan for purchasing power would bring it down from ₹20,000 to ₹4,000 [@anthropic2026transcripts].

I’d guessed that people asking for lower prices would also be more likely than others in their country to mention public provision. I searched the respondents’ side of 93,372 English-language interviews. One problem with my first attempt at finding requests for regional pricing was that I’d managed to count people who happened to mention developing countries. I tightened both searches after reading some of the matches. Table 4 gives both versions.

**Table 4. Requests for lower prices and other proposals in English interviews**

| Mentioned in English interviews | Asks for lower prices | Everyone else | Within-country difference, pp (SE) | GDP per capita under $13,000 | $13,000 and over |
|---|---:|---:|---:|---:|---:|
| Regional or country-based pricing (strict) | 3.03% | 0.16% | +2.68 (0.17) | 1.02% | 0.15% |
| Same, broad pattern | 4.89% | 0.86% | +3.53 (0.22) | 2.52% | 0.63% |
| Public provision, right to AI, free for all (strict) | 1.25% | 0.45% | +0.85 (0.12) | 0.49% | 0.55% |
| Same, broad pattern | 2.91% | 1.96% | +1.11 (0.19) | 1.69% | 2.21% |
| Basic income | 0.52% | 0.92% | −0.14 (0.08) | 0.30% | 1.16% |
| Taxing AI | 0.01% | 0.06% | −0.04 (0.01) | 0.02% | 0.07% |

*I searched respondents’ own words. Of 40 matches I checked for public provision, about 11 were relevant using the broad search and 28 using the stricter one. For regional pricing about 34 of 40 strict matches were relevant. The within-country difference is the Mantel–Haenszel estimate in percentage points (pp), with its standard error in parentheses. The last two columns include everyone in each income group, whether or not they asked for lower prices. I give the further breakdown in `data/results.json`.*

Of the people who asked for lower prices, 1.25% mentioned public provision by the stricter definition, 0.85 percentage points more than other people in the same country (SE 0.12). Even here I’ve included, e.g., someone asking that AI be made free for everybody, who may have no particular view on who should pay for it.

Of the 4,632 people asking for lower prices in countries with GDP per capita under $13,000, my stricter searches turned up 223 mentions of regional pricing (4.8%) and 49 of public provision, a right to AI or free access for all (1.1%). Dividing the first count by the second gives the 4.6 in the abstract. At or above $13,000 I get 42 and 61, respectively, out of 4,052 (1.0% and 1.5%). The same person could mention both.

Basic income comes up in 1.2% of interviews in richer countries and 0.3% in poorer ones, a little less often among those asking for lower prices. Hardly anyone mentions taxing AI.

It’s worth recalling one of the questions people were actually answering. ‘Is there anything you’d want Anthropic to do, or do differently?’ [@anthropic2026halfmillion; @anthropic2026transcripts] Charging less in Indonesia is something Anthropic could do. I don’t know what the same people would have asked of their finance minister.

### 5.3 Brazil and India

Brazil and India both account for a good deal of ChatGPT traffic among middle-income countries [@worldbank2025factsheet]. Both have committed public money to AI. I’ve no reason to attribute either decision to pressure from people like those Anthropic interviewed. The reasons given in Brazil’s plan include sovereignty and development [@brazil2025pbia].

Say Brazilian developers could buy as much AI with an hour’s pay as American developers can. Who’d own the companies they’d be buying it from? In Kim, Tadepalli and Levine’s trade model [@KimTadepalliLevine2026Inequality], wages can converge across countries and the gap in total incomes widen at the same time, as much of the income from owning AI capital accrues to people in richer countries.

### 5.4 Compute credits and company scrip

Altman has suggested giving everyone on Earth a ‘compute budget’ [@altman2025three]. Petreski [@petreski2026compute] puts the value of an equal share of the world’s AI computing capacity at about $61 to $93 a year per person and makes an observation I think worth quoting. ‘A payment that only its issuer redeems is scrip.’

OpenAI’s $200 plan, for instance, comes with $200 in OpenAI API credits [@openai2026pro]. Its policy research programme offers up to $1m in such credits [@openai2026ipage]. How much $200 in credits is worth to me depends, among other things, on how much I’d have spent on OpenAI’s API anyway.

If the Brazilian government were paying I’d want the amount stated in money and to be able to take it to any participating firm, including one hosting open-weight models. Greenblatt [@Greenblatt2025Mitigating] worries that local and open models won’t be competitive with the big labs. That seems to me a good reason to let the person doing the work decide, every month if need be, whether they’d prefer more use of a cheaper model or less use of a dearer one. I don’t know which firms would agree to participate.

## 6. Could a cheaper plan pay for itself?

### 6.1 What a token costs

How much of a 671bn-parameter model do you have to run to process one token? In the case of DeepSeek-V3, 37bn parameters [@DeepSeekAI2024V3]. A much smaller model, with 32bn parameters, distilled from DeepSeek-R1, scored 72.6% on AIME 2024 [@DeepSeekAI2025R1]. And a 2bn-parameter model trained with 1-bit weights ran on a CPU at 29 milliseconds per token, using 0.4 GB of memory apart from the embeddings [@Ma2025BitNet].

Even the extra tokens I’d use writing in Portuguese needn’t be a permanent feature of buying AI by the token. Training the tokeniser with a view to reducing differences across languages reduced inequality in token counts by up to 89% in one study [@foroutan2025parity].

### 6.2 What a coding task costs

Say, for instance, that coding tasks undertaken by AI agents use on average 2.0 million tokens (Bai et al. [@Bai2026Agents]), which is a lot, about 1,700 times as many tokens as are used in an (also rather sizeable, it seems to me) average instance of reasoning.

If all these tokens were input tokens to Sonnet 5.6, it would cost between $0.20 (all cached) and $4.00 (none cached), the latter being 0.06, 0.45 and 2.2 hours’ worth of median developer compensation in the US, India and Nigeria, respectively. Of course, the actual bill can exceed $4.00, as output tokens cost $10 per million [@anthropic2026pricing].

As of 25 December 2026, GPT-6 Luna and Claude Haiku 5.5 each cost $0.10 per million input tokens and $0.50 per million output tokens. For prompts over 100,000 tokens long Haiku charges five times as much. For shorter prompts a million input tokens cost $4 on Opus 5.6 and $8 on GPT-6.3 Astra or Fable 5.2. DeepSeek charges $0.15 per million input tokens to V4.1 Flash off-peak and $0.30 at peak times [@anthropic2026pricing; @deepseek2026pricing; @openai2026api].

Are price elasticities high enough for there to be much of a Jevons effect? Short-run elasticities estimated by Demirer et al. [@demirer2025emerging] are a tad over unity, so probably not much. In data from OpenRouter, token usage is only 0.5–0.7% greater where prices are 10% lower, although for some especially cheap models token spending does increase as prices fall. That said, the length of prompts has quadrupled on average [@Aubakirova2026OpenRouter].

### 6.3 How many buyers would trade down?

Suppose I’m about to cancel Plus and, on seeing that Go is available, downgrade instead. OpenAI gets less out of me than it did last month and more than it would have got out of me this month had it not introduced Go.

In data from the UK, 70.2% of ChatGPT Go subscribers had not previously paid for ChatGPT or any other AI product, while 11.9% downgraded from another, more expensive ChatGPT subscription [@datta2026whopays]. We don’t know from the fact that someone paid for some AI product in the past how much they would have paid for ChatGPT in a given month had there not been an option to downgrade. Nor do we know how many first-time buyers of Go would otherwise have bought Plus.

More abstractly, let *G* and *L* be the monthly prices, net of sales tax, of Go and Plus, respectively, *k* the monthly cost of serving a new Go customer and *r* the number of people switching from Plus to Go for every additional person paying OpenAI as a result of introducing Go. Holding constant the cost of serving someone who switches, introducing Go increases profits if and only if

*G* − *k* > *r*(*L* − *G*).

The UK data don’t tell me what *r* is. Suppose everyone who downgraded would otherwise have stayed on Plus. If I count everyone else who bought Go as a new payer, I get 0.119/0.881 ≈ 0.14. If I count only those who’d never paid for AI, I get 0.119/0.702 ≈ 0.17. Table 5 uses the first of these two illustrative scenarios, before rounding.

**Table 5. What a cheap tier can afford**

| Country | Go net of tax, US$ | Plus net of tax, US$ | Break-even ratio of downgrades to new buyers | Serving budget in the first scenario, US$/month | Uncached input that budget buys: GPT-6 Luna / Sonnet 5.6 / GPT-6.3 Astra (million tokens) |
|---|---:|---:|---:|---:|---:|
| United States | 8.00 | 20.00 | 0.67 | 6.38 | 63.8 / 3.19 / 0.80 |
| UK | 7.46 | 21.30 | 0.54 | 5.59 | 55.9 / 2.79 / 0.70 |
| India | 3.64 | 18.22 | 0.25 | 1.67 | 16.7 / 0.83 / 0.21 |
| Brazil | 7.08 | 17.69 | 0.67 | 5.65 | 56.5 / 2.82 / 0.71 |
| Nigeria | 4.64 | 20.90 | 0.29 | 2.45 | 24.5 / 1.22 / 0.31 |

*I’ve taken out any tax included in OpenAI’s prices. The break-even ratio sets k to zero. The monthly budget is what’s left per additional paying customer under the first scenario. I divide it by the API list prices of 25 December 2026 to get millions of uncached input tokens for GPT-6 Luna, Claude Sonnet 5.6 and GPT-6.3 Astra, respectively. For these three models output tokens cost five times as much.*

Ignoring serving costs, one person switching from Plus to Go in India would just about undo the gain from four new Go subscribers. That’s a break-even *r* of 0.25, higher than in either scenario.

Under the first scenario OpenAI could spend $1.67 per month serving an additional Go customer in India. Under the second that falls to $1.16. At list prices $1.67 could buy about 0.8m uncached input tokens to Sonnet, less than half what’s used in an average agentic coding task! This back-of-the-envelope exercise says nothing definitive about OpenAI’s costs of serving ChatGPT Go customers or reasons for its particular choice of restrictions, of course.

### 6.4 Meter the discount

I’ve been assuming firms discount tokens for end users by offering flat-rate subscriptions. Another option would be to offer customers a set number of tokens each month. Suppose, for instance, customers could buy $5 worth of tokens each month for $2. Reselling the lot at list price would leave a reseller at most $3 per month per verified account. For a network of 20,000 accounts like that discussed in Section 4, this amounts to $60,000 per month before expenses. Bergemann, Bonatti and Smolin [@bergemann2026menu] make a related suggestion, although in their scheme customers can choose how to divide their token budget across different LLMs and providers are paid their marginal costs.

A firm could trial such an option, perhaps offering fewer tokens on a better model for the same price as ChatGPT Go, and study resulting usage patterns and downgrades. Firms could try requiring local payment methods, phone numbers and work histories to reduce resale. I’d want to know how often legitimate customers were screened out. I’d also be interested in learning how often customers circumvented these measures by teaming up or using proxies. My $3 per account per month assumes firms only offer one such discounted bundle per account.

For the same set of translated FLORES sentences, Amharic used 5.9 times as many tokens as English and Hindi used 1.6 times as many. Before implementing different allowances by language, I’d want to better understand whether such ratios persist for the mixtures of prose and code typical of LLM API usage.

### 6.5 Experiments with cheaper AI for (nearly) everyone

Suppose, for instance, the government wanted to underwrite access to ChatGPT Plus for 100,000 budding developers. A voucher good for one month of Plus would cost the government $2m using US list prices, or $24m for a year’s worth of monthly vouchers (about 2.2% of the cost of the IndiaAI Mission). I’d let recipients spend the equivalent with any participating firm charging no more than its list price.

If firms discounted the same amount of metered use by half off-peak, annual costs could drop to $12m (1.08%). (I know of no estimates of queuing times to access unused compute.)

As with any such programme, I’d want to track take-up and the fraction of voucher users who were already subscribers. Suppose I’ve been paying for Plus all year and the government offers to pay for it next year. I could comply with every last requirement of the programme and carry on doing precisely what I was doing. Conceivably all 100,000 of us could. Take-up would be 100% and the number of additional subscribers zero.

Anthropic’s November filing describes a contribution to its Public Benefit Fund of 846,840,960 Class N shares, equivalent to 5% of its fully diluted shares on the June 2026 basis [@anthropic2026s1a]. Among the possible uses of the fund it mentions extending access to underserved communities (p. 149). Earlier in the same document it warns that giving people free access could reduce paid subscriptions (p. 82).

## 7. Limitations and directions for future work

### 7.1 Limitations

The interviews miss people deterred from signing up for Claude due to its price. While I can measure how often existing users ask for discounts, I can’t measure how often would-be users are deterred from signing up.

I have OpenAI list prices in 130 countries but use Anthropic data for usage. Although ChatGPT Plus and Claude Pro on iOS tend to have similar list prices in most countries in my 23-country analysis, they differ in terms of exact features, usage allowances and availability. OpenAI has at times offered free trials of ChatGPT Go in India [@openai2026goindia], complicating the interpretation of both demand for paid ChatGPT in India and price elasticity estimates.

Developer earnings data are in nominal terms and gross of taxes. I use nominal earnings because that’s what matters for affording ChatGPT given exchange rates. I’m unaware of comparable data reporting take-home earnings and so report these as NA. Earnings data come from developers willing to respond to an English-language survey, potentially skewing towards better-off developers. Median earnings in three countries are based on fewer than 30 respondents. Underlying ILO data for Kenya and Nepal are from 2019 and 2017, respectively. I also report earnings adjusted for purchasing power parity.

Anthropic used a language model to tag the interviews. My own searches for policy proposals were in English only, which may disproportionately pick up wealthier or more educated respondents in countries like Egypt and India. I haven’t adjusted for multiple hypothesis testing in the exploratory analyses in Sections 4 and 5.

I relied on media or consulting firm reports for the number of paying ChatGPT subscribers, a statistic from US cardholder data and the date Claude started billing in rupees, as the primary sources were either inaccessible or disallowed scraping. For Anthropic’s financials, I cross-checked numbers reported in its amended registration statement with those in Note 8 and its statement of operations, as well as tabulations in its final prospectus. For papers by Dubois et al. and Demirer et al., I only used information in their abstracts.

### 7.2 Directions for future work

I’d be interested in finding out what share of the people asking for discounts would take up the offer of a cheaper subscription, how many would switch from a dearer one and whether they’d continue doing much the same things with it. I have some UK data on purchases of ChatGPT Go. I can’t follow any of the Claude users I’ve been quoting even as far as the purchase, let alone see what they got done afterwards.

More broadly, if Luna-like LLMs come to perform similarly to today’s top-end coding agents, it may become less informative to study access to $200-per-month ChatGPT options.

### 7.3 Falsifiable predictions

Given what I’ve found so far, I’d be surprised by any of the following. I chose the cut-offs after seeing the results.

1. **In at least three countries** where Plus costs over 2% of median monthly developer pay, OpenAI introduces a subscription to its frontier model for less than 1% of that pay. Six months later paid ChatGPT subscriptions per capita have risen by less than 25% relative to comparable countries where it didn’t introduce the plan.
2. **In the 2027 Stack Overflow survey**, with at least 40 countries, the partial rank correlation between the share using Chinese vendors and the inverse of median developer pay, controlling for GDP per capita, is below 0.15 in absolute value.
3. **Representative surveys** in at least eight low- and middle-income countries find a rank correlation greater than −0.3 between the fraction of AI users who pay and the price-to-wage ratio.
4. **For each additional person paying for ChatGPT**, more than 0.67 existing subscribers in Brazil or 0.25 in India switch from Plus to Go. Those are the break-even ratios before serving costs. Including the cost of serving new users lowers both if the cost of serving switchers stays the same.
5. **In the next round of comparable interviews**, among people asking for lower prices in countries with GDP per capita under $13,000, the stricter English searches in Section 5.2 pick up public provision, a right to AI or free access for all more often than regional pricing.
6. **Two million uncached input tokens** on a then-current frontier model cost less than a tenth of an hour’s pay for the median Nigerian developer. At December 2026 prices for Opus 5.6 they cost 4.4 hours’ pay.

I’d have particular difficulty testing the first and fourth from outside the firm. For the first I’d need paid subscriptions by country over time. For the fourth I’d also need to distinguish new payers from people changing plans and estimate what they’d have done otherwise.

## 8. Conclusion

If OpenAI introduced a cheaper ChatGPT option in Brazil, I’d love for it to report what fraction of the people taking it up had previously paid for a more expensive one and, six months later, for a researcher to compare the change in paid subscriptions per capita here with the change in a similar country where OpenAI hadn’t introduced it.

After all, a cheaper ChatGPT option could be popular merely because existing customers, happy to see such an option introduced, switch to it.

While ChatGPT Pro costs the equivalent of 13.2 hours of work for the median Brazilian developer, I don’t know how many additional Brazilians would buy it if it cost the equivalent of 2.8 hours here, as it does in the US.

## Data and code

The 23-country panel is in `data/bui_wp001_panel.csv`. Running `scripts/run_analysis.py` on the files in `data/raw` reproduces the panel, tables, figures and most of the numerical results. Some inputs and straightforward calculations are entered directly. I’ve listed sources, dates and gaps in `data/sources.json` and collected 26 literature entries in `data/canon.json`. The original hypotheses and amendments are in `data/prespec.json`.

The 26 December 2026 revision added AI Hours. On 27 December I clarified the assumptions about who pays and added OpenAI’s February usage figures. The 28 December correction groups different names for South Korea and Moldova under their respective country codes before calculating earnings and survey shares. South Korea then has enough responses to bring the comparisons of model use and switching in Section 4.3 to 54 countries. On 30 December I added the extra cost of moving from Plus to Pro in Brazil and the US and clarified the assumptions behind Table 5. The 23-country panel and the four pre-specified tests are unchanged.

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
