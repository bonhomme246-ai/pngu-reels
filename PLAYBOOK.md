# Playbook: weekly Instagram loop for @projectnevergiveup

Owner: Mohit (founder, Project Never Give Up). Read this first in any session that makes or posts a Reel.

## Hard rules
- Post only to the Instagram account **Never Give Up** (username `projectnevergiveup`, Instagram account id `17841404702324103`). The same login can also see G.M. Goel Steel Impex, The Fashionergy and Ritu Goel. Never post to those.
- Mohit approves the story ideas each week. Do not render or schedule a story he has not approved.
- Plain British English in messages to Mohit, no em dashes, no jargon.
- Every Reel ends with the line "Never give up." (Mohit, 13 Dec 2026; it replaced "Never give up on you."). A short closing line before it is fine. No copyrighted music: the audio is the Kokoro voice plus a quiet generated drone.
- Instagram Stories sharing and the AI label cannot be automated: remind Mohit at post time. Turn on the AI label (synthetic voice).
- This repository is public. Nothing private goes in it.

## Cadence
3 Reels a week, Mon, Wed, Fri at 9:00 PM IST. Sunday morning: audit last week and propose next week's three ideas.

## Sunday kickoff (scheduled task)
1. Read last week's results.
   - Preferred: Metricool connector. Brand id `8640416`. Reel metrics: IGRE02 (date and time), IGRE06 (url), IGRE11 (reach), IGRE23 (views), IGRE12 (saves), IGRE21 (shares), IGRE24 (average watch time), IGRE27 (retention), IGRE30 (skip rate), IGRE10 (likes), IGRE07 (comments). Account level: IGEV01 (followers), IGEV43 (followers gained), IGEV44 (followers lost). Use `getAnalyticsDataByMetrics` with `from`/`to` in ISO 8601 with +05:30.
   - Fallback: Zapier raw Graph API read (see Posting). It only returns followers_count, like_count, comments_count, permalink, timestamp. Reach, saves, shares and watch time return error #10 there. If Metricool returns empty rows, ask Mohit for his Insights screenshots.
2. Judge each Reel by: skip rate (lower is better), retention, shares and saves, followers gained. Say plainly what to repeat, change or drop.
3. Propose 4 ideas for the coming week: 3 story ideas for Mon, Wed and Fri, plus 1 Risha story (see "Risha story" below) for a fourth slot, default Sunday 9:00 PM IST (propose a different day if the data suggests one). Each: working title, the metaphor in two lines, the closing line, and why it fits what worked. Backlog of ideas not yet made is at the end of this file.
3b. Pacing check. Mohit felt the first three story Reels (Wrong Wall, Lantern, Stones) were a bit slow in voice and picture. Do not change pacing until their results are in. Then compare skip rate, average watch time and retention. If skip rate is above 70% or average watch time is under about 5 s, propose the faster format below for the next ones and say so in the report. If the numbers are good, keep the pace and tell Mohit his feel and the data disagree.
4. Send the report and ideas to Mohit with SendUserMessage and wait for his approval (he replies in the session).
5. Log the numbers in the project doc `claude/instagram-weekly-log.md` (read it, add this week's row, write the full file back).

## After approval: build, upload, schedule
1. Add this repository to the session with `add_repo` (owner `bonhomme246-ai`, repo `pngu-reels`, access push), clone it, run `./setup.sh` (installs fonts and Three.js, Kokoro voice, Playwright Chromium; about 3 minutes).
2. Faster-format stories (from 14 Dec 2026) use `kit3d.py` (shared renderer, lights, poses, typewriter text, counter, and `makeFig` so a scene can hold several figures) and `story2.py` (narration plan and render). Copy one of `car.py`, `highlight.py`, `reunion.py`, `typingstory.py`: each defines a script list `S` and a scene with `setT(t)`. Commands (from `/home/claude/png-v3`): `python3 story2.py <story> plan`, `python3 story2.py <story> test <seconds...>`, `python3 story2.py <story> full <out.mp4> [reuse]`. Never name a story file after a Python module (for example `typing.py` breaks imports). Older 30 to 45 s stories: copy `pipeline/png-v3/lantern.py` (script and narration plan) and `lantern3d_page.py` (3D scene) to new names, or `stones.py` and `stones3d_page.py` for a daylight story. Each story has: a script list `S` (text, highlighted words, speed, pause), a 3D scene, a timeline function `setT(t)`, and a pose set for the character. The character rig is shared (imported from `ww3d_page.py`).
3. Commands (from `/home/claude/png-v3`): `python3 <story>.py plan` (makes the narration and timings), `python3 <story>.py test <seconds...>` (test frames in `/tmp/<story>/test`), `python3 <story>.py full <out.mp4>` (renders; about 0.35 to 0.55 seconds a frame, so 7 to 10 minutes). If the render finished but the audio mix failed, add `reuse` as the last argument to skip re-rendering.
4. Check the frames across every scene (and the length and loudness: about -16 LUFS) before delivering. Text must not collide with the picture; the character must stay in frame.
5. Save the Reel to `reels/<date>_<slug>/` as `reel.mp4`, `cover.jpg` (a frame where the full text is typed), `caption.txt` (caption, hashtags, post details). Commit and push to `main`.
6. Send Mohit the video, cover and caption (SendUserFile) and say when it will post.
7. Schedule a one-off task for the slot (see below).

## Posting (Zapier)
- Zapier app "Instagram for Business", connection id `026f972c-798c-81a2-a006-99100049c7a9`.
- Publish: `execute_zapier_write_action`, selected_api `InstagramBusinessCLIAPI`, action `publish_video`, tool_name `instagram_for_business_publish_video`, params `instagramPageId` = `17841404702324103`, `video` = the raw GitHub address `https://raw.githubusercontent.com/bonhomme246-ai/pngu-reels/main/reels/<date>_<slug>/reel.mp4`, `caption` = the caption text. Instagram has been tested and accepts this address.
- Read recent posts: `execute_zapier_read_action`, action `_zap_raw_request`, tool_name `instagram_for_business_make_api_get_request`, params `method` GET, `fail_on_errors` "false", `url` `https://graph.facebook.com/v21.0/17841404702324103/media?fields=id,timestamp,media_product_type,permalink,like_count,comments_count&limit=5`. Put the fields in the url itself: a separate `querystring` param is ignored. Followers: same action, url `https://graph.facebook.com/v21.0/17841404702324103?fields=username,followers_count,media_count`.
- Always run a duplicate guard (a Reel in the last 6 hours means do not post) and post once only.

## Scheduling the post
Use `create_trigger` with `run_once_at` in IST, for example `2026-12-09T21:00:00[Asia/Calcutta]`. Copy the prompt of the latest "Post ... Reel" task (the Typing... task of 20 Dec is the current template) and change the Reel name, slot, video address, caption and the log row. Notify Mohit by push. Every post task prompt must include:
- Zapier wait: the Zapier server can still be connecting when a run starts (this is why the 16 Dec Highlight Reel did not post). If ToolSearch does not return the Zapier tools, `sleep 30` and search again (query "zapier instagram"), up to 4 more tries, before giving up.
- "Video is still processing" error: wait about 3 minutes and re-check the media list before the one allowed retry. Never post twice.
- Log step: every run, whatever happened, update that Reel's row in the "## Posts" table of the project doc `claude/instagram-weekly-log.md` (project_read, then project_write with edits): status (posted, not posted with reason, already posted), permalink, followers after, short note. This table is the permanent record, so Mohit can delete run chats once read.

## Visual identity
Paper and terracotta palette: background `#F4EDE0`, text `#2A211A`, accent `#B5532A`, muted `#6B5B4B`, terracotta `#CC8E66`, sun `#F28A2E`. Fonts: Fraunces Bold (headlines, italic for highlighted words), Lato (small text). One recurring character: a round-headed figure with an amber scarf. Stories are faceless animated metaphors, 30 to 45 seconds, with a counter in the corner that ties to the metaphor (YEAR, STEP, STONES).

## Reels made so far
- 2026-12-07 The Wrong Wall (changing direction is not giving up). Posted Mon 7 Dec, 9 PM IST.
- 2026-12-09 The Lantern (you only need the next step). Scheduled Wed 9 Dec.
- 2026-12-11 The Stones (strong does not mean carrying everything). Posted Fri 11 Dec.
- Week 1 results: Wrong Wall best (57% skip, 7.1 s watch); Lantern 72%; Stones 86%. So the faster format is now the default.
- 2026-12-14 The Car Outside the House (losing a job is not losing you). Faster format, 22 s.
- 2026-12-16 The Highlight Reel (comparing your worst day to their best photo). 23 s.
- 2026-12-18 So, What Are You Doing Now? (starting over is still a plan). 21 s.
- 2026-12-20 Typing... (Risha story: say it first). 21 s.

## Risha story (one a week, in addition to the three Reels)
- Same format as every story Reel: faceless, round-headed character with the amber scarf, ends "Never give up on you."
- The story comes first. Example: the character sits alone at 2 AM by a lit window and someone just listens. Risha appears only in the last few seconds, as a place to start talking, never as an advert and never as a therapist.
- Keep Risha out of the opening seconds.
- From the week of 21 Dec 2026 (Mohit, 13 Dec): the Reel itself must give a reason to talk to Risha, not only the caption. After the story and before "Never give up.", add one short line said in the voice AND shown on screen, tied to the story, saying why Risha helps (for example: "Not ready to say it to a friend yet? Risha listens first, any time, without judging."). Show the name Risha and "Link in bio" on screen. Keep it calm and honest: no hard sell, no "download now", no promises of results.
- Also keep the caption pitch ("If tonight is a heavy one, Risha is free to talk to. Link in bio.") and the pinned comment.
- The first Risha Reel (Typing..., 20 Dec) has only a small on-screen line; it stays as it is.
- Risha is an AI friend who listens first. Free to try. Not a therapist. Never promise treatment or outcomes.
- Track it separately in the weekly log: reach, skip rate, profile visits and Risha clicks if available.

## Angle (agreed with Mohit 13 Dec 2026): "The part nobody posts"
- One real, unglamorous moment people anywhere have lived (no exams, races or one country), with a twist that changes how you see it.
- The first line is the hook: the moment itself, said in under 2 seconds.
- Mohit rejected classic motivation metaphors as generic (seeds, marathons, doors, kites, lanterns). Do not propose them.

## Faster format (default from 14 Dec 2026)
- Length 20 to 26 seconds, down from 34 to 41.
- Hook in the first 2 seconds: the first line is the tension, not the setup.
- Narration faster: Kokoro speed about 1.15 to 1.2 and shorter pauses between lines (about 0.25 s, down from about 0.5 s).
- 6 to 8 scenes, not 10. Cut the lines that only restate.
- A visual change at least every 2 to 3 seconds (camera move, pose change or new element).
- Keep the closing line and keep the AI label.

## Idea backlog (not yet made)
- Old metaphor ideas (Compass, Seed, Bridge, Marathon wall, Window at 2 AM) were judged too generic by Mohit on 13 Dec. Do not reuse. The Rope is dropped (rope imagery can read badly to someone in a dark place).
- New ideas should follow the "part nobody posts" angle above.
