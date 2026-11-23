# The Idea Symposium: features and how to change them

The jobs live in [`PROMPT.md`](PROMPT.md), one section each. Change the words and you change the behaviour. Run the job once by hand after any edit.

## Flags overlapping ideas side by side

**What it does.** In the original, the idea bank view shows cards that make the same argument next to each other, so you can decide whether they are one idea or two.

**Why it's there.** Deciding what's the same idea stays with you. The agent puts the overlap in front of you; it doesn't merge anything.

**How to change it.** The side-by-side view is part of the dashboard, and the dashboard is not in this repo. The nearest controls in [`PROMPT.md`](PROMPT.md) are:
- Job 3, step 6: the picker scores uniqueness against every bank and published title and drops close echoes. Remove "and uniqueness (...)" to stop it, or change "drop close echoes" to "flag close echoes in why" to see them instead of losing them.
- Job 1, step 3: each sheet row gets a key from its title and the first 200 characters of its summary. Change a lot of either and the sync sees a new idea.

## Marks timing: in season within 3 weeks, or trending

**What it does.** In the original, cards are marked when they are in season within 3 weeks or trending.

**Why it's there.** No reason is written down beyond what it does. Keep it if it's useful to you.

**How to change it.** The "in season" mark is part of the dashboard and is not in this repo. "Trending" comes from job 4:
- Job 4, step 2 and the script: `trends.py` compares the first and last month of the past 90 days. Rising means the last month is more than 20 percent above the first; falling means more than 20 percent below. Change the 1.2 and 0.8 in `trends.py` to loosen or tighten that.
- Job 4, step 1: change the topic list to change what gets checked at all.
- Job 4, step 4: change "at most 20 live items per brand" to keep more or fewer.
- Turn it off: delete the job 4 task.

## Scores your Instagram numbers every night

**What it does.** Job 2 pulls your Instagram posts, snapshots each one once it is at least [6] days old, never updates a snapshot after, and ranks lanes and formats by saves plus shares per post, then views per post.

**Why it's there.** A post at day 1 looks nothing like the same post at day 6, so snapshotting once, late, keeps the comparisons fair. Saves and shares come first because they are the signals that someone wanted to keep or pass on what you said.

**How to change it.**
- How settled a post must be: change [6] in job 2, step 4.
- How far back it reads: change [40] in job 2, step 3.
- What it ranks by: change "rank by saves+shares per post, then views per post" in job 2, step 5.
- When to trust the ranks: change [30] in "early_signal true until [30]+ snapshots".
- Another platform: replace step 3 with a pull for that platform, keeping the same snapshot fields.

## Sunday picks come with voice-note questions so your story is in the video

**What it does.** Job 3, step 6 gives every video pick six questions for your voice note: a specific moment, how it felt, what you told yourself then versus now, what you would say to your audience going through it, and one sentence to finish. Step 7 puts them on the calendar card as the outline.

**Why it's there.** So the story is in the video before you are on camera, and because the agent may never put facts, stories, numbers or feelings in your mouth. Your answers are the video.

**How to change it.**
- Different questions: edit the QUESTIONS line in job 3, step 6. Keep "Never put facts, stories, numbers or feelings in my mouth" unless you want the agent writing your story.
- Fewer or more: change "questions [6]" in the pick shape and the list in QUESTIONS.
- Different mix of picks: change [4], [2] and [1] in step 6, or the human-side floor.
- No calendar: delete step 7. The picks still arrive in the Sunday DM.

## Never writes an idea for you

**What it does.** Across the jobs: the sync copies ideas and never writes to your sheet (job 1); the scoring job may not invent an idea, a number, a result or a story (job 2, hard rules); when the bank has nothing that fits, the picker proposes a question, never a claim about your life (job 3); Google searches never become cards unless you add them (job 4).

**Why it's there.** What's the same idea, which hook wins and what's worth saying stay with you.

**How to change it.** These lines are the guardrails, so think before you remove them. If you want more help, loosen one place at a time. For example, job 4 already suggests one short "hook" per search; you could ask job 3 for a draft headline per pick in "why". Each job's hard rules say exactly what it may write, so edit those lines to widen or narrow it.
