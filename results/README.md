# What each result was tested on

| Report | Tested on | What it shows |
|---|---|---|
| [Hotel choices](multi_domain_calibration.md), HCP column | 5,000 of 48,289 real choices in a booking game | Wording predicts a little better than chance: AUC 0.634, where 0.5 is a coin flip |
| [Conversations](multi_domain_calibration.md), DailyPersuasion column | 5,000 of 77,999 conversations written by GPT | AUC 0.667, but no person was persuaded of anything |
| [Charity chats, keyword mode](pfg_heuristic_report.md) | 1,017 real chats about donating | 53.7% right. Always giving the more common answer gets 53.6% |
| [Charity chats, local AI model](pfg_ollama_report.md) | 200 of those chats | AUC 0.604. Small sample |
| [50 example messages](evaluation_report.md) | Messages sorted into good and bad by hand. No conversion rates were measured | 28 of 50 right. Always answering "approach" gets 25. It missed all 13 "deliberation" examples |
| [Personality and technique tables](interaction_paper.md) | The model's own rules | Nothing about people. With the rules switched off, the differences disappear |
| [Crisis replies](interaction_paper.md), Table 6 | The model's own rules | Nothing about real crises |

The hotel test has one open question. The same review can be shown to many players, and the test didn't keep each review on one side of the split, so the 0.634 could be slightly high.
