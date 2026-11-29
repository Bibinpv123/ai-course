# Review: Newsletter (How to keep your cookies fresh for longer), round 2
**Score: 3/5**: REVISE

Counts (Bash):
- Subject lines: 38, 38 and 38 characters (all under 50).
- Preview text: 66 characters (under 90).
- Body: 268 words without the list numbers (272 with them). That is within 200–350 for a tip.
- No emoji. Two subheadings, which is the maximum allowed.

Closeness to the source (Bash, shared runs of 5+ words in a row): **94% of the body is word-for-word from `inputs/tip.md`**. For the step list that's correct, because readers follow the steps. But the opening (91%) and the extras section (96%) are copied too.

## What works
- **Facts are accurate and complete.** Every step, temperature and time is kept: "150°C for 2 to 3 minutes", "up to a month", "about 20 minutes". There is nothing invented, and `[day]` and `[how to order]` are kept as placeholders.
- **The call to action is right.** **[Save my box]** matches the source's real next step ("To save a box, [how to order]"), and the Notes say the button should point to the same place.
- **The subject lines are strong**, especially "No more rock-hard cookies on day three", and the preview text sums up the three tricks well.
- **The P.S. is lovely.** "Soft and crisp cookies make lovely friends. Just not tin-mates." is one gentle joke that comes straight from the source's own tip.
- There are no "avoid" words, no emoji, and the greeting and sign-off are warm.

## Must fix
1. **The opening paragraphs are the source pasted in** (quote: "Nothing is sadder than reaching for a cookie on day three and finding it's gone hard. The good news? With a few small tricks, our cookies can stay soft and chewy for days." and "Cookies go stale when the air dries them out. Soft cookies lose their moisture and turn hard…"). Subscribers who read the blog get the same text twice, and it reads like an article, not a letter. → Rewrite the three paragraphs before "Step by step" in your own words, as a note from the kitchen to one friend. Use "we" and "you", short sentences, and only facts and moments the source has: the day-three cookie, air drying them out, crisp ones going soft and bendy, the airtight tin, keeping soft and crisp apart. Add no new facts, smells or reasons. Keep it to roughly the same length.
2. **The "Two little extras" section is also pasted in, and the order line is under the wrong heading** (quote: "Has a cookie gone a little firm? Warm it in the oven at 150°C for 2 to 3 minutes. The edges crisp up again…" followed by "Running low? Our next small batch…"). → Reword the oven and freezer tips in your own voice. Keep every number exactly ("150°C", "2 to 3 minutes", "up to a month", "about 20 minutes"), and keep "your kitchen smells like baking day" because it's the source's sensory moment. Then take the "Running low?" line out of the extras: put it as its own short closing paragraph, just above **[Save my box]**, so the email moves from tips to the next step. Keep `[day]` and `[how to order]` as they are.

Leave the four numbered steps as they are. They should stay this close to the source.

## Optional polish
- "With love," is fine. "From our kitchen to yours," would tie in with the letter-from-the-kitchen feel if you want it.
- After the rewrite, check the body is still between 200 and 350 words with `wc -w`.
