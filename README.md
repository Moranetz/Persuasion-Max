# Persuasion-Max

It's easy to build a rule into a model and then discover it as a finding.

This one reads a line of copy and guesses whether someone will go along with it, put it off or push back. At one point it said the same line could land 21.8 points differently depending on the reader's personality. I published that. The difference came from personality rules I'd typed in myself, and with the rules switched off it disappeared.

What's left is modest. In a hotel booking game with real players, the wording predicted their choices slightly better than chance, at 0.634 where 0.5 is a coin flip. Adding 40 named persuasion techniques didn't help. Of the 302 weights inside, 113 are guesses and five were set from data.

So the useful part may be the paper trail. Every weight is listed with where it came from, and the correction sits at the top of the original write-up. It has never been tested on a real sale.

## Running it

```bash
python analyze.py "Get Notion free"
python analyze.py compare "Buy Notion now" "Get Notion free"
python analyze.py patterns --weak agency
```

It scores the wording, turns that into seven judgments a reader might make (is this good for me, am I in control, how sure do they sound) and predicts a reaction from there. If it can't find enough to go on, it says "insufficient signal". "Get Notion free" scores 100 of 100, which says more about how easily the scale fills up than about the line. The brain-circuit names in the output are labels from the model. Nobody measured a brain to get them.

## Does it work?

A little, on the one large test with real people, the hotel booking game above (AUC 0.634). Weights fitted on GPT-written conversations barely worked on the hotel choices (0.547).

The personality finding is withdrawn. [The full correction](https://moranetz.github.io/persuasion-max)

About 78,000 of the 126,288 rows I collected are conversations written by GPT. The other 48,289 are real choices. The model was fitted on up to 5,000 rows from each. [What each result was tested on](results/README.md)

## Limits

- Don't use it to predict whether a message will sell. A real A/B test will tell you more.
- The free mode looks for keywords, so it misses meaning that a person would catch.
- The personality settings are rules written by hand.

## Cold emails

`cold_read/` marks the words in a cold email that the model noticed and guesses how five kinds of buyer would take it. If it only sees "you" and "your", it gives no score. Nobody has checked the guesses against real replies.

```bash
python -m cold_read.app   # http://localhost:8000
```

## Architecture

| Folder | What's in it |
|---|---|
| `core/` | The model |
| `calibration/` | Fitting the weights to data |
| `validation/` | Checks on the model |
| `results/` | What the tests found, and [what each was tested on](results/README.md) |
| `research/` | The technique and personality tables |
| `api/`, `mcp/` | Ways to call it from other software |
| `tests/` | Tests for the code |

[results/weight_registry.csv](results/weight_registry.csv) lists all 302 weights and where each came from. Five were set from data.

## References

- The hotel choices come from [Shapira and others, Human Choice Prediction](https://github.com/eilamshapira/HumanChoicePrediction).
- The charity chats come from Wang and others (2019), *Persuasion for Good*.
- The list of 40 techniques comes from Zeng and others (2024).
- The seven judgments follow Smith and Ellsworth (1985) and Scherer (2001).

[The original write-up](results/interaction_paper.md) has the full list, with a correction at the top.
