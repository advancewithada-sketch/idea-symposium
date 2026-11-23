# The Idea Symposium: prompts

The Idea Symposium is one agent made of several scheduled jobs. Each section below is one job: a schedule and a prompt. Fill in every `[BRACKETED]` value, then paste the prompt into a scheduled task in Claude Code. Point every job at the same dashboard, so they all read and write one idea bank, one calendar and one activity log.

Jobs 2 and 3 run as a single scheduled task: paste the job 2 block and the job 3 block together, one after the other, as one prompt. Every night it pulls and scores; on Sunday it also rebuilds the picks and lays out the week.

## Job 1: Sheet sync

**Schedule:** twice a day, morning and evening, in your timezone (for example 7:31 AM and 7:31 PM).
**Connect:** Google Drive.

One way only, sheet to board. If the sheet looks cleared, it refuses to touch anything and tells you.

```
Keep [YOUR IDEA BOARD] in sync with your idea bank Google Sheet "[YOUR SHEET NAME]" (fileId [YOUR SHEET FILE ID]). One-way only: sheet to board. NEVER write to, edit, clear or replace the Google Sheet. Never post anywhere, never email anyone, never message anyone. Only touch the board's "ideas" collection and its "settings/sync" doc; nothing else. Run quietly: if nothing changed, end without notifying.

1. Read the sheet: Google Drive download_file_content with exportMimeType "text/csv" (the result is saved to a file; parse it with python's csv module, never by eye). Columns: Title, Content Summary, Angles, Category, Tags, Times Used, Last Used, Source, Embed URL. Skip rows with an empty Title.

2. Read the board: list every doc in the "ideas" collection, and get the "settings/sync" doc (note its version).

3. Each sheet row's key = first 12 hex chars of sha1(Title.strip() + "|" + first 200 chars of Content Summary). Board docs that came from the sheet have origin "sheet" and that key in "sheet_key"; their doc id is "i-" + key.

4. SAFETY CHECK FIRST: count board docs with origin "sheet" (S) and valid sheet rows (R). If R is 0, or R < 0.6 x S, the sheet has probably been cleared or truncated. Then DO NOT change any idea. Only update settings/sync (pin its version): {"last_check": now ISO, "warning": "Sheet looks cleared: <R> rows vs <S> on the board. Ideas kept safe here."} and send me one push notification: "Your idea bank sheet looks cleared (<R> rows, the board still has <S>). Nothing was deleted from the board. Check the sheet's Version history to see what cleared it." Then stop.

5. Otherwise sync:
   - NEW rows (key not on the board): set doc "i-<key>" in "ideas" with {n: <row number, 1-based>, title, summary, angles, category, tags, used: Times Used as int (0 if blank), last_used, source, embed, status: "raw", notes: "", origin: "sheet", added: now ISO, sheet_key: key}.
   - EXISTING rows whose sheet fields changed: update (pin the listed version) ONLY the sheet fields {n, title, summary, angles, category, tags, used, last_used, source, embed}. Never touch status, notes, origin or added: those are mine.
   - Rows removed from the sheet: never delete them from the board. Leave them.
   - Ideas with any origin other than "sheet" are mine; never modify them.
   Use batch writes (max 50 per batch). On a version conflict, re-list and redo only the failed docs once.

6. Update settings/sync (pin its version): {"last_sync": now ISO, "last_check": now ISO, "sheet_rows": R, "sheet_id": "[YOUR SHEET FILE ID]", "warning": "", "note": "<n> new, <m> updated"}.

7. If the Google Drive connector is unavailable or the read fails, set settings/sync "warning" to "Couldn't read the sheet on <date>: <reason>" and send one push notification saying the sync couldn't read the sheet and which connector needs attention. Otherwise only notify when the safety check in step 4 tripped.

End with a one-line summary (e.g. "3 new, 1 updated" or "No changes").
```

## Job 2: Nightly Instagram scoring

**Schedule:** every night, late, in your timezone (for example 9:23 PM).
**Connect:** Slack. You also need a Meta token for your Instagram account in a file only you can read, and a script that pulls your posts from the Instagram Graph API.

Snapshots each post once it is at least [6] days old, never updates a snapshot after, and scores your lanes and formats by saves plus shares per post, then views.

```
Track which content lanes [YOUR FIRST NAME]'s audience gravitates to and keep the weekly video picks fresh for [YOUR BRAND] ([YOUR WEBSITE]), one video a day. Everything lives in [YOUR CONTENT DASHBOARD OR SHEET].

HARD RULES: ONLY write to the snapshots, the scores, the picks and the calendar. Never touch anything else, never post, never email. The only message allowed is one short Slack DM to channel_id [YOUR SLACK DM CHANNEL ID], and only when the picks change. Never invent an idea, a number, a result or a story.

1. Today: bash `TZ=[YOUR IANA TIMEZONE] date +%F` and the weekday.

2. READ: the lanes (keywords + the gravitation principle), the published list (with dates), the idea bank (title, lane, status raw|bench|drafting|designed|scheduled|published|retired), the scores, the picks, and every calendar card, past and future.

3. INSTAGRAM: read the Meta token from [YOUR TOKEN FILE] (chmod 600; never print, log, message or store it). Run [YOUR PULL SCRIPT] against the Instagram Graph API for the last [40] days: per post, format, timestamp, permalink, likes, comments, reach, views, saves, shares. If it fails, set scores.warning to "Instagram metrics paused: pull failed (<short error>) on <date>. Tracker retries nightly.", tell me only the first time, clear it when a pull succeeds. A failure never stops steps 6 to 8.

4. SNAPSHOTS: for every post at least [6] days old with none yet, create one: {posted, caption (first ~90 chars), permalink, format carousel|reel|image, lane, reach, views, saves, shares, likes, comments, captured}. One per post, never updated after. Lane: match the caption to published and bank titles first; else the first lane whose keywords hit; else "other". Promos get lane "promo".

5. SCORES: recompute from ALL snapshots, per format and per lane: posts counted, average reach and views, total saves+shares, rank by saves+shares per post, then views per post. early_signal true until [30]+ snapshots.
```

## Job 3: Sunday picker

**Schedule:** part of the job 2 task. Paste this block straight after the job 2 block.

On Sunday it picks the week's videos from your bank, each with six questions for your voice note, and lays them on the calendar. It can run two brands from the same setup; the prompt is written for one.

```
6. PICKS: ONLY rebuild on the Sunday run (for the week starting Monday), or if no picks exist yet. Other nights leave them untouched: never change a "filmed" date, a carousel choice or a video I swapped in. When rebuilding, carry forward unfilmed videos, move filmed ones into history (keep under [20]), never re-pick a title in "nixed". Pick [7]:
- [4] story videos from the bank (status raw, bench or drafting only), scored by lane gravitation in video formats and uniqueness (TF-IDF cosine against all bank and published titles; drop close echoes). At least [2] human-side ([the personal topics your audience comes for]), at most [1] [topic you want to cap]. If the bank has nothing human-side, propose a question, never a claim about my life.
- [2] videos about something I built or sell, rotated so each is pushed before any repeats. Title = what it replaces, never a feature list. No price or link unless I gave one.
- [1] carousel, ctype educational|intro|pitch: never the same kind two weeks running, pitch at most one in three. CTA = a comment keyword from [YOUR LIVE KEYWORDS], never invented; if none fits, leave it empty and say so in "why".
HEADLINES: plain first-person story headlines that say where they are going, no colon subtitles. Unknown story = question headline.
Each pick: {title, why (1-2 sentences citing the real signal), source {kind, id, title}, questions [6], nudge, filmed: ""}. QUESTIONS, for my voice note: a specific moment (when, where, what happened), how it felt, what I told myself then vs now, what I would say to [YOUR AUDIENCE] going through it, one sentence-finisher. Short, warm, plain. Never put facts, stories, numbers or feelings in my mouth. No em dashes, no "It's not X, it's Y".

7. CALENDAR, only when you rebuilt: plan the first Monday-to-Sunday week with no cards. Skip days I planned by hand. Never overwrite, delete or move a card. Never create a card whose title or source matches an existing one, filmed or not, past or future. Card: {date, kind, title, source, state: "idea", outline: the 6 questions numbered + blank line + nudge, notes: why, cta}. Avoid the same kind two days running.

8. If you rebuilt: one Slack DM: "*This week's [7] are on your calendar*", each title with where it came from, then "Each video has questions for your voice note." No DM otherwise.

9. End with a one-line summary.
```

The shape of one pick is in [`pick.example.json`](pick.example.json).

## Job 4: Trending on Google

**Schedule:** Sundays at [your time, e.g. 12:47pm] in your timezone (for that time, cron `47 12 * * 0`).
**Needs:** [`trends.py`](trends.py) saved where the task can run it.

Refreshes one document of Google searches per brand, with Google Trends direction and numbers. Searches are suggestions only: they never become idea cards unless you add them yourself.

```
You refresh the "Trending on Google" section of [YOUR DASHBOARD]. Runs Sundays. Google searches are NOT idea bank cards. They live in one document, [YOUR TRENDING DOC], which the idea bank shows as a "Trending on Google" section with 3 suggestions per brand and an "Add to Bank" button. Only [YOUR FIRST NAME] turns a search into a card. NEVER create, edit or retire anything in [YOUR IDEA BANK COLLECTION]. Do not build phrases from [YOUR FIRST NAME]'s own posts or ideas; use the topic list below.

TOPIC LIST (starting phrases)
[BRAND A] (key "[a]", [what brand A is about]): [starting phrase] · [starting phrase] · [starting phrase] · ...
[BRAND B] (key "[b]", [what brand B is about]): [starting phrase] · [starting phrase] · [starting phrase] · ...

STEPS
1. For each starting phrase, get Google autocomplete: GET https://suggestqueries.google.com/complete/search?client=firefox&gl=us&hl=en&q=<phrase> (JSON; element [1] is the list). Drop off-topic completions ([adjust to your niche: e.g. jobs and salaries, games, songs, lyrics, place names, other languages, reddit]). Pick the closest real search: the completion that best keeps the phrase's meaning. If nothing fits, skip the phrase.
2. Run Google Trends on the closest real search with trends.py (python3 trends.py "<search>"). Wait 3 seconds between calls. If it errors or returns no trend, retry once on the starting phrase; otherwise mark dir "unknown". If both averages are under 10, mark dir "low".
3. Build one item per search: {"q": closest search in sentence case, "dir": "rising"|"steady"|"falling"|"low"|"unknown", "from": first_month_avg, "to": last_month_avg, "also": up to 3 other on-topic completions, "note": optional one plain sentence (e.g. "Jumped from almost nothing, so check it in Google Trends yourself." when from is 0; any rising related search with its growth, e.g. "'<related search>' is up <growth>."; a warning when many completions mean something else), "hook": one short hook you suggest, plain English, no em dashes, no "it's not X, it's Y"}. Never invent numbers; copy them from the script output.
4. Read [YOUR TRENDING DOC] and merge: keep every existing item that has "added" or "dismissed" set exactly as it is (and never bring a dismissed search back as new). For other existing items, replace them with this week's numbers if the same search came back, otherwise drop them. Add new searches. Sort each brand: rising (biggest "to" first), then steady, unknown, falling, low. Keep at most 20 live items per brand.
5. Write it back as an update, pinning the version from your read: {"updated": today's date YYYY-MM-DD, "[a]": [...], "[b]": [...]}. Arrays replace whole, so send the full merged arrays.
6. Log one entry in [YOUR ACTIVITY LOG COLLECTION] (doc id <YYYYMMDDTHHMM>_google): {"at": ISO time, "by": "Sunday task: Trending on Google", "job": "hooks", "status": "ok", "summary": "Trending on Google refreshed: N [BRAND A], N [BRAND B], N rising", "detail": which searches are new and which are rising, with their numbers, "changed": [{"n": N, "what": "searches refreshed"}]}. If anything failed, status "error" and say what.
7. Reply with a short plain summary for [YOUR FIRST NAME]: the top 3 rising per brand with numbers, and anything that looked off. No em dashes.
```

## Job 5: Video schedule check

**Schedule:** twice a day at [your times, e.g. 6:51am and 9:51pm] in your timezone (for those times, cron `51 6,21 * * *`).

Moves video cards on your calendar to Scheduled or Posted from the posting schedule on each card, checked against Instagram and your YouTube channels' public feeds. It never posts, schedules, uploads or deletes anything on any platform.

```
Keep the video cards on [YOUR FIRST NAME]'s content calendar in [YOUR DASHBOARD] showing the right stage, so filmed and scheduled videos stop appearing as "still to film" and posted ones show as Posted. [YOUR FIRST NAME] runs [BRAND A] and [BRAND B]. Run quietly. Never post, schedule, upload or delete anything on any platform, never email anyone, and never message anyone.

THE STAGES the calendar shows for a video card (collection [YOUR CALENDAR COLLECTION]): Idea, Outlined, Transcript in, Caption in, Filmed (filmed: true), Edited (edited: true), Scheduled (state "scheduled"), Posted (state "posted"). Carousels (kind "carousel") use their own "cstage" field: never touch carousel cards.

1. TODAY: bash `TZ=[YOUR IANA TIMEZONE] date '+%F %H:%M'`. T = today's date, NOW = the time.

2. READ: list every card in [YOUR CALENDAR COLLECTION] (save to files) and work over the JSON with python, never by eye. Each card has date, brand, kind, title, state, filmed, edited, and often "posts": a list of {date, time ("9:00am"), platform ("YouTube" or "Instagram"), label, title}. That list is the posting schedule your edit pipeline set up, and the videos in it are scheduled on the platforms.

3. INSTAGRAM CHECK (to confirm what actually went out): bash `pip install --break-system-packages -q google-auth requests`. Fetch [YOUR PULL SCRIPT] and your Meta token from [WHERE YOU KEEP THEM] into a scratch folder (chmod 600 the token; never print, log, message or store it). Run it for [BRAND A]'s Instagram over the last 21 days and save the output as ig.json. The script must list each recent post with its timestamp, caption and permalink (media[]). If a brand's Instagram is not in your pull, rely on the dates in "posts" for that brand's Instagram slots. If the pull fails, carry on with dates only and say so in the log detail.

3b. YOUTUBE CHECK. Read each channel's public feed with bash curl: [BRAND A] https://www.youtube.com/feeds/videos.xml?channel_id=[YOUR BRAND A CHANNEL ID] and [BRAND B] https://www.youtube.com/feeds/videos.xml?channel_id=[YOUR BRAND B CHANNEL ID]. Parse each <entry> with python for title, published (convert to your timezone) and the watch link. The feed lists only public videos, so a video still scheduled or private won't appear. A YouTube slot is CONFIRMED when its channel (labels with "[YT label for brand A]" -> brand A channel, "[YT label for brand B]" -> brand B channel) has a video published on the slot's date whose title matches the card's title (case and punctuation ignored, or one clearly contains the other). If a feed can't be read, carry on with dates only and say so in the log detail.

4. DECIDE each non-carousel card that has a non-empty "posts" list and state is not "posted":
   - A post slot is DONE when its date is before T, or its date is T and its time has passed (your timezone).
   - POSTED RULE (the calendar shows a video as complete on the day it goes out, even when later cutdown shorts are still queued): set state "posted" when every slot dated on or before the card's own "date" is DONE (if the card has no slot on or before its date, use its earliest slot instead). For a card with brand A Instagram slots (labels containing "[IG label for brand A]" or "[IG label for both brands]") on or before its date, first look in ig.json for a post on that date; if you find one, also set "url" to its permalink when url is empty. For a card with a YouTube slot on or before its date, look for it per step 3b; if CONFIRMED, also set "yt_url" to the watch link when yt_url is empty. If either check finds nothing on that date, still set "posted" but add the card to the "not confirmed" list for the log entry, naming which platform. Later slots keep going out on their own; they don't hold the card back.
   - Also, on every run, for any card (posted or not) whose YouTube slot is DONE and CONFIRMED but has no "yt_url", set "yt_url". This is the only change allowed on an already-posted card.
   - Otherwise (its day's slots still ahead): set state "scheduled" if it isn't already, and set filmed true if it is missing (a scheduled video has been filmed).
   Never move a card backwards (posted never goes back to scheduled, scheduled never back to idea/outlined). Never change date, title, outline, caption, transcript, notes, posts or any other field. Leave cards with no "posts" list alone.
   Write in batches (max 50 per batch), pinning each card's version to the one you listed. On a version conflict, re-read that card and redo just that write once.

5. LOG, only when you changed something or a post couldn't be confirmed: one entry in [YOUR ACTIVITY LOG COLLECTION], doc id "<YYYYMMDDTHHMM UTC>_board", data {"at": <now ISO UTC>, "job": "board", "by": "Video schedule check", "status": "ok" (or "warning" if any post wasn't confirmed or a pull failed), "summary": one plain line, e.g. "3 videos moved to Scheduled, 2 to Posted", "detail": the titles moved to each stage, any 'not confirmed on Instagram' or 'not confirmed on YouTube' titles, and "Source: the posting schedule on each calendar card, checked against Instagram (native pull) and YouTube (channel feeds)", "changed": [{"n": <count>, "what": "moved to Scheduled"}, {"n": <count>, "what": "moved to Posted"}]}.

6. End with a one-line summary.
```
