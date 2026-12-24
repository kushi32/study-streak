# 🍅 Study Streak

A tiny terminal pomodoro timer that logs your focus sessions and tracks your study streak. Built to stay consistent through the semester.

## Usage

```bash
# Start a 25-minute session (default)
python study_streak.py start --subject RB2203

# Custom length
python study_streak.py start --minutes 50 --subject "Data Analytics"

# See totals, per-subject minutes and current streak
python study_streak.py stats
```

Sessions are saved to `~/.study_streak.json`. A streak counts consecutive days with at least one completed session; it stays alive if you studied yesterday but not yet today.

## Tests

```bash
python -m unittest discover tests
```

## Roadmap

- [x] Break timer after each session (`--break-minutes`, 0 to skip)
- [x] Weekly summary chart (last 7 days in `stats`)
- [x] Desktop notification when the timer ends (optional: `pip install plyer`)
