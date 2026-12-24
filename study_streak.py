#!/usr/bin/env python3
"""Study Streak: a tiny pomodoro timer that logs sessions and tracks streaks."""
import argparse
import json
import time
from datetime import date, timedelta
from pathlib import Path

LOG_FILE = Path.home() / ".study_streak.json"


def load_sessions(path=LOG_FILE):
    if not Path(path).exists():
        return []
    return json.loads(Path(path).read_text())


def save_session(session, path=LOG_FILE):
    sessions = load_sessions(path)
    sessions.append(session)
    Path(path).write_text(json.dumps(sessions, indent=2))
    return sessions


def current_streak(sessions, today=None):
    """Consecutive days with at least one session, ending today or yesterday."""
    days = {s["date"] for s in sessions}
    day = today or date.today()
    if day.isoformat() not in days:
        day -= timedelta(days=1)  # streak still alive if yesterday was logged
    streak = 0
    while day.isoformat() in days:
        streak += 1
        day -= timedelta(days=1)
    return streak


def weekly_summary(sessions, today=None):
    """Minutes per day for the last 7 days, oldest first.

    Pre-filling zeros keeps empty days visible; sessions older than
    the window are ignored because their date is not in totals.
    """
    today = today or date.today()
    days = [today - timedelta(days=i) for i in range(6, -1, -1)]
    totals = {d.isoformat(): 0 for d in days}
    for s in sessions:
        if s["date"] in totals:
            totals[s["date"]] += s["minutes"]
    return [(d, totals[d.isoformat()]) for d in days]


def run_timer(minutes, subject, label="Studying"):
    seconds = int(minutes * 60)
    print(f"{label} {subject} for {minutes:g} min. Ctrl+C to stop early.")
    try:
        for remaining in range(seconds, 0, -1):
            print(f"\r{remaining // 60:02d}:{remaining % 60:02d} left", end="", flush=True)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopped early - session not logged.")
        return False
    print("\nDone! 🎉")
    return True


def notify(title, message):
    """Desktop notification if plyer is installed; silent no-op otherwise.

    Imported here, not at the top, so a missing plyer can never crash
    the timer or stats. Notifications are a bonus, never a requirement.
    """
    try:
        from plyer import notification
        notification.notify(title=title, message=message,
                            app_name="Study Streak", timeout=10)
    except Exception:
        pass


def cmd_start(args):
    if run_timer(args.minutes, args.subject):
        sessions = save_session({
            "date": date.today().isoformat(),
            "subject": args.subject,
            "minutes": args.minutes,
        })
        streak = current_streak(sessions)
        print(f"Logged. Current streak: {streak} day(s).")
        notify("🍅 Session complete", f"{args.subject} done. Streak: {streak} day(s).")
        if args.break_minutes > 0:
            if run_timer(args.break_minutes, "break", label="Taking a"):
                notify("Break over", "Back to it 💪")


def cmd_stats(_args):
    sessions = load_sessions()
    if not sessions:
        print("No sessions yet. Run: python study_streak.py start --subject RB2203")
        return
    total = sum(s["minutes"] for s in sessions)
    print(f"Sessions: {len(sessions)}  Total: {total:g} min  Streak: {current_streak(sessions)} day(s)")
    by_subject = {}
    for s in sessions:
        by_subject[s["subject"]] = by_subject.get(s["subject"], 0) + s["minutes"]
    for subject, mins in sorted(by_subject.items(), key=lambda kv: -kv[1]):
        print(f"  {subject}: {mins:g} min")
    print("Last 7 days:")
    for day, mins in weekly_summary(sessions):
        bar = "█" * int(mins // 10)
        print(f"  {day:%a %d %b}  {bar} {mins:g} min")


def main():
    parser = argparse.ArgumentParser(description="Pomodoro timer with streak tracking")
    sub = parser.add_subparsers(dest="command", required=True)
    start = sub.add_parser("start", help="Start a focus session")
    start.add_argument("--minutes", type=float, default=25)
    start.add_argument("--subject", default="General")
    start.add_argument("--break-minutes", type=float, default=5,
                       help="Break length after the session (0 = no break)")
    start.set_defaults(func=cmd_start)
    stats = sub.add_parser("stats", help="Show totals and streak")
    stats.set_defaults(func=cmd_stats)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
