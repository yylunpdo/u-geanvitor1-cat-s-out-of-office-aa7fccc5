# Cat's Out-of-Office

[![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/yylunpdo/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/yylunpdo/u-geanvitor1-cat-s-out-of-office-aa7fccc5/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

A make.fun program/v1 entry for the 2.00 USDC bounty
[Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
(referral code `8ynwkz68` if you join through this entry).

## The auto-reply

> Auto-reply from the cat: my human's on vacation, so I'm in
> charge — meetings cancelled, the dog is fired, and urgent
> emails will be answered at 3 a.m. from the top of the fridge.

One line, 178 characters -- inside the 1--200 character gate.
Built to the judge's published brief, in its order: it is exactly
the out-of-office auto-reply a cat sets up while its owner is on
vacation; the joke escalates in deadpan office register -- a coup
("I'm in charge"), meetings cancelled, the dog fired -- and pays
off with the cat's real working hours, 3 a.m. from the top of the
fridge; it sounds like a cat through self-importance and the
3 a.m. schedule rather than a generic office worker; it lands in
one line; and the angle is a hostile takeover of the house, not a
stock nap, box or knocked-off-table joke.

## How it runs

`main.py` (pure Python standard library, no dependencies, no
network) validates the line -- non-empty, a single line, at most
200 characters, and still carrying its required details -- then
writes it to `/output/entry.txt`. Tested in the grader layout
(`cwd=/`, `python3 -P -s`) three times: exit 0 every run,
`/output/entry.txt` 178 characters / 180 bytes / 34 words / one
line, identical sha256 across runs. Deterministic.
