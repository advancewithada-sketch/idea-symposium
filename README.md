# The Idea Symposium

## Make it yours

This is a starting point, not a finished product. It was built for one person's work, and every rule in it is meant to be changed to fit yours. Nothing in here is precious.

- Fill in the `[BRACKETED]` placeholders in [`PROMPT.md`](PROMPT.md) with your own details.
- Read [`FEATURES.md`](FEATURES.md). It explains each feature, why it's there, and which part of the prompt to edit to turn it off, loosen it or swap it.
- Edit the prompt in plain words. If a rule doesn't fit how you work, rewrite it or delete it.
- Run it once by hand after every change and read what comes back.

One agent made of several scheduled jobs, built around one idea bank. Every idea lands in the same Bank, wherever it came from: your sheet, notes, bookmarks, Google searches, blog and newsletter posts, slides, carousels. Ideas are grouped by the argument underneath, overlapping cards are flagged side by side, and timing is marked.

On schedule, the jobs keep it fed: the sheet syncs in twice a day, your Instagram numbers are scored nightly, Google searches land every Sunday, the Sunday picker lays out the week with voice-note questions, and a check marks videos scheduled or posted.

It never writes an idea. You decide what's the same idea, which hook wins and what's worth saying.

The Bank view itself (the grouping, the overlap flags, the timing marks) is in Marketing HQ, below. The prompts for every job are in [`PROMPT.md`](PROMPT.md). Each feature, and how to change it, is in [`FEATURES.md`](FEATURES.md).

## Do this first

Before you build anything, open your idea sheet and add ONE idea of your own, in your own words. The first sync will have something real to bring in, and you'll watch your idea land in the bank.

## Keep your ideas in a sheet you own

Make a Google Sheet (or an Excel file) the home for your ideas, and let the dashboard copy from it. It's the safer setup, for security reasons:

- The sync only reads. It copies new and changed rows into your bank and never writes back, so no agent can edit, clear or delete your ideas.
- If the sheet ever looks emptied, the sync stops and tells you, instead of wiping your bank to match.
- Google Sheets and Excel both keep version history, so any change can be rolled back.
- You decide who can open it with the sheet's own sharing settings. The agent only needs to read it.
- Your ideas aren't locked inside any one tool. If you ever stop using the dashboard, the sheet is still yours, exactly as you left it.

The prompt reads a Google Sheet out of the box. If you live in Excel, keep the file in Google Drive, or change the first step of job 1 to read it from wherever it lives.

## The dashboard: Marketing HQ

This agent reports into one section of **Marketing HQ**, a single dashboard where all of the marketing agents land. The whole dashboard is free in its own repo: [marketing-hq](https://github.com/advancewithada-sketch/marketing-hq). Open it locally to see every section with sample data, or publish it as a Claude artifact with a database and point this agent at it.

## Features

- Flags overlapping ideas side by side
- Marks timing: in season within 3 weeks, or trending
- Scores your Instagram numbers every night
- Sunday picks come with voice-note questions so your story is in the video
- Never writes an idea for you

## You need

- A paid Claude plan with scheduled tasks.
- A dashboard or app the jobs can read and write: an idea bank, a calendar of video cards, a few settings docs and an activity log.
- A Google Sheet where you type ideas, and the Google Drive connector.
- A Meta token for your Instagram account, kept in a file only you can read, and a script that pulls your posts from the Instagram Graph API.
- Slack, for the one Sunday message.
- Python on the machine that runs the tasks, for [`trends.py`](trends.py).

## The jobs

| Job | When | What it does |
| --- | --- | --- |
| 1. Sheet sync | Twice a day | Copies new and changed rows from your idea sheet into the bank, one way only. Each idea carries a stable key, so edits land on the right card. |
| 2. Nightly Instagram scoring | Every night | Snapshots each post once its numbers have settled, then ranks your lanes and formats by saves plus shares per post, then views. |
| 3. Sunday picker | Sunday, inside the nightly task | Picks the week's videos from your bank with a reason for each, adds six voice-note questions to every video, and lays the week on your calendar. |
| 4. Trending on Google | Sundays | Pulls Google autocomplete for your starting phrases, checks each search in Google Trends, and refreshes a "Trending on Google" list with direction and numbers. |
| 5. Video schedule check | Twice a day | Moves video cards to Scheduled or Posted from the posting schedule on each card, checked against Instagram and your YouTube channel's public feed. |

## What stays yours

- What's the same idea, which hook wins and what's worth saying.
- Which picks make the cut. The picker hands you a shortlist with reasons; you nix, shuffle or swap, and it never re-picks a title you removed.
- The story. The picker gives you questions; your answers are the video. It never puts a fact, a number or a feeling in your mouth.
- Which Google searches become ideas. A search only becomes a card when you add it.

## What it will never do

- Write an idea, a story, a number or a result.
- Write to your idea sheet. The sync reads it and nothing flows back. If the sheet looks cleared, it changes nothing and tells you.
- Delete a card, or edit a card you made yourself.
- Overwrite a day you planned by hand, or change a filmed date.
- Move a video card backwards, or touch a carousel card.
- Post, schedule, upload or delete anything on any platform, or email anyone.
- Print, log, message or store your Meta token.

## Set it up

### 1. Lay out the sheet and the bank

Give your idea sheet these columns, in this order: Title, Content Summary, Angles, Category, Tags, Times Used, Last Used, Source, Embed URL. Then, in your dashboard, name your lanes (a theme plus the keywords that identify it in a caption) and keep three lists: published, idea bank and nixed.

### 2. Create the jobs

In Claude Code, open Scheduled tasks and create one task per job, using the schedules in [`PROMPT.md`](PROMPT.md). Jobs 2 and 3 are one task: paste both blocks together. Fill in every `[BRACKETED]` value first.

### 3. Run each one once by hand

Hit Run now on each task. Read the sheet sync's settings doc, the first week of picks and their reasons, and the first Trending on Google list. If something is wrong, the fix is usually in your sheet, your lanes or your bank, not in the prompt.

## Files

| File | What it is |
| --- | --- |
| `FEATURES.md` | Each feature, why it's there, and which part of the prompt to edit to change it |
| `PROMPT.md` | Every job's prompt and schedule, with `[BRACKETED]` placeholders for your details |
| `pick.example.json` | The shape of one Sunday pick, with its six voice-note questions |
| `trends.py` | The Google Trends script job 4 runs, plain JSON out |

## Shared as-is

These are the jobs as they run for one Fractional COO, with every personal detail taken out. No support, no roadmap. Fork it and make it yours.

Made by Ada from [theoptimized.ceo](https://www.theoptimized.ceo).
