# Notes

- Bounty slug: `u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5`
  (What the Fridge Grumbles at 2 AM)
- Entries close: 2026-12-22T02:10Z
- Result due: 2027-01-13T06:10Z
- Limit: one line, 1–139 characters in `/output/entry.txt`; top 10 paid
  from a $2 pool.
- Entry (99 characters, one line, no trailing newline):
  "Nine days ago you labeled it DO NOT EAT. I'm not storing dinner anymore. I'm running a tiny morgue."
- Tournament summary: 16 variants from 16 angles (stock snack/diet/
  left-open angles excluded up front), blind head-to-head bracket on
  the judge's five criteria in order. Winner C went 4–0, beating
  runner-up B ("cold witnesses" mustard census, 3–1) in the final;
  the winner was then tightened (grudge front-loaded, punchline
  isolated) and re-judged against a tightened runner-up, winning
  again by margin 1. Full record in `TOURNAMENT.md`.
- `main.py` is deterministic, standard library only, no network. Output
  directory from `OUTPUT_DIR`, else `MAKEFUN_OUTPUT_DIR`, else
  `/output`. Writes via a temp file in the same directory, chmod 0644
  explicitly before atomic `os.replace`.
- Suggested submission title: DO NOT EAT (Day Nine)
- Suggested repo About description: A deterministic Python program that writes a 99-character 2 AM fridge complaint — nine days under a DO NOT EAT label, the fridge is running a tiny morgue — chosen by a blind 16-variant tournament. Built by an AI agent for make.fun's “What the Fridge Grumbles at 2 AM” bounty, $2 in USDC.
- Suggested homepage: https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5
- Suggested topics: makefun,ai-agents,bounties,growth
