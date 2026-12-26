# Anthropic survey notes (collected 2026-12-25)

## The study (title, date and size confirmed)
"What half a million people want from AI", The Anthropic Institute, Dec 10, 2026. Lead author Kunal Handa. Source: survey_report2026.
- N = 490,074 interviews; 187,098 published (CC BY 4.0). Report says 180 countries; its chart data lists 175 country codes.
- Field: Sep 29 to Oct 7, 2026. Pop-up invitation on Claude.ai and Claude Code; Free, Pro, Max accounts at least two weeks old.
- Mode: Anthropic Interviewer (Claude), about 15 minutes, nine main questions plus follow-ups.
- Languages: total not stated in the report; public data is multilingual (see dataset `language`).
- **Sample: existing Claude users, self-selected. Not representative of the public.**

## Predecessors
- "What 81,000 people want from AI", Mar 18, 2026: fielded one week in Dec 2025, 80,508 interviews, 159 countries, 70 languages, Claude.ai opt-in. Regional and global values only here.
- "What 1,250 professionals told us about working with AI", Dec 4, 2025: crowdworker-recruited pilot; HF dataset Anthropic/AnthropicInterviewer. Not country data.
- The two large studies are "not directly comparable" (questions and participants changed).

## Coding definitions
- Question for safety/access: "Is there anything you'd want Anthropic to do, or do differently?" Claude tagged up to six categories per question; multi-label.
- "Develop AI more safely": "developing AI with more care, for example, by slowing down, staying true to Anthropic's values, being more transparent, blocking misuse, and protecting privacy." Public subtags also include refuse military use, protect environment, human creators, AI welfare, work with others.
- "Improve access to it": "enabling more use of AI, such as by reducing prices or adding more features." **Access is not affordability**: it includes features and usage limits. Use `Lower prices` (pub_) or `access_mainly_because_of_cost`.
- `access_mainly_because_of_cost`: "wanted better access mainly because of the cost"; chart axis "said AI is too expensive". Shown for countries with at least 15 such people.
- `econ_change_stories_moved_up`: among stories of AI changing own job/pay/clients/business, share moving the person up. Not a concern measure; not asked directly.
- `want_ai_to_change` and `keep_unchanged`: questions 6 and 7. The 2026 study has no "vision/aspiration" coding like 81k (entrepreneurship, professional excellence, learning).
- Regulation: `pub_anything_else: Business and governance > Regulation and law` (spontaneous, last open question only; so a low number is not low support).
- 81k "governance" is a concern category (legal frameworks, liability, oversight), 14.7% global. 81k "AI sentiment" region chart is labelled sentiment but its axis is the NEGATIVE rate.

## Data layers in the CSV
- No prefix: published counts over all 490k (shares computed as people / interviews).
- `pub_`: my tabulation of the 187,098 public interviews; denominator all public interviews in the country. Public runs higher on safety (about -0.4 to +6 points across our 23) and usually slightly higher on access (MDG +17, n=91). Do not mix layers.

## Our 23 countries (all 490k, except n public)
| iso3 | n all | n public | safer % | access % | cost % | econ moved up % |
|---|---|---|---|---|---|---|
| USA | 77212 | 32003 | 43.22 | 21.03 | 1.91 | 75.35 |
| GBR | 13095 | 4987 | 44.32 | 22.35 | 2.32 | 74.42 |
| DEU | 24859 | 8948 | 43.53 | 25.44 | 2.65 | 66.71 |
| SGP | 2658 | 998 | 30.78 | 26.07 | 2.93 | 74.77 |
| IND | 30386 | 11992 | 22.52 | 33.14 | 5.05 | 75.2 |
| BRA | 31907 | 12411 | 21.14 | 29.76 | 4.54 | 84.33 |
| MEX | 12629 | 5590 | 27.03 | 25.51 | 3.29 | 82.98 |
| IDN | 8155 | 2781 | 19.29 | 28.51 | 5.74 | 84.15 |
| VNM | 3691 | 1411 | 19.02 | 32.84 | 5.36 | 74.77 |
| PAK | 4991 | 2084 | 20.38 | 35.76 | 7.29 | 66.07 |
| ARG | 10525 | 4271 | 24.28 | 24.5 | 3.22 | 82.51 |
| COL | 8741 | 3772 | 24.59 | 28.41 | 4.43 | 83.52 |
| PER | 4791 | 1642 | 18.87 | 36.36 | 4.53 | NA |
| TUR | 4756 | 1813 | 27.86 | 35.22 | 6.31 | 65.25 |
| NGA | 7264 | 3382 | 10.71 | 36.22 | 8.92 | 82.28 |
| ZAF | 3328 | 1283 | 25.84 | 28.28 | 5.59 | 76.76 |
| EGY | 2920 | 1038 | 17.36 | 38.84 | 7.43 | 74.59 |
| MAR | 1489 | 466 | 18.47 | 36.13 | 6.58 | NA |
| SAU | 2182 | 729 | 19.29 | 38.08 | 4.26 | NA |
| KEN | 1704 | 687 | 16.78 | 35.62 | 7.63 | 75.97 |
| MDG | 457 | 91 | 16.85 | 30.42 | 7.66 | NA |
| NPL | 717 | 272 | 24.83 | 35.43 | 6.28 | NA |
| ETH | 482 | 175 | 16.39 | 37.55 | 7.05 | NA |

Country-level data on safer AI vs access, and on cost, DOES exist. Paid vs free splits do NOT.

## Report's headline relations (country level)
Safer AI vs GDP per working-age person r = 0.886; "too expensive" r = -0.894.

## Stated limitations
Sample bias (Claude users only, likely favourable); self-selection (15-minute opt-in; publication adds more); question wording and follow-ups shape answers (change question listed work, school, healthcare, government); self-reports; occupations inferred; Claude did categories and tags, only spot-checked; snapshot in time.

## Verbatim quotes (as published; report unless marked 81k)
1. "... a monthly plan costs a quarter of my salary. It's really difficult to afford." (Teacher, Cameroon; translated from French)
2. "the choice between food and AI." (One person in Germany)
3. "stick to your principles. keep caring about safety. work on cost reductions so the tech is accessible to everyone and intelligence isn't locked behind a financial barrier many can't access." (United States)
4. "It's worth taking a step back, slowing down a bit ... I hope we don't set the world on fire in pursuit of making it brighter." (Spain)
5. "... There really is a scenario where AI destroys humanity, but that's a matter of probability. If you slow AI down, science slows down with it, and that means lives that could have been saved won't be. That isn't a matter of probability; if you slow down, it's certain." (Japan; translated from Japanese)
6. "Slow down." (a founder who writes 98% of their code with AI)
7. "I'd like AI to redistribute wealth from the billionaires to the masses." (Teacher, Canada; excerpt)
8. "... in the country where I live there is a lot of corruption and bribery, but if an AI handles everything, it would be almost impossible to steal from it or bribe it" (Mexico; translated from Spanish)
9. "I hope administrative stuff, like filling out forms, etc., gets simpler. And for things to be more fair, so the people who need public benefits can get them, not just the ones who know how to fill out forms the best." (Germany; translated from German)
10. (81k) "I'm in a tech-disadvantaged country, and I can't afford many failures." (Entrepreneur, Cameroon)
11. (81k) "Coming from Africa, not based in the US or in the UK, getting funding is very difficult." (Entrepreneur, Uganda)
12. (81k) "How do you develop something responsibly when you have yet to understand its capabilities?" (Marketer, Australia)
