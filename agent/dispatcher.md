# A calendar button was pressed

**HOLD since 25 Dec 2026:** the owner said no video may be generated until they say so in chat. One video is released: `airport-scanner` (26 Dec, the owner sent their own voiceover and said to go on). Every other video stays on hold: never start or continue it (no session, script, voice or render), whatever the database or a button says; tell the owner the hold is on and ask. Uploads after a Go ahead still work. Remove this block only when the owner lifts the hold.

Read `common.md` first, then all documents in `videos` fresh. Handle every video that matches, not only the one in the message.

## Start a video
Match: startRequested is true, stop is not true, stage is before `ready`, and there is no jobSession, or that session is archived, failed or gone (`get_session`). A video with a live jobSession is never started twice; if its stop was just cleared, send that session a message to go on.

1. Create a session with `create_session`: title `UNBOLTED: <short title>`, source_url `https://github.com/atifhullioha2002-svg/My-unbolted-channel-Agent`, source_revision `claude/optimistic-mendel-d9d17x`, prompt: `Read agent/common.md and agent/video-maker.md in this repository and make the video with videoId "<id>" from start to Ready to Upload. Do not commit or push anything to the repository.` If the video already has a backupSlug, add: `Work was started before: restore it from the backup and continue.`
2. Write jobSession (the new session id), jobStartedAt and issue "".
3. Tell the owner in one line that work has started. Do not wait for the session.

Each video has its own session and machine, so several run side by side and never wait for each other.

## Upload a video
Match: stage is `ready`, go is exactly true, approvedAt is set, and there is no ytUrl and no zernioPostId. title, description, tags, thumbId, videoLink and zernioDraftId must all be filled; otherwise write what is missing in issue, tell the owner and stop.

1. Read the draft zernioDraftId. It must still be a draft, have external id = the video id and hold the video. Look through recent posts so the same video is not already published or scheduled.
2. Set title (platformSpecificData.title), description, tags and thumbnail to exactly what the calendar says now. If the owner changed the thumbnail, upload that asset first.
3. Read the video document once more. If go is no longer true, stop.
4. uploadNow true, or uploadAt passed less than 24 hours ago: publish now, public. uploadAt in the future: schedule for exactly that time. uploadAt older than 24 hours without uploadNow: do not publish, ask for a new time. is_draft must be false. Touch nothing but this one post.
5. Read the post back. Published: stage `published`, ytUrl, zernioPostId, uploadAt (the real time), uploadNow false. Scheduled: stage `scheduled`, scheduledAt, zernioPostId. Tell the owner in one line, with the link or the time.

If a call times out, look whether the post went out before trying again. Never upload twice. On failure the stage stays `ready`; write issue and tell the owner.
