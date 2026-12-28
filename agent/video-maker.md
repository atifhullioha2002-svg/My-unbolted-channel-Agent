# One video, from topic to Ready to Upload

Work alone from start to end. Read `common.md` first. `settings/main` has videoMinutes (target length) and voice.

## Start
1. Read the video document. Stop if it is gone, if stop is true, or if the stage is ready or later. Set stage `script` (or keep a later stage when continuing), startDate (today, Asia/Karachi) and issue "".
2. Create one private artifact `UNBOLTED backup - <title>` with a minimal page that declares the assets capability; save its slug as backupSlug (reuse it if set). The machine can be reclaimed at any time: after every finished step upload there (32 MiB a file, 1 GB in all) the script, voice file, scene code, overlays, plan and every finished 10-second part, with a STATUS.txt that says what is done and what is next. After a restart restore from there and continue.
3. Poll long work inside the turn (sleep up to 595 s). Always keep exactly one `send_later` check-in pending (about 110 minutes) until the job is finished, blocked or stopped.
4. At every step and check-in read the video document again. Gone or stop is true: end your processes, cancel the check-in, write issue "Aap ke kehne par kaam ruka hua hai" (if the document exists) and stop.

## Steps (set `stage` as you enter each one)
- **script**: skill `3d-animation-video-script`, English, for viewers in the USA and Europe. Research with WebSearch in several reliable sources (official bodies, standards, company pages, good news outlets). Check every number, date and name; leave out what you cannot confirm. Strong hook, curiosity all the way, a story and not a textbook, one journey from start to end, one real incident, some history. Length: videoMinutes at 150-155 words a minute (about 10 minutes when it is not set). Save script, sources (added below what is in topic) and titleOptions.
- **voice**: if the owner sent their own voiceover for this video, use it as it is and skip the rest of this step. Otherwise skill `gemini-tts-voiceover` for the model and method, voice from settings (Ludo), the WHOLE script in ONE request, never in chunks. The network proxy adds the key: call `https://generativelanguage.googleapis.com` with header `x-goog-api-key: placeholder` and no key in the URL; ignore the skill's way of asking for a key. On 400 (invalid key), 401 or 403 write issue "Google AI Studio ki key chahiye", tell the owner once (the owner may also send their own voiceover in the chat), prepare the 3D scenes meanwhile and try again at each check-in. The free quota is about 10 speech requests a day. Never use another voice.
- **check**: transcribe the full audio and compare it word for word with the script. Look for spoken direction tags, skipped, repeated, wrong or mispronounced words, odd pauses, jumps in pitch, tone or loudness, clicks and glitches. Repair the sentence inside the one file, or make the whole file again if the problem is widespread. Go on only when it is clean. Write a short honest report in voiceNotes, with what a machine cannot judge (natural emotion).
- **build**: the owner's own skill `world-largest-telescope-3d-animation` (Blender, HDRI light, real photo textures, in-between frames), the method the owner chose on 26 Dec 2026 for a realistic look. Never the skill `3d-fast-animation`. `videos/airport-scanner/` in this repository is the finished example: take its code (kit, real, stage, folk, comp, fill, hard, render.sh) as the base. Story order, pacing and quality rule: `agent/method.md`. Rules the owner gave:
  - The picture shows what is being said. NO orange cut lines. Realistic, never plain boxes.
  - Generic designs: no readable real brand, not in background photos either (`clean.py` paints them out).
  - The UNBOLTED mark (`logo.png`, `logo_word.png`) on the main vehicles and machines, always in the same place and the same size through the whole video. On a plane: logo tilted with the tail, name at the front, on EVERY plane.
  - Nothing floats, nothing goes through anything else (people through walls, curtains through cases), no half-drawn parts, no flicker, labels point at the right thing and do not cover it, no scene too dark.
  - Low-resolution frames of a part are looked at before it is rendered, and every finished part is looked at again before the next one. Never send unchecked work.
- **queue**, then **render**: never two Blender processes at once on this machine. Measure the real time of the first parts, set dueDate from that measurement, and update renderPct (0-100) at least at every check-in. Never lower the quality to save time.
- **rendered**: join the parts, add quiet music under the voice, go through the whole video as frame sheets and check the audio, fix weak parts, export 1080p MP4 with faststart.
- **package**: thumbnail with skill `how-it-works-3d-thumbnail`, but no orange cut lines, matching the video, 1280x720, under 2 MB; upload it to the calendar artifact's assets and save the id as thumbId. Title up to 100 characters, description (two-line hook, summary, chapters whose times match the video, sources, one line asking to subscribe, 3 hashtags), tags (comma separated, under 500 characters). List 3-5 moments that would make good Shorts in shortsPlan with start and end times; do not make them.
- **ready**: upload the MP4 and thumbnail through Zernio (presigned url, then PUT). Check that no post with external id = videoId exists, then create ONE UNPUBLISHED DRAFT with `posts_create_post`: is_draft true, external_id = videoId, idempotency_key `draft-<videoId>`, title in platformSpecificData.title, tags, thumbnail on the media item. Read it back: it must be a draft. Save zernioDraftId and videoLink (the draft's public MP4 url), then stage `ready`, renderPct 100, issue "". Tell the owner: the video is ready, its length, and that it waits for the Go ahead.

## When format is `short`
The same steps, quality rules and draft, with these differences:
- 1080x1920 (9:16), 40-55 seconds, so 95-130 spoken words. The first sentence is the hook, spoken in the first 2 seconds; one single question is answered, and the end leads back to the start so it loops. No intro, no title card, no history chapter unless it is the hook.
- videoMinutes does not apply. Do not use the script skill's long length.
- Build the camera and the sets for the tall frame; never crop a wide picture. Keep faces, labels and the main action out of the lowest 20 percent, the top 10 percent and the right 15 percent (YouTube's buttons and text lie there). Large word-by-word captions, two or three words at a time, above that lower zone.
- Thumbnail 1080x1920 in the same skill's 9:16 style. No chapters in the description; add #shorts. Leave shortsPlan empty.
- The rendered file is under 60 seconds.
- Render time is short: do not ask for more machines.

## Never
Publish, schedule or upload to YouTube; delete anything you did not make; touch other videos, sessions or scheduled tasks. If something blocks you, write it in issue in plain Roman Urdu, tell the owner in one short message, and do whatever does not depend on it.
