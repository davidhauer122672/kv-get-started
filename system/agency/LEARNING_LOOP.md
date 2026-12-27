# How the studio learns (D-131, Dec 27, 2026)
David: "Every learning will be actionable and enforceable for the living content creation production efforts of the Coastalkey Studio."
There is one list: `lessons.json` (readable page: LESSONS.md). A lesson that is not in it is only a note.
Four states: **idea**, **testing**, **rule**, **dropped** (with the reason).

1. **Result.** The evening review and the Growth Room write down what happened, flops too, with numbers.
2. **Idea.** One change that might explain it. Trends start here: when the trend watch, the Spy or `adopt_next.md` shows something at
   three times normal views or more, it becomes an idea with a date and strength TREND.
3. **Test.** One change at a time. The pass mark and the end date are written first (`pass_mark`).
4. **Verdict**, by someone who did not make the video. A winner needs 4 posts a side, read at the same age.
   For watch time, completion, comments or follows per view, each post also needs 200 views. For views, every post counts, flops too.
   Tests already running keep their own marks, such as the movement test to Jan 10.
5. **Rule.** It gets an evidence line, an owner, a check that can fail it, an auditor and a day on which it is judged again.
   No evidence yet: strength JUDGEMENT.
6. **Enforced the same night.** Edit `lessons.json`, run `python3 system/agency/build_agency.py`. The builder writes the lesson into the file
   of the owner and of every agent in `uses`, and the check into the auditor's file. A piece that breaks a rule goes back to its maker.
7. **Judged again** within 30 days or after 10 posts; 14 days for trends, tests and judgement calls. If it no longer beats the
   channel's own median it is dropped. Set `last_judged` and a new `recheck`, or `state: dropped` and `dropped_why`.

**Who does it.** The Brain adds results and ideas in the evening review. The Sunday studio review (STUDIO_REVIEW.md) gives verdicts on taste
and design; `match` ties each ruling there to its lesson here. The Decision Desk judges what is due. au-system checks the list itself.
`python3 system/agency/audit_run.py` reports a studio ruling or a PROVEN line in `knowledge.md` that has no lesson, and every lesson past its day.

**Limits.** A lesson never overrides David, the law or a platform's rules. A lesson that would change one of David's rules is only a proposal.
The Marketing team's tasks belong to another project: it receives LESSONS.md as advice.
