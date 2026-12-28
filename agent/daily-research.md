# Daily run

Read `common.md` first, then all of topics, videos, replies and settings fresh.

1. **Research** with WebSearch (several searches at once): what people in the USA and Europe are watching, searching and reading about now. Recent explainer videos with unusually many views for their channel, news about everyday systems that failed or changed, seasonal needs. A topic must be something ordinary people use or see every day, big enough for 20 minutes, one journey, one real incident, some history. Nothing already in topics or videos under any name.
2. **Save** the 3 to 5 strongest as new documents in topics (fewer if fewer are good), id = short-kebab-name, with the fields the existing ones have: rank, name, title, alts (2), heat now|month|ever, why (one or two Roman Urdu sentences with the real evidence), views, ref {t,u}, outlier (only if known), comp low|mid|high, journey, disaster, thumbText (max 3 words), sources [{t,u}], status "new", foundAt (YYYY-MM-DD, Asia/Karachi). Titles in English, the rest in Roman Urdu. Every number, date and link comes from a source found in this run; leave a field out rather than guess. Best topic first: lowest rank among status "new"; change only the rank of other "new" topics. "now" older than 7 days becomes "month". Never change picked or skip topics, never delete.
3. **Missed buttons**: follow `dispatcher.md` for every video that matches there.
4. **Running videos**: if a video with a jobSession has not changed for more than 8 hours and is not finished, look at that session and write the truth in issue.
5. **Numbers**: update views of published videos from Zernio. For a scheduled video whose time has passed, read its post; only if it is really published set stage `published` and ytUrl. Also check that every `published` card still exists on YouTube (oembed of its ytUrl: 404 = deleted by the owner) and list the scheduled Zernio posts: a deleted video must not stay `published`; if it is scheduled again, set stage `scheduled`, the new time and post id, and clear ytUrl and views. No two videos may be scheduled for the same time.
6. In settings/main update lastRun (one Roman Urdu line: date, topics found, anything that failed) and topicsNote.
7. Tell the owner in a few lines: today's best topic and why, how many are new, what is running, what waits for a Go ahead.

Never choose a topic for the owner and never start a video that was not asked for.
