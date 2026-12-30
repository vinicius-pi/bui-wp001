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

Of the 23 countries for which I have wage data, I have Claude usage data for {{T.H1.n}}. The rank correlation between Claude usage per capita and the percentage of pay needed to buy ChatGPT Plus is {{T.H1.rho|.2f}}, but controlling for GDP per capita it’s {{T.H1.partial_given_gdp|.2f}}.

The median list price of ChatGPT Plus across the {{wide_n}} countries I looked at is ${{price_income_elasticity.ChatGPT Plus.median_usd|.0f}} a month. At local checkout prices that’s {{D.USA.pwr_plus_dev_pct|.2f}}% of median gross monthly developer pay in the US, {{D.IND.pwr_plus_dev_pct|.1f}}% in India and {{D.NGA.pwr_plus_dev_pct|.1f}}% in Nigeria. The $200 version of ChatGPT Pro costs the equivalent of {{D.USA.pwr_pro200_dev_pct|.1f}}%, {{D.IND.pwr_pro200_dev_pct|.0f}}% and {{D.NGA.pwr_pro200_dev_pct|.0f}}%, respectively. I don’t think these data identify a price effect. GDP per capita does at least as good a job of predicting usage, requests for cheaper access and requests for safer AI.

Of the {{E2_builders_lower_prices.all.n|,}} Claude users whose published interviews I could match to a country, those whose most recent use of AI was for software or automation were {{E2_builders_lower_prices.all.mh_rd_pp|.1f}} percentage points more likely to request cheaper AI than were other Claude users in their country. In countries with GDP per capita under $13,000, Claude users requesting cheaper AI in English mentioned regionally differentiated prices {{REGPUB|.1f}} times as often as free AI for all, a right to AI or publicly provided AI. Both of these last results are exploratory.

## 1. The question

ChatGPT Pro costs ${{D.USA.pro200_checkout_usd|.0f}} a month in the US. In Brazil, where I live, it cost, on 25 December 2026 and at that day’s exchange rate, the equivalent of ${{D.BRA.pro200_checkout_usd|.2f}}. But in terms of effort, Pro is more expensive in Brazil. At median developer wages it costs the equivalent of {{D.BRA.pro200_hours_of_dev_work|.1f}} hours of work a month here, versus {{D.USA.pro200_hours_of_dev_work|.1f}} in the US.

I’m a law student who uses AI a lot for research, writing and programming (the website this paper is on, for instance, is AI-built), so it struck me as worth finding out what AI would cost me a month if I lived in the US. I use programmer wages because, although I program a lot, I don’t make programmer money. It’s the best way I’ve found of comparing like with like across countries, albeit a poor guide to what things cost me.

ChatGPT Plus gets developers past the first wall. It comes with a coding agent, albeit one with limits on how much you can use it [@openai2026limits; @openai2026pricing]. Once they’ve used up what they’re allowed to do with it, developers can try again later, use something else or pay to keep going. What it costs to keep going is what I call the second wall.

How important the second wall is will depend on the alternatives. See Bergemann, Bonatti and Smolin [@bergemann2026menu] on why token vendors might want to offer subscription plans. On the API side, where tokens can be purchased directly, Demirer et al. [@demirer2025emerging] find open models are 90% cheaper than similar closed models.

Oh [@oh2026localised] compares the price of ChatGPT Plus to average incomes, finding it ranges from 0.65% of a month’s income in the typical rich country to 29% in the typical poor one. Popescu-Apreutesei and Iosupescu [@popescu2026aihours] do something similar for 43 OECD and EU countries. Their ‘AI Hours’ are based on modelled net earnings for a hypothetical single worker without children earning the average wage. I use median gross developer pay as reported by developers themselves.

Countries where subscriptions are cheap relative to wages may well have other advantages, too. High-income countries are home to 77% of the world’s colocation data centre capacity [@worldbank2025dptr] and the IMF expects AI to increase growth by more than twice as much in advanced as in low-income economies [@cerutti2025gap]. Before looking at the data my hypothesis was that, compared to just knowing GDP per capita, knowing the price of ChatGPT and local wages would tell me more about AI usage.

The UN Secretary-General has called for an AI fund, initially backed by about $3bn in contributions over two to four years [@unsg2026challenges]. OpenAI has floated the idea of a ‘Right to AI’ [@openai2026industrial] and Anthropic that of AI taxes, dividends and wealth funds should AI significantly disrupt labour markets [@anthropic2026framework]. If people tell AI companies their products are too expensive, how often do they suggest publicly backed solutions?

## 2. Data and method

### 2.1 Data

OpenAI publishes the prices it charges in different countries in a configuration file which can be publicly accessed [@openai2026pricing]. On 25 December 2026 I scraped the prices, currencies and whether taxes are included for each ChatGPT subscription in {{wide_n}} countries, adding on the tax where this is charged at point of sale and a rate provided. Where I had no rate I left the price alone. An alternative calculation using statutory tax rates where possible is in the country data.

I converted local-currency prices into dollars using exchange rates on that day [@erapi2026]. To sanity-check my numbers I compared them to Google and Claude subscription prices scraped from Google’s country-specific pages and Apple’s app stores, respectively.

Usage of Claude I measure using the Anthropic Economic Index, which divides a country’s share of Claude.ai conversations by its share of the global working-age population [@anthropic2026aei]. So 1 indicates a country’s usage is in line with what we’d expect given its working-age population. I use monthly data pooling Max, Pro and free accounts from April 2024 to October 2026. Ethiopia is missing.

To get a sense of what developers earn I pooled responses from employed professional developers to the 2024, 2025 and 2026 Stack Overflow Developer Surveys [@stackoverflow2024; @stackoverflow2025; @stackoverflow2026] and divided median annual gross compensation, in dollars as reported, by 12. Sample sizes range from {{D.USA.dev_wage_n_2024_2026|,}} in the US to {{D.MDG.dev_wage_n_2024_2026}} in Madagascar. I’ve flagged Madagascar, Ethiopia (n = {{thin_pay.countries.ETH}}) and Saudi Arabia (n = {{thin_pay.countries.SAU}}) with a † in Figure 1 and Table 1, as I have fewer than 30 responses for each.

As an alternative I use the ILO’s average gross monthly earnings of professionals (ISCO-08 major group 2) [@ilostat2026]. Across the {{rho_dev_vs_professional_wage.n}} countries for which I have both measures, Spearman’s rank correlation between them is {{rho_dev_vs_professional_wage.rho|.2f}}. In Nigeria, for instance, developer-reported median wages are several times the average for professionals more broadly.

From 29 September to 7 October 2026 Anthropic interviewed 490,074 people who use Claude, asking them, inter alia, how Anthropic could improve [@anthropic2026halfmillion]. It published the distribution of responses by country for all interviews and the full text of 187,098 of them [@anthropic2026transcripts]. Of the latter I was able to match {{E2_builders_lower_prices.all.n|,}} to a country.

Someone who asks Anthropic for a new feature or a higher usage limit counts as wanting better ‘access’. For comparisons across countries I use Anthropic’s narrower category of people wanting better access mainly because of cost, as well as its category for people wanting AI developed more safely. For comparisons across individuals I use the ‘Lower prices’ tag in the published interviews.

I’m not aware of data on the proportion of ChatGPT users who pay for it broken down by country. The next best things I’ve got are global figures, data from UK bank and card transactions and a Reuters Institute survey covering nine countries [@datta2026whopays; @reuters2026genai].

### 2.2 Isolating the effect of prices from income

If ChatGPT Plus cost $20 a month everywhere then the ratio of the price of ChatGPT Plus to wages would just be $20 times the inverse of wages. We could find a correlation with AI usage without anyone paying attention to the price of ChatGPT!

In fact the price of Plus doesn’t vary all that much. Across the 23 countries the rank correlation between GDP per capita and the ratio of the checkout price of Plus to median gross monthly developer pay is {{rho_pwr_vs_gdp|.2f}}. I’ll refer to the latter as the price-to-wage ratio.

Income per person is going to be correlated with, e.g., the supply of work that can be done using software, access to computers, education, electricity (an estimated 600 million people in sub-Saharan Africa don’t have it [@Mousa2026Leapfrog]) and so on. So before looking at the data I specified that if GDP per capita is at least as strongly correlated with an outcome as the price-to-wage ratio is, I wouldn’t claim to have isolated an effect of price net of income.

I hypothesised that where Plus takes a larger share of pay, people would use Claude less per capita (H1), ask more often for better access on financial grounds (H2), ask less often for AI to be developed more safely (H3) and devote a greater proportion of their Claude usage to coding (H4). What I call coding here is Anthropic’s somewhat broader category of computer and mathematical occupations.

I calculate Spearman’s rank correlations and use 20,000 permutations to get p-values, applying Holm’s correction for the four tests. I count a result as supporting a hypothesis if it has the expected sign and the adjusted p-value is below 0.05. I also leave each country out in turn and calculate partial rank correlations controlling for income.

I didn’t specify in advance which month to use or whether to use the broader or narrower definition of access for H2. I use the most recent month, October 2026, and the narrower definition. I report the alternatives in Section 3.4. I treat the rest of the analysis as exploratory. My original specification and subsequent amendments, including the checks on small samples I added after seeing the results, are in `data/prespec.json`.

### 2.3 How many people pay for ChatGPT?

The statistic I’m after is the fraction of people who use ChatGPT in a given country each week who also pay for ChatGPT. The best I can do is use overall statistics. As of 2 December 2026 OpenAI reportedly had over 100m paying ChatGPT subscribers [@techcrunch2026payers; @techish2026payers], including businesses, and 1.2bn people using ChatGPT each week, the latter of which I could also find on OpenAI’s website [@openai2026wallet].

If there are 100m paying ChatGPT subscribers then that’s {{bounds.global_average|.1%}} of 1.2bn weekly ChatGPT users, although this assumes each subscription corresponds to a different weekly user and doesn’t tell us the fraction who pay personally. If instead there are 120m paying subscribers, that’s {{bounds.global_average_120m|.0%}}. I chose the latter figure because in September 2026 OpenAI said over 90% of people using its products each week used them for free [@openai2026impact]. These are only back-of-the-envelope scenarios given the different reference dates and products covered.

To make this a bit more concrete I gave each of {{bounds.economies}} economies the same share of weekly ChatGPT users as its share of all the generative AI users I could count across those economies. I used Microsoft’s estimates of the fraction of 15–64-year-olds using generative AI in the first quarter of 2026 [@microsoft2026q1] and World Bank population data [@worldbank2026wdi]. How well this describes ChatGPT usage I don’t know. Even the gap Microsoft estimates in generative AI usage between the ‘Global North’ and ‘Global South’ went from 10.6 percentage points in late 2025 to 12.6 in the second quarter of 2026 [@microsoft2026diffusion].

On this reckoning India accounts for {{bounds_india_11pct.india_share_used|.0%}} of ChatGPT users. Suppose every single one of the 100m paying subscribers lived in India. Even then at most {{bounds.by_country.IND.upper_no_assumption|.0%}} of the people I’ve assigned to India would pay. For almost every other country this exercise tells me that at most 100% pay, which I knew already. The lower bound in each country is zero.

If I further assume that the fraction of ChatGPT users who pay doesn’t decrease with GDP per capita, then if some fraction of ChatGPT users in India pay, at least that fraction of users in each richer country must also pay. Dividing 100m by the estimated number of ChatGPT users in India *and in every richer country* gives an upper bound of {{bounds.by_country.IND.upper_monotone|.1%}} for India ({{bounds.by_country.NGA.upper_monotone|.1%}} for Nigeria and {{bounds.by_country.BRA.upper_monotone|.1%}} for Brazil).

OpenAI said on 18 February 2026 that over 100m people in India used ChatGPT each week and on 27 February that over 900m people did so worldwide [@openai2026indiausers; @openai2026worldusers]. Dividing one lower limit by the other gives 11%, which needn’t be India’s share even if both figures referred to the same day. But say it was 11%. Giving India that share and apportioning the rest as before raises the first upper bound from {{bounds.by_country.IND.upper_no_assumption|.0%}} to {{bounds_india_11pct.upper_no_assumption|.0%}} and the second only from {{bounds.by_country.IND.upper_monotone|.1%}} to {{bounds_india_11pct.upper_monotone|.1%}}.

**Table 3. Upper bounds on the share of weekly ChatGPT users who pay, by country**

{{TABLE3}}

*The first column of figures estimates users of any generative AI service aged 15–64, in millions. I use each country’s share of that total to apportion 1.2bn weekly ChatGPT users. The next three columns give upper bounds. With the income restriction, the fraction paying can stay the same or rise as GDP per capita rises. A bound of 100% tells us nothing. The last column gives separate estimates from surveys and payment records [@bitkom2026; @datta2026whopays; @lds2026nber; @reuters2026genai]. NA means I have no estimate.*

I have some doubts about my second assumption. Of the nine countries in the Reuters survey the poorest, Argentina, is the only one in Latin America. There 10% of adults said they’d personally paid for AI, twice the fraction in the UK, although Plus costs {{reuters.ARG.plus_pct_monthly_gdp_pc|.1f}}% of monthly GDP per capita in Argentina and {{reuters.GBR.plus_pct_monthly_gdp_pc|.1f}}% in the UK. Across the nine countries the rank correlation between income and the fraction paying is {{reuters_rho_income.rho|.2f}} (p = {{reuters_rho_income.p|.2f}}).

The Reuters Institute asked adults about paying for AI generally. To test my assumption I’d have to ask weekly ChatGPT users about paying for ChatGPT. In the US, for instance, 13% of adults said they paid for AI, as against 2.9% going by card records [@lds2026nber]. In the UK the survey and bank figures both happen to be about 5%.

## 3. Subscription prices, wages and usage

### 3.1 What does OpenAI charge where?

Of the {{wide_n}} countries for which I have prices, {{price_income_elasticity.ChatGPT Plus.n_usd_priced}} are billed in US dollars. The highest list price I found for ChatGPT Plus was in Colombia. At the exchange rate on the day I looked, 99,900 Colombian pesos came to ${{D.COL.plus_list_usd|.2f}}, more than I’d have paid in Hungary, Denmark or the UK. Brazil, Canada and the Philippines were among the cheapest.

I’d be wary of concluding OpenAI particularly wants to charge Colombians a lot for ChatGPT. Leaving the price in pesos alone and letting the exchange rate do the work could have much the same effect. I have precisely one day’s prices.

![Figure 2. ChatGPT list price against income](../figures/fig2_price_vs_income.svg)

Say I live in a country with a tenth the GDP per capita of yours. Fitting a line to the log prices and log incomes in Figure 2, I’d expect to pay about 9% less than you for Plus and 29% less for Go. The income elasticity of the list price is {{price_income_elasticity.ChatGPT Plus.elasticity|.3f}} for Plus (SE {{price_income_elasticity.ChatGPT Plus.se|.3f}}), {{price_income_elasticity.ChatGPT Pro 200.elasticity|.3f}} for the $200 plan, about {{price_income_elasticity.ChatGPT Pro 500.elasticity|.2f}} for the $100 and $500 plans and {{price_income_elasticity.ChatGPT Go.elasticity|.2f}} for Go, which ranges from ${{price_income_elasticity.ChatGPT Go.min_usd|.2f}} to ${{price_income_elasticity.ChatGPT Go.max_usd|.2f}}.

At checkout Plus costs over 2% of monthly GDP per capita in {{two_percent_line.ChatGPT Plus.above_2pct}} of {{two_percent_line.ChatGPT Plus.countries}} countries, Go in {{two_percent_line.ChatGPT Go.above_2pct}} and the $200 plan in {{two_percent_line.ChatGPT Pro 200.above_2pct}}. I borrowed the 2% from the Broadband Commission [@broadbandcommission2018target2], whose target is for entry-level broadband in low- and middle-income countries and uses GNI per capita. I use it simply as a point of comparison.

DellaVigna and Gentzkow [@dellavigna2019uniform] estimate that the median US retail chain they studied forwent $16m a year in profits by charging much the same price across stores. I’d be interested in the corresponding figure for ChatGPT. Go, the plan whose price varies most with income, may show ads, excludes GPT-5.6 Sol and gives limited access to Codex [@openai2026go]. Anthropic has no paid plan cheaper than Pro [@anthropic2026plans].

### 3.2 Two walls

For about as much work as it takes a Brazilian developer to buy a month of Pro ({{D.BRA.pro200_hours_of_dev_work|.1f}} hours), a Nigerian developer can buy a month of Plus ({{D.NGA.plus_hours_of_dev_work|.1f}} hours, or ${{D.NGA.plus_checkout_usd|.2f}}). I’ve assumed a 40-hour week, 52 weeks a year, throughout.

Of course, if I’ve already paid for Plus, what I’m interested in is how much more I’d have to pay to keep going. Switching to the $200 plan would cost me an additional ${{upgrade.BRA.usd|.2f}} a month in Brazil and ${{upgrade.USA.usd|.0f}} in the US. At median developer wages that’s {{upgrade.BRA.hours|.1f}} hours of additional work here and {{upgrade.USA.hours|.1f}} there.

**Table 1. ChatGPT prices as a share of one month’s median gross developer pay**

{{TABLE1}}

*I’ve pooled the 2024–2026 Stack Overflow surveys. Pay is in nominal US dollars before tax. † Fewer than 30 responses in Madagascar (n = {{thin_pay.countries.MDG}}), Ethiopia ({{thin_pay.countries.ETH}}) and Saudi Arabia ({{thin_pay.countries.SAU}}). The last column uses ILO average monthly gross earnings of professionals, 2017–2025 depending on country. Singapore reports a median for full-time residents. Morocco has no series and I excluded Madagascar’s because it fell below the statutory minimum wage. Checkout prices include tax where OpenAI specifies a rate.*

![Figure 1. Price as a share of monthly developer pay](../figures/fig1_price_to_developer_pay.svg)

I’d have to work {{D.BRA.plus_hours_of_dev_work|.1f}} hours a month for Plus at the Brazilian developer median, as against {{D.USA.plus_hours_of_dev_work|.1f}} in the US, {{D.IND.plus_hours_of_dev_work|.1f}} in India and {{D.IDN.plus_hours_of_dev_work|.1f}} in Indonesia. For the $200 plan the corresponding fractions of a month’s pay are {{D.BRA.pwr_pro200_dev_pct|.1f}}%, {{D.USA.pwr_pro200_dev_pct|.1f}}%, {{D.IND.pwr_pro200_dev_pct|.0f}}% and {{D.IDN.pwr_pro200_dev_pct|.0f}}%. The $100 plan alone costs {{D.USA.pwr_pro100_dev_pct|.1f}}% in the US, {{D.IND.pwr_pro100_dev_pct|.0f}}% in India and {{D.NGA.pwr_pro100_dev_pct|.0f}}% in Nigeria. The $500 plan would cost {{D.NPL.pwr_pro500_dev_pct|.0f}}% of a month’s pay in Nepal and {{D.NGA.pwr_pro500_dev_pct|.0f}}% in Nigeria.

In Nigeria even my choice of occupation makes a rather large difference. Plus takes {{D.NGA.pwr_plus_dev_pct|.1f}}% of the median developer’s pay and {{D.NGA.pwr_plus_professional_pct|.0f}}% of the average professional’s. The latter figure is {{D.EGY.pwr_plus_professional_pct|.0f}}% in Egypt and {{D.PAK.pwr_plus_professional_pct|.0f}}% in Pakistan. I suspect part of what I’m picking up here is who answers a survey of developers in English.

One Nigerian respondent, whose last use of AI was for software or automation, gave both the price and what they earn in the same answer [@anthropic2026transcripts].

“Anthropic $20 plan is #33500 here in Nigeria. My salary monthly is roughly above #45,000.”

An assistant professor in Egypt earning 11,000 Egyptian pounds said they couldn’t pay ‘for the full version every month’. An Indian paying ₹2,000 a month said it was 10% of their salary. A Brazilian reckoned the 20x plan could take over 20% of a well-paid developer’s salary [@anthropic2026transcripts]. A teacher in Cameroon said a subscription ‘costs a quarter of my salary’ (in Anthropic’s translation from French) [@anthropic2026halfmillion]. Given where I went looking for these examples, mostly among people asking for lower prices, I’ve no idea how typical they are.

### 3.3 What if I write in Portuguese?

I took the same set of sentences in English and Portuguese from FLORES-200 and counted the tokens using OpenAI’s `o200k` encoding [@flores2022; @tiktoken2026]. In English I got 52,421 tokens. In Portuguese I got 64,248. Say I’m paying by the token to have the text summarised. Before the model has written a word of the summary I’ve already spent about 23% more on the Portuguese version.

Relative to English I get {{D.BRA.tokens_vs_english_o200k|.2f}} times as many tokens in Portuguese, {{D.EGY.tokens_vs_english_o200k|.2f}} in Arabic, {{D.IND.tokens_vs_english_o200k|.2f}} in Hindi, {{D.PAK.tokens_vs_english_o200k|.2f}} in Urdu, 2.13 in Yoruba (which also uses the Latin alphabet) and {{D.ETH.tokens_vs_english_o200k|.2f}} in Amharic. With the older `cl100k` encoding I got {{D.IND.tokens_vs_english_cl100k|.1f}} for Hindi and {{D.EGY.tokens_vs_english_cl100k|.1f}} for Arabic, much as Petrov et al. and Ahia et al. found in 2023 [@ahia2023cost; @petrov2023unfairness].

If I’ve paid for a month’s use and both versions fit in my allowance, of course, the extra cost to me of writing in Portuguese is zero. It’s when I try to do something else with what’s left of the allowance that I might notice the difference. ChatGPT and Codex share usage limits to which tokens count [@openai2026limits]. There’s also the question of how much text I can fit in the context window to begin with.

I couldn’t repeat the exercise for Claude without an API account. Anthropic says that, for the same text, its tokeniser from version 4.7 onwards produces about 30% more tokens than its predecessor [@anthropic2026tokenizer].

### 3.4 How well did I do?

**Table 2. Pre-specified hypotheses**

{{TABLE2}}

*Spearman rank correlations. H1 and H4 use October 2026 data and exclude Ethiopia. H2 and H3 use interviews from 29 September to 7 October. Prices are from December. The Holm column adjusts permutation p-values for four tests. For H2 I get ρ = {{H2_alt_access.rho|.2f}} using the broader access category (n = {{H2_alt_access.n}}) and {{H2_alt_lower_prices_public.rho|.2f}} using requests for lower prices in the public interviews. Dropping Madagascar, Ethiopia and Saudi Arabia, with fewer than 30 pay responses each, gives {{thin_pay.prespecified_rho.H1.rho|.2f}}, {{thin_pay.prespecified_rho.H2.rho|.2f}}, {{thin_pay.prespecified_rho.H3.rho|.2f}} and {{thin_pay.prespecified_rho.H4.rho|.2f}} in the first ρ column (n = {{thin_pay.prespecified_rho.H1.n}}).*

Had I stopped at the first column of correlations in Table 2, I’d have thought I’d done rather well. The more of a developer’s pay it takes to buy Plus, the less people use Claude per capita (ρ = {{T.H1.rho|.2f}}), the more often they ask for better access on cost grounds ({{T.H2.rho|.2f}}) and the less often they ask for safer AI ({{T.H3.rho|.2f}}). All three survive the Holm correction. I can drop any one country and keep all three signs. Substituting the ILO figures for developer wages I get {{professional_wage_version.H1.rho|.2f}}, {{professional_wage_version.H2.rho|.2f}} and {{professional_wage_version.H3.rho|.2f}}.

But I’d have done at least as well on all three counts had I saved myself the trouble of collecting prices and wages and just looked up GDP per capita.

Take usage, where I get a correlation of {{T.H1.rho|.2f}}. Controlling for GDP per capita I get {{T.H1.partial_given_gdp|.2f}}. If instead I control for how much of a month’s pay Plus costs, the correlation between GDP per capita and usage is still {{T.H1.partial_gdp_given_pwr|.2f}}. For the two sorts of requests I get partial correlations of {{T.H2.partial_given_gdp|.2f}} and {{T.H3.partial_given_gdp|.2f}} for the price-to-wage ratio, and {{T.H2.partial_gdp_given_pwr|.2f}} and {{T.H3.partial_gdp_given_pwr|.2f}} for income. None of the three partial correlations for the ratio is statistically distinguishable from zero here. By my own criterion in Section 2.2 I haven’t isolated a price effect.

![Figure 3. Cost complaints and safety requests against income](../figures/fig3_cost_and_safety_vs_income.svg)

Do I just have too few countries? With {{E4_wide.H1.n_wage}} countries for which I have at least ten pay responses, the partial correlation between the price-to-wage ratio and usage, controlling for income, is {{E4_wide.H1.partial_pwr_given_gdp|.2f}} (p = {{E4_wide.H1.p_partial|p}}). I also regressed the share asking for better access mainly because of cost on log GDP per capita and the log price of Plus. The coefficient on price is {{E1_cost_share.gdp_plus.ln_plus_price.b|.2f}} (p = {{E1_cost_share.gdp_plus.ln_plus_price.p|p}}, n = {{E1_cost_share.gdp_plus.n}}).

If I divide the price by developer pay before taking logs I do get a statistically significant coefficient ({{E1b_cost_share_skilled_wage.both.ln_pwr_dev.b|.2f}}, p = {{E1b_cost_share_skilled_wage.both.ln_pwr_dev.p|p}}), though I’m now down to {{E1b_cost_share_skilled_wage.both.n}} countries. But taking ranks in the same {{E1b_cost_share_skilled_wage.both.n}} countries gives a partial correlation of only {{E4_wide.H2.partial_pwr_given_gdp|.2f}}. I’d be more inclined to make something of this result if it didn’t depend quite so much on how I ran the test.

As for H4, I’d based my guess in part on Anthropic’s September 2025 report that over half the use of Claude in India was for coding [@anthropic2025uneven]. By October 2026 I get {{D.IND.claude_coding_share_pct_2026_10|.0f}}% for India and {{D.USA.claude_coding_share_pct_2026_10|.0f}}% for the US. Across countries ρ = {{T.H4.rho|.2f}} (Holm p = {{T.H4.p_holm|p}}).

It turns out I picked a particularly bad month for my hypothesis. Using the release that applies the same method to every month, I get {{E8_coding_over_time.2025-08.IND|.0f}}% for India in August 2025 and a correlation across countries of {{E8_coding_over_time.2025-08.rho|.2f}}. The correlation was negative from April to August 2024, turned positive later that year and stayed between {{E8_range.lo|.2f}} and {{E8_range.hi|.2f}} from December 2024 right through September 2026.

I looked this up *after* seeing the October result. Had I used the average coding share over the preceding twelve months I’d have got ρ = {{E8_coding_12m_to_sep_2026.rho|.2f}}. Controlling for income I’d have got {{E8_coding_12m_to_sep_2026.partial_given_gdp|.2f}}, much the same problem as with my other three hypotheses.

I also tried looking at how much browsing people do on a desktop [@statcounter2026], thinking it might tell me something about the sort of work they do on Claude. The desktop share of web traffic is practically uncorrelated with the price-to-wage ratio (ρ = {{DESK_PWR|.2f}}) and, if anything, negatively correlated with coding share (ρ = {{DESK_COD|.2f}}). StatCounter covers browsing in general, so this is a fairly loose check.

### 3.5 Changes in usage

Brazil’s usage index went from {{E5_change.series.BRA.2025-01|.2f}} in January 2025 to {{E5_change.series.BRA.2026-10|.2f}} in October 2026. I’d have liked to know what happened to the price of a subscription in Brazil in the meantime. I have over two years of monthly usage data and one day’s prices.

Between October 2025 and October 2026 the index rose {{E5_change.change_pct.SAU|.0f}}% in Saudi Arabia, {{E5_change.change_pct.ARG|.0f}}% in Argentina, {{E5_change.change_pct.BRA|.0f}}% in Brazil and {{E5_change.change_pct.PAK|.0f}}% in Pakistan and fell {{E5_change.change_pct.KEN_abs|.0f}}% in Kenya, {{E5_change.change_pct.NGA_abs|.0f}}% in Nigeria and {{E5_change.change_pct.USA_abs|.0f}}% in the US. American usage could perfectly well have gone up in absolute terms and its index down, had usage elsewhere grown faster. The correlation between the price-to-wage ratio and the change in log usage index is {{E5_change.rho_pwr_vs_log_change|.2f}} (n = {{E5_change.n}}).

For India I could put a date to one change. Anthropic introduced rupee prices in mid-July 2026, starting at ₹2,000 inclusive of tax [@businesstoday2026india]. India’s index averaged {{india_rupee_price_july_2026.pre_mean|.2f}} in the three months before July and {{india_rupee_price_july_2026.post_mean|.2f}} in the three months from August. I can’t see much of a jump. I’ve no comparison group, though, and OpenAI was also offering free use of Go in India [@openai2026goindia].

## 4. Who asks for lower prices?

### 4.1 What if I use up my allowance?

Say I pay $200 a month for a coding agent, use up my allowance and write to the company suggesting they let me use it more for the same $200. I’d be quite interested in knowing how much, if anything, the company is making out of me as it is.

In January 2025 Sam Altman said OpenAI was losing money on Pro because people used it more than expected [@altman2025losing]. When Anthropic introduced weekly limits in July it gave the example of someone who’d used tens of thousands of dollars’ worth of Claude on a $200 subscription [@anthropic2025weekly]. GitHub has since moved Copilot to billing by the token, saying the old arrangement was unsustainable [@github2026billing].

Even a customer who more than covers the cost of serving them may be a bad deal if serving them means turning down someone willing to pay more. In the nine months to September 2026 Alphabet spent $132bn on property and equipment and Meta $83bn. Microsoft spent $116bn in its financial year to June [@alphabet2026capex; @meta2026capex; @msft2026capex]. I can’t tell from these rather sizeable sums how often a firm would actually have to turn anyone down.

Suppose, though, that OpenAI has capacity to spare and would be happy to charge me less in Brazil. Why would anyone in the US continue to pay $200 if they could buy my subscription off me for less? Steam tightened its rules in 2020 after people used VPNs to shop in cheaper countries [@steam2020vpn]. Google checks where people sign up for YouTube Premium [@youtube2024vpn].

With an AI subscription I needn’t even sell anyone the account. I could sell the answers one at a time. Anthropic reports that three labs used about 24,000 fraudulent accounts to generate over 16m exchanges with Claude and that a single proxy network ran over 20,000 accounts at once [@anthropic2026distill]. In China resellers offer Claude for as little as a tenth of the official price [@chinatalk2026tokens]. I don’t know how much of a discount intended for Brazilians would end up going to resellers. For that matter a reseller guide puts the price of Claude *higher* in Nigeria than in the US [@cheapregions2026]. Steam says it was currency volatility that led it to give up pricing in pesos in Argentina and in lira in Turkey [@steam2023usd].

A US customer could of course just ask for the Brazilian price. In pharmaceuticals, where the link between prices can be formalised, Dubois, Gandhi and Vasserman [@dubois2022bargaining] find in their model that tying American prices to foreign ones would raise foreign prices by much more than it would cut American ones. I know of no corresponding estimate for AI subscriptions.

### 4.2 What does it cost to serve one more subscriber?

In Anthropic’s amended registration statement of 10 November 2026 I found ${{anthropic_9m_2026.usd_bn.revenue|.3f}}bn in revenue for the nine months to September and, in Note 8, ${{anthropic_9m_2026.usd_bn.cost_of_revenue|.3f}}bn in cost of revenue [@anthropic2026prospectus; @anthropic2026s1a]. From these unaudited GAAP figures I get a gross margin of {{anthropic_9m_2026.gross_margin|.1%}}, up from {{anthropic_9m_2026.gross_margin_9m_2025|.1%}} in the same nine months of 2025. Fortune put OpenAI’s ‘compute margin’ on paying users at 70% in October 2025 [@fortune2025compute]. That figure is for paying users only and uses a different definition of cost.

I’d be making quite a leap if I concluded from the former figure that Anthropic could afford to give me an {{anthropic_9m_2026.gross_margin|.1%}} discount. For one thing, subscriptions account for {{anthropic_9m_2026.subscription_share|.0%}} of revenue. For another, where in the accounts would I find what I cost Anthropic if I used Claude for free? Under sales and marketing, it turns out. That’s where Note 8 puts ‘compute and infrastructure costs associated with providing free access’, without saying how much they came to.

Subtracting *all* ${{anthropic_9m_2026.usd_bn.compute|.3f}}bn spent on compute and infrastructure from revenue leaves {{anthropic_9m_2026.margin_after_all_compute|.0%}} before salaries, marketing and other expenses. I can’t then subtract all ${{anthropic_9m_2026.usd_bn.rnd|.3f}}bn of R&D expenditure, as I’d be subtracting some of the same compute twice. Anthropic reported a GAAP operating loss of ${{anthropic_9m_2026.usd_bn.operating_loss|.3f}}bn (operating margin {{anthropic_9m_2026.operating_margin|.1%}}).

With spare capacity, a new subscriber paying more than they cost to serve helps pay for training. How much I’d use on a cheaper plan and how much I’d have paid in its absence are both missing from the accounts.

I could also wait. Epoch estimates that a given level of capability gets about 13 times cheaper a year [@EmbersonRoodman2026Price]. Gundlach et al. [@Gundlach2026Progress] get a five- to tenfold fall in the cost of attaining a given benchmark score and a three- to eighteenfold *increase* in the cost of running the frontier model. If all I want done next year is what I got done this year, waiting may well be worth my while.

### 4.3 Software work and the choice of vendor

Had Anthropic interviewed me just after I’d used AI to work on this website I’d probably have counted as a ‘builder’ in Figure 4. Had it interviewed me just after I’d used AI to read a judgment I mightn’t have. All I go by is whether the last use was tagged ‘Software and automation’ [@anthropic2026transcripts].

In {{E2_builders_lower_prices.all.n|,}} interviews, comparing people in the same country, builders were {{E2_builders_lower_prices.all.mh_rd_pp|.1f}} percentage points more likely than others to ask for lower prices (SE {{E2_builders_lower_prices.all.rd_se_pp|.2f}}, pooled odds ratio {{E2_builders_lower_prices.all.mh_or|.2f}}, 95% confidence interval {{E2_builders_lower_prices.all.or_lo|.2f}} to {{E2_builders_lower_prices.all.or_hi|.2f}}). They were also {{E2b_builders_raise_limits.mh_rd_pp|.1f}} points more likely to ask for higher usage limits.

![Figure 4. Builders: price requests and Chinese model use](../figures/fig4_builders.svg)

In {{E2_builders_lower_prices.all.countries_positive}} of the {{E2_builders_lower_prices.all.countries_30plus}} countries with at least 30 people in each group, builders ask for lower prices more often than other users. The left panel shows the countries in Table 1 with at least 50 in each group. Below $13,000 in GDP per capita, {{E2_builders_lower_prices.gdp_pc_below_13k.raw_exposed_pct|.0f}}% of builders ask for lower prices and the difference is {{E2_builders_lower_prices.gdp_pc_below_13k.mh_rd_pp|.1f}} percentage points. At or above $13,000 it’s {{E2_builders_lower_prices.gdp_pc_13k_plus.mh_rd_pp|.1f}} points.

No wages enter that comparison. Still, dropping the three countries with fewer than 30 pay responses in Table 1 moves the difference from {{thin_pay.builders_all.mh_rd_pp|.2f}} to {{thin_pay.builders_drop3.mh_rd_pp|.2f}} points (SE {{thin_pay.builders_drop3.rd_se_pp|.2f}}, positive in {{thin_pay.builders_drop3.countries_positive}} of {{thin_pay.builders_drop3.countries_30plus}} countries). Restricting the wider sample to countries with at least 30 pay responses gives {{thin_pay.builders_pay30.mh_rd_pp|.2f}} points (positive in {{thin_pay.builders_pay30.countries_positive}} of {{thin_pay.builders_pay30.countries_30plus}}).

The 2026 Stack Overflow survey [@stackoverflow2026] asked people, whether or not they programmed for a living, whose models they’d used. Where Plus costs at least 1% of a month’s developer pay, {{E6_chinese_vendor.pooled_pct_pwr_ge_1pct|.0f}}% of respondents had used a model from a Chinese company, as against {{E6_chinese_vendor.pooled_pct_pwr_lt_1pct|.0f}}% elsewhere. The former figure is based on just {{E6N|d}} countries and India accounts for {{E6IND|d}} of the {{E6TOT|d}} answers.

Across {{E6_chinese_vendor.n_countries}} countries with at least 25 answers each, the correlation between the fraction naming a Chinese vendor and the price-to-wage ratio is {{E6_chinese_vendor.rho|.2f}}. Here, for once, the ratio does better than income. Controlling for GDP per capita I get {{E6_chinese_vendor.partial_given_gdp|.2f}} (p = {{E6_chinese_vendor.p_partial|p}}, unadjusted). Going the other way I get {{E6_chinese_vendor.partial_gdp_given_pwr|.2f}}. I get similar results requiring 15 or 40 answers. All {{E6_chinese_vendor.n_countries}} countries have at least 30 pay responses.

I then tried leaving the price of ChatGPT out of my measure of how expensive ChatGPT is. Instead of dividing the price by developer pay I divided 1 by developer pay. To three decimal places the partial correlation went from {{E6_decomposition.ratio_given_income|.3f}} to {{E6_decomposition.inverse_pay_given_income|.3f}}.

For price on its own, controlling for both income and pay, I get {{E6_decomposition.price_given_income_and_pay|.2f}} (p = {{E6_decomposition.p_price_given_income_and_pay|.2f}}). I can’t even tell from this comparison whether, *within* Brazil, say, it’s the worse-paid developers who use Chinese models more often.

A respondent could perfectly well have used both ChatGPT and a Chinese model. When I look at the fraction who say they switched tools because of cost, the partial correlation with my ratio, controlling for income, is {{E6_switched_for_cost.partial_given_gdp|.2f}}. On OpenRouter, Chinese models account for 67% of tokens used by companies classified as being in the Global South [@cnbc2026openrouter]. Derivatives of Alibaba’s Qwen went from 1% of new fine-tunes to 69% in the two years to February 2026 [@atom2026]. Neither figure tells me who switched or why.

Where a user lives can itself be hard to tell. A study found 17 unofficial ‘shadow APIs’ used in 187 academic papers and cited prices, difficulties paying and regional restrictions as reasons for using them [@shadow2026]. Anthropic’s Economic Index assigns no country to conversations coming through VPNs, proxies or data centres [@anthropic2026aei]. To the extent people in a country rely on these to get access, I’ll undercount usage there. By how much I don’t know.

It’s sometimes suggested that a firm pricing people out also forgoes their feedback. PRISM, for instance, over-represents white, educated and Western raters despite aiming for a representative sample [@prism2024], and model answers are closest to opinion in the US and countries like it [@goqa2023]. But one could quite easily get an unrepresentative sample of people to rate model answers without charging any of them a cent. I haven’t found evidence tying either result to subscription prices.

### 4.4 Do the same people ask for safer AI?

Comparing respondents in the same country, the odds of asking for safer AI among those asking for lower prices were {{E3_lower_prices_vs_safer.mh_or|.2f}} times the odds among everyone else. Splitting countries at $13,000 in GDP per capita I get, to two decimal places, {{E3_lower_prices_vs_safer_by_income.below_13k.mh_or|.2f}} below and {{E3_lower_prices_vs_safer_by_income.above_13k.mh_or|.2f}} above.

Now suppose I’d been interested in whether people who keep running out of tokens care about safety. Substituting requests for higher usage limits for requests for lower prices I get an even smaller odds ratio ({{E3_benchmark_raise_limits_vs_safer.mh_or|.2f}}). I’d be reluctant to read that much into what someone happens to ask Anthropic to change. Anthropic could tag as many as six things in an answer. Having gone to some trouble to explain one complaint, though, I might well leave it at that.

Take the people who last used AI for software, for instance. As a group they ask for lower prices {{E2_builders_lower_prices.all.mh_rd_pp|.1f}} percentage points more often than the rest and for safer AI {{E2c_builders_safer.mh_rd_pp|.1f}} points more often.

## 5. Who should pay for access?

### 5.1 What public money buys

At the rate the IndiaAI Mission charges, the price of a month of ChatGPT Plus in India would rent me a GPU for {{scale.india_gpu_hours_per_plus_month|.0f}} hours [@indiaai2026]. I’d still have to get hold of a model and set it up. If what I wanted was to spend this afternoon having a coding agent work on my website, I’m not at all sure how much I’d get done.

India’s programme has a budget of over ₹10,300 crore and offers over 38,000 GPUs at ₹65 an hour [@indiaai2026]. Brazil’s plan calls for R$23bn in investment between 2024 and 2028 [@brazil2025pbia] and the EU has opened a tender for up to seven AI gigafactories [@eurohpc2026]. Where to put the machines is a question in its own right, particularly for countries in what Lehdonvirta, Wu and Hawkins [@lehdonvirta2024compute] call a ‘Compute Desert’.

The UN Secretary-General’s July 2025 report suggested $1bn to $3bn for AI capacity-building and the August 2026 report recommends about $3bn over two to four years [@unsg2025financing; @unsg2026challenges]. I couldn’t find a corresponding pledge or General Assembly decision. Just to give an idea of the sum involved, at the US list price $3bn would pay for a year of Plus for {{scale.plus_subscription_years_from_3bn_m|.1f}}m people.

I was curious what OpenAI’s proposed ‘Right to AI’ [@openai2026industrial] would entitle me to in Brazil. The paper envisages a basic level of access for free or at low cost, without quoting a price. Anthropic’s proposal [@anthropic2026framework] relates levies and dividends to unemployment, with the US in mind. I couldn’t find in either paper a discussion of what the firm charges for its own $20 subscription abroad.

### 5.2 What users asked Anthropic to do

An Indonesian suggested Anthropic might do as Valve does with Steam. An Indian asked for ‘geography-specific pricing’ and another reckoned that adjusting the $200 plan for purchasing power would bring it down from ₹20,000 to ₹4,000 [@anthropic2026transcripts].

I’d guessed that people asking for lower prices would also be more likely than others in their country to mention public provision. I searched the respondents’ side of {{ENGN|,}} English-language interviews. One problem with my first attempt at finding requests for regional pricing was that I’d managed to count people who happened to mention developing countries. I tightened both searches after reading some of the matches. Table 4 gives both versions.

**Table 4. Requests for lower prices and other proposals in English interviews**

{{TABLE4}}

*I searched respondents’ own words. Of 40 matches I checked for public provision, about 11 were relevant using the broad search and 28 using the stricter one. For regional pricing about 34 of 40 strict matches were relevant. The within-country difference is the Mantel–Haenszel estimate in percentage points (pp), with its standard error in parentheses. The last two columns include everyone in each income group, whether or not they asked for lower prices. I give the further breakdown in `data/results.json`.*

Of the people who asked for lower prices, {{E7_governance_keywords.public_provision_strict.price_complainers.pct|.2f}}% mentioned public provision by the stricter definition, {{E7_governance_keywords.public_provision_strict.mh_rd_pp|.2f}} percentage points more than other people in the same country (SE {{E7_governance_keywords.public_provision_strict.mh_se_pp|.2f}}). Even here I’ve included, e.g., someone asking that AI be made free for everybody, who may have no particular view on who should pay for it.

Of the {{E7_governance_keywords.regional_pricing_strict.poor_price_complainers.n|,}} people asking for lower prices in countries with GDP per capita under $13,000, my stricter searches turned up {{E7_governance_keywords.regional_pricing_strict.poor_price_complainers.hits}} mentions of regional pricing ({{E7_governance_keywords.regional_pricing_strict.poor_price_complainers.pct|.1f}}%) and {{E7_governance_keywords.public_provision_strict.poor_price_complainers.hits}} of public provision, a right to AI or free access for all ({{E7_governance_keywords.public_provision_strict.poor_price_complainers.pct|.1f}}%). Dividing the first count by the second gives the {{REGPUB|.1f}} in the abstract. At or above $13,000 I get {{E7_governance_keywords.regional_pricing_strict.rich_price_complainers.hits}} and {{E7_governance_keywords.public_provision_strict.rich_price_complainers.hits}}, respectively, out of {{E7_governance_keywords.regional_pricing_strict.rich_price_complainers.n|,}} ({{E7_governance_keywords.regional_pricing_strict.rich_price_complainers.pct|.1f}}% and {{E7_governance_keywords.public_provision_strict.rich_price_complainers.pct|.1f}}%). The same person could mention both.

Basic income comes up in {{E7_governance_keywords.ubi.gdp_13k_plus.pct|.1f}}% of interviews in richer countries and {{E7_governance_keywords.ubi.gdp_below_13k.pct|.1f}}% in poorer ones, a little less often among those asking for lower prices. Hardly anyone mentions taxing AI.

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

If all these tokens were input tokens to Sonnet 5.6, it would cost between ${{agentic_task.Claude Sonnet 5.6.usd_all_cached|.2f}} (all cached) and ${{agentic_task.Claude Sonnet 5.6.usd_all_uncached_input|.2f}} (none cached), the latter being {{agentic_task.Claude Sonnet 5.6.hours.USA.1|.2f}}, {{agentic_task.Claude Sonnet 5.6.hours.IND.1|.2f}} and {{agentic_task.Claude Sonnet 5.6.hours.NGA.1|.1f}} hours’ worth of median developer compensation in the US, India and Nigeria, respectively. Of course, the actual bill can exceed ${{agentic_task.Claude Sonnet 5.6.usd_all_uncached_input|.2f}}, as output tokens cost $10 per million [@anthropic2026pricing].

As of 25 December 2026, GPT-6 Luna and Claude Haiku 5.5 each cost $0.10 per million input tokens and $0.50 per million output tokens. For prompts over 100,000 tokens long Haiku charges five times as much. For shorter prompts a million input tokens cost $4 on Opus 5.6 and $8 on GPT-6.3 Astra or Fable 5.2. DeepSeek charges $0.15 per million input tokens to V4.1 Flash off-peak and $0.30 at peak times [@anthropic2026pricing; @deepseek2026pricing; @openai2026api].

Are price elasticities high enough for there to be much of a Jevons effect? Short-run elasticities estimated by Demirer et al. [@demirer2025emerging] are a tad over unity, so probably not much. In data from OpenRouter, token usage is only 0.5–0.7% greater where prices are 10% lower, although for some especially cheap models token spending does increase as prices fall. That said, the length of prompts has quadrupled on average [@Aubakirova2026OpenRouter].

### 6.3 How many buyers would trade down?

Suppose I’m about to cancel Plus and, on seeing that Go is available, downgrade instead. OpenAI gets less out of me than it did last month and more than it would have got out of me this month had it not introduced Go.

In data from the UK, 70.2% of ChatGPT Go subscribers had not previously paid for ChatGPT or any other AI product, while 11.9% downgraded from another, more expensive ChatGPT subscription [@datta2026whopays]. We don’t know from the fact that someone paid for some AI product in the past how much they would have paid for ChatGPT in a given month had there not been an option to downgrade. Nor do we know how many first-time buyers of Go would otherwise have bought Plus.

More abstractly, let *G* and *L* be the monthly prices, net of sales tax, of Go and Plus, respectively, *k* the monthly cost of serving a new Go customer and *r* the number of people switching from Plus to Go for every additional person paying OpenAI as a result of introducing Go. Holding constant the cost of serving someone who switches, introducing Go increases profits if and only if

*G* − *k* > *r*(*L* − *G*).

The UK data don’t tell me what *r* is. Suppose everyone who downgraded would otherwise have stayed on Plus. If I count everyone else who bought Go as a new payer, I get 0.119/0.881 ≈ 0.14. If I count only those who’d never paid for AI, I get 0.119/0.702 ≈ 0.17. Table 5 uses the first of these two illustrative scenarios, before rounding.

**Table 5. What a cheap tier can afford**

{{TABLE5}}

*I’ve taken out any tax included in OpenAI’s prices. The break-even ratio sets k to zero. The monthly budget is what’s left per additional paying customer under the first scenario. I divide it by the API list prices of 25 December 2026 to get millions of uncached input tokens for GPT-6 Luna, Claude Sonnet 5.6 and GPT-6.3 Astra, respectively. For these three models output tokens cost five times as much.*

Ignoring serving costs, one person switching from Plus to Go in India would just about undo the gain from four new Go subscribers. That’s a break-even *r* of {{INDBREAK|.2f}}, higher than in either scenario.

Under the first scenario OpenAI could spend ${{cannibalisation.IND.max_serving_cost_usd|.2f}} per month serving an additional Go customer in India. Under the second that falls to ${{IND17|.2f}}. At list prices ${{cannibalisation.IND.max_serving_cost_usd|.2f}} could buy about {{cannibalisation.IND.mtok_uncached_sonnet|.1f}}m uncached input tokens to Sonnet, less than half what’s used in an average agentic coding task! This back-of-the-envelope exercise says nothing definitive about OpenAI’s costs of serving ChatGPT Go customers or reasons for its particular choice of restrictions, of course.

### 6.4 Meter the discount

I’ve been assuming firms discount tokens for end users by offering flat-rate subscriptions. Another option would be to offer customers a set number of tokens each month. Suppose, for instance, customers could buy $5 worth of tokens each month for $2. Reselling the lot at list price would leave a reseller at most $3 per month per verified account. For a network of 20,000 accounts like that discussed in Section 4, this amounts to $60,000 per month before expenses. Bergemann, Bonatti and Smolin [@bergemann2026menu] make a related suggestion, although in their scheme customers can choose how to divide their token budget across different LLMs and providers are paid their marginal costs.

A firm could trial such an option, perhaps offering fewer tokens on a better model for the same price as ChatGPT Go, and study resulting usage patterns and downgrades. Firms could try requiring local payment methods, phone numbers and work histories to reduce resale. I’d want to know how often legitimate customers were screened out. I’d also be interested in learning how often customers circumvented these measures by teaming up or using proxies. My $3 per account per month assumes firms only offer one such discounted bundle per account.

For the same set of translated FLORES sentences, Amharic used {{D.ETH.tokens_vs_english_o200k|.1f}} times as many tokens as English and Hindi used {{D.IND.tokens_vs_english_o200k|.1f}} times as many. Before implementing different allowances by language, I’d want to better understand whether such ratios persist for the mixtures of prose and code typical of LLM API usage.

### 6.5 Experiments with cheaper AI for (nearly) everyone

Suppose, for instance, the government wanted to underwrite access to ChatGPT Plus for 100,000 budding developers. A voucher good for one month of Plus would cost the government $2m using US list prices, or $24m for a year’s worth of monthly vouchers (about {{INDSHARE|.1f}}% of the cost of the IndiaAI Mission). I’d let recipients spend the equivalent with any participating firm charging no more than its list price.

If firms discounted the same amount of metered use by half off-peak, annual costs could drop to $12m ({{INDSHARE_HALF|.2f}}%). (I know of no estimates of queuing times to access unused compute.)

As with any such programme, I’d want to track take-up and the fraction of voucher users who were already subscribers. Suppose I’ve been paying for Plus all year and the government offers to pay for it next year. I could comply with every last requirement of the programme and carry on doing precisely what I was doing. Conceivably all 100,000 of us could. Take-up would be 100% and the number of additional subscribers zero.

Anthropic’s November filing describes a contribution to its Public Benefit Fund of 846,840,960 Class N shares, equivalent to 5% of its fully diluted shares on the June 2026 basis [@anthropic2026s1a]. Among the possible uses of the fund it mentions extending access to underserved communities (p. 149). Earlier in the same document it warns that giving people free access could reduce paid subscriptions (p. 82).

## 7. Limitations and directions for future work

### 7.1 Limitations

The interviews miss people deterred from signing up for Claude due to its price. While I can measure how often existing users ask for discounts, I can’t measure how often would-be users are deterred from signing up.

I have OpenAI list prices in {{wide_n}} countries but use Anthropic data for usage. Although ChatGPT Plus and Claude Pro on iOS tend to have similar list prices in most countries in my 23-country analysis, they differ in terms of exact features, usage allowances and availability. OpenAI has at times offered free trials of ChatGPT Go in India [@openai2026goindia], complicating the interpretation of both demand for paid ChatGPT in India and price elasticity estimates.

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
4. **For each additional person paying for ChatGPT**, more than {{BRABREAK|.2f}} existing subscribers in Brazil or {{INDBREAK|.2f}} in India switch from Plus to Go. Those are the break-even ratios before serving costs. Including the cost of serving new users lowers both if the cost of serving switchers stays the same.
5. **In the next round of comparable interviews**, among people asking for lower prices in countries with GDP per capita under $13,000, the stricter English searches in Section 5.2 pick up public provision, a right to AI or free access for all more often than regional pricing.
6. **Two million uncached input tokens** on a then-current frontier model cost less than a tenth of an hour’s pay for the median Nigerian developer. At December 2026 prices for Opus 5.6 they cost {{agentic_task.Claude Opus 5.6.hours.NGA.1|.1f}} hours’ pay.

I’d have particular difficulty testing the first and fourth from outside the firm. For the first I’d need paid subscriptions by country over time. For the fourth I’d also need to distinguish new payers from people changing plans and estimate what they’d have done otherwise.

## 8. Conclusion

If OpenAI introduced a cheaper ChatGPT option in Brazil, I’d love for it to report what fraction of the people taking it up had previously paid for a more expensive one and, six months later, for a researcher to compare the change in paid subscriptions per capita here with the change in a similar country where OpenAI hadn’t introduced it.

After all, a cheaper ChatGPT option could be popular merely because existing customers, happy to see such an option introduced, switch to it.

While ChatGPT Pro costs the equivalent of {{D.BRA.pro200_hours_of_dev_work|.1f}} hours of work for the median Brazilian developer, I don’t know how many additional Brazilians would buy it if it cost the equivalent of {{D.USA.pro200_hours_of_dev_work|.1f}} hours here, as it does in the US.

## Data and code

The 23-country panel is in `data/bui_wp001_panel.csv`. Running `scripts/run_analysis.py` on the files in `data/raw` reproduces the panel, tables, figures and most of the numerical results. Some inputs and straightforward calculations are entered directly. I’ve listed sources, dates and gaps in `data/sources.json` and collected 26 literature entries in `data/canon.json`. The original hypotheses and amendments are in `data/prespec.json`.

The 26 December 2026 revision added AI Hours. On 27 December I clarified the assumptions about who pays and added OpenAI’s February usage figures. The 28 December correction groups different names for South Korea and Moldova under their respective country codes before calculating earnings and survey shares. South Korea then has enough responses to bring the comparisons of model use and switching in Section 4.3 to 54 countries. On 30 December I added the extra cost of moving from Plus to Pro in Brazil and the US and clarified the assumptions behind Table 5. The 23-country panel and the four pre-specified tests are unchanged.

## References

{{REFERENCES}}
