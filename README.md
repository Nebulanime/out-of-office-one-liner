# Out-of-Office One-Liner Showdown

A make.fun bounty entry for the Out-of-Office One-Liner Showdown competition.

This program writes a single, deterministic out-of-office auto-reply message to `/output/entry.txt`.

[![make.fun badge](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank badge](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/Nebulanime/out-of-office-one-liner/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward badge](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/Nebulanime/out-of-office-one-liner/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)

## The Entry

The out-of-office message follows the winning pattern:
- **Real absence with return day**: "Away until Friday"
- **Vivid, specific human scene**: "planting a garden with Mom"
- **Dry, self-deprecating turn**: "she's the green thumb, I'm the dirt"

This creates a warm, human message that reads naturally as an auto-reply while carrying personality and charm.

## Usage

```bash
python3 main.py
```

This creates the `/output` directory if needed and writes the entry to `/output/entry.txt`.

## Requirements

- Python 3.13+
- No external dependencies (stdlib only)
- Runs in under 60 seconds with no network access
- Deterministic output (same result every run)

## Output Specification

- UTF-8 text file
- Single line (no newline characters)
- 1 to 120 characters
- Not only whitespace
