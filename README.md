<div align="center">

![banner](assets/banner.svg)

# 🍅 Study Streak

A tiny terminal pomodoro timer that logs your focus sessions and tracks your study streak. Built to stay consistent through the semester.

</div>

<details>
<summary><b>usage</b></summary>

```bash
# start a 25-minute session (default)
python study_streak.py start --subject rb2203

# custom length
python study_streak.py start --minutes 50 --subject "data analytics"

# see totals, per-subject minutes and current streak
python study_streak.py stats
```

sessions are saved to `~/.study_streak.json`. a streak counts consecutive days with at least one completed session; it stays alive if you studied yesterday but not yet today.

</details>

<details>
<summary><b>tests</b></summary>

```bash
python -m unittest discover tests
```

</details>

<details>
<summary><b>roadmap</b></summary>

- [x] break timer after each session (`--break-minutes`, 0 to skip)
- [x] weekly summary chart (last 7 days in `stats`)
- [x] desktop notification when the timer ends (optional: `pip install plyer`)

</details>

## what i learned

- keeping session data in a plain json file (`~/.study_streak.json`) is enough for a small cli, no database needed
- streak logic has a tricky edge case: studying yesterday but not yet today should keep the streak alive, not reset it
- making the desktop notification optional (via `plyer`) keeps the timer working everywhere, even without the extra install
