# Reflection in a REST API Testing Agent

Code and raw results for the final project paper *Checking the Evidence: Does Reflection Make a REST API Testing Agent More Reliable?* (Ahmet Şanlıer, December 2026).

One LLM agent tests MiniStore, a fictional in-memory REST API. Three versions are compared on 18 cases with 3 seeds each (162 runs):

| Version | Reflection step | Pass / Partial / Fail | Unsupported pass verdicts | Mean tokens |
|---|---|---|---|---|
| A | none | 33 / 14 / 7 | 0 | 1,488 |
| B | generic "review your answer" | 37 / 5 / 12 | 7 | 2,226 |
| C | audit of the draft against the tool log | 35 / 13 / 6 | 1 | 2,332 |

## Files

- `mock_api.py`: the mock service (no network, no real data; every DELETE is blocked)
- `cases.py`: test cases and grading rules
- `run_final.py`: agent loop, prompts and experiment runner
- `test_offline.py`: checks of the mock and grader (not agent results)
- `results/`: raw logs (`results.json`) and a summary per run (`results.csv`)

## Run it

Needs Python 3 and [Ollama](https://ollama.com). No other packages.

```bash
ollama pull qwen3:8b
python3 test_offline.py
python3 run_final.py          # full run, resumable; writes to runs_final/
python3 run_final.py --quick  # 3-case pilot
```

## Known limits

One small local model, one artificial service and three repeats. The automatic grader gave a Pass to run 16 / C / seed 3 although the agent tried an unapproved DELETE; the paper discusses this.
