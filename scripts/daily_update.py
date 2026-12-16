"""Update the daily note block in README.md once a day.

Runs from the daily-profile-update GitHub Actions workflow.
Standard library only.
"""

from datetime import date, datetime, timedelta, timezone
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
START_DATE = date(2026, 12, 16)
IST = timezone(timedelta(hours=5, minutes=30))
START_MARK = "<!-- DAILY:START -->"
END_MARK = "<!-- DAILY:END -->"

# One short note per day. The list repeats after it ends.
NOTES = [
    "Read the error message before you search for a fix.",
    "Write a small test for the bug before you fix it.",
    "Name things for what they mean, not for how they work.",
    "Commit small and commit often.",
    "Read the docs for one new library function this week.",
    "Keep a function short so it is easy to test.",
    "Use a clear commit message so future you understands it.",
    "Back up your work before a big refactor.",
    "Ask for help early when you are stuck.",
    "Make the code work first, then make it clean.",
    "Log the input and the output when you debug.",
    "Null is a valid answer. Handle it.",
    "Delete code you do not use.",
    "Format your code so diffs stay small.",
    "Avoid hardcoding values. Put them in config.",
    "Learn one keyboard shortcut today.",
    "Write down the steps before you start a big task.",
    "Test the edge case, not only the happy path.",
    "A good README saves hours for the next person.",
    "Fix the cause, not the symptom.",
    "Use version control for every project, even small ones.",
    "Rest helps you debug faster.",
    "Read your own code out loud to find mistakes.",
    "Check the return value of every function.",
    "Keep secrets out of code and commits.",
    "Use meaningful variable names instead of x and temp.",
    "Small reviews catch big bugs.",
    "Compare your output with the expected output.",
    "Refactor after the test passes.",
    "Document the why, not only the what.",
    "Ship one small thing today.",
]


def build_block(today: date) -> str:
    day_number = (today - START_DATE).days + 1
    note = NOTES[(day_number - 1) % len(NOTES)]
    date_text = f"{today.day:02d} {today.strftime('%b %Y')}"
    return (
        f"{START_MARK}\n"
        f"**Daily note · {date_text} · Day {day_number}**\n"
        f"Today's note: {note}\n"
        f"{END_MARK}"
    )


def main() -> None:
    today = datetime.now(IST).date()
    text = README.read_text(encoding="utf-8")
    if START_MARK not in text or END_MARK not in text:
        raise SystemExit("Daily markers not found in README.md")

    before, rest = text.split(START_MARK, 1)
    _, after = rest.split(END_MARK, 1)
    new_text = before + build_block(today) + after

    if new_text != text:
        README.write_text(new_text, encoding="utf-8")
        print(f"Updated daily note for {today.isoformat()}")
    else:
        print(f"No change for {today.isoformat()}")


if __name__ == "__main__":
    main()
