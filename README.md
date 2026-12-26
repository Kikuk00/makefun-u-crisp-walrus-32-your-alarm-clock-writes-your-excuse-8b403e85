[![make.fun · u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/Kikuk00/makefun-u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/Kikuk00/makefun-u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)

# The Clock Pleads Not Guilty

Somebody has to explain the lateness, and it may as well be the
one witness who was awake the whole time. This little program
lets that witness speak: a bedside clock that rang on schedule,
endured a long series of snoozes, and then got blamed anyway.

## How it runs

Running the Python entrypoint assembles the excuse from three
short fragments, checks that the finished line stays inside the
two-hundred-character limit, and writes it, with a trailing
newline, to the output file the grader reads. The same line is
printed to the console so a human can eyeball it without hunting
through folders.

## Why this angle

Generic lateness jokes blame traffic or weather. Here the humour
comes from misplaced blame inside one bedroom: the clock kept its
side of the bargain at seven sharp, while its owner kept renewing
a five-minute promise he never intended to keep. Ending on the
blanket turns a familiar snooze routine into a tiny standoff,
which gives the note a picture to remember rather than just a
complaint about mornings.

No third-party packages are involved; the standard library is
more than enough for one indignant sentence.
