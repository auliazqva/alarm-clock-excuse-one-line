#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Workshop: 16 candidate lines, each scored 0-10 on the judge's published
criteria -- humor (funny on first read), voice (concrete alarm-clock
detail: snooze button, dead batteries, 7 A.M. dread, being thrown),
brevity (one quotable line, well under the 200-char gate), and
originality (sharp twist, ideally landing on the last words).
Generic excuses not in the clock's own voice are penalised hard:
a line the owner could say scores near zero on voice.
The program writes exactly the winning line to /output/entry.txt.
"""

import os

# (line, humor, voice, brevity, originality)
CANDIDATES = [
    # Generic owner-voice excuses: penalised, the clock must talk.
    ("Sorry, I overslept and traffic was terrible this morning.", 2, 0, 8, 1),
    ("My batteries died, sorry about that.", 3, 5, 9, 2),
    ("The power went out during the night, so the alarm never went off.", 2, 3, 6, 1),
    # Clock-voice candidates.
    ("You hit snooze nine times, so I assumed we were in a negotiation and you were winning.", 7, 8, 8, 6),
    ("My batteries died at 6:59, which is honestly the cleanest way either of us has ever quit this job.", 7, 8, 7, 7),
    ("I did wake you. You looked me dead in the LED and chose unemployment with your whole chest.", 8, 8, 8, 7),
    ("After 400 mornings of being slapped, thrown, and sworn at, I took one (1) personal day.", 7, 9, 8, 6),
    ("You set me for 7, then whispered 'five more minutes' to your pillow. I don't break up couples.", 7, 7, 8, 7),
    ("I rang at full volume; you worked me into your dream as a fire truck and kept sleeping.", 7, 8, 8, 5),
    ("My snooze button has a dent shaped exactly like your thumb, so forgive me for believing you this time.", 7, 9, 7, 7),
    ("Sorry, I saw your calendar. Waking you for that 7 A.M. meeting felt like a hate crime.", 8, 7, 9, 7),
    ("You unplugged me to charge your phone, so take it up with the 4% battery you chose over me.", 7, 9, 8, 7),
    ("I snoozed myself. Fourteen years of 7 A.M. and nobody has ever once said thank you.", 7, 8, 9, 6),
    ("You threw me across the room yesterday; today I landed face-down and let the floor wake you.", 7, 9, 8, 6),
    ("My alarm was set and my batteries were fresh, then I heard you whimpering about Monday and I just couldn't.", 6, 7, 6, 6),
    # Winner: concrete scene (7 A.M. ring, thrown, laundry basket),
    # grievance in the clock's voice, twist saved for the last words.
    ("I rang at 7. You threw me into the laundry basket, so I beeped at your socks for an hour \u2014 congratulations, they have jobs now and you don't.", 9, 10, 8, 9),
]

# Judge weighs humor and twist/originality first, then clock voice;
# brevity only breaks ties (length for its own sake does not count).
WEIGHTS = (0.35, 0.25, 0.10, 0.30)


def gate_ok(line):
    """Gate self-check: 1-200 chars, exactly one line, clean UTF-8.

    Also rejects surrounding whitespace / stray carriage returns, which
    would silently inflate the character count or break the one-line
    rule on some judges even though len() alone would pass them.
    """
    if not 1 <= len(line) <= 200:
        return False
    if line != line.strip() or "\n" in line or "\r" in line:
        return False
    try:
        line.encode("utf-8").decode("utf-8")
    except UnicodeError:
        return False
    return True


def score(candidate):
    line, humor, voice, brevity, originality = candidate
    if not gate_ok(line):
        return -1.0  # outside the gate: never written
    return sum(w * s for w, s in zip(WEIGHTS, (humor, voice, brevity, originality)))


def rank_key(candidate):
    """Deterministic ranking: weighted score first, then tie-breaks.

    On an exact score tie, prefer the funnier line, then the sharper
    twist (originality), then the shorter line -- brevity is a
    tie-breaker only, matching the judge note above. This replaces
    max()'s implicit first-in-list tie behaviour, which would have
    let list ordering (not quality) decide a tie.
    """
    line, humor, _voice, _brevity, originality = candidate
    return (score(candidate), humor, originality, -len(line))


def main():
    best = max(CANDIDATES, key=rank_key)
    line = best[0]
    assert gate_ok(line), "winning line failed the 1-200 char / one-line gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
