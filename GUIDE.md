# Tozlu Krampon: how to make a daily Short

Channel: true stories of old footballers. Turkish narration, always voiced. Vertical 1080x1920, 30 fps, 30-55 s.
Look: the four inks in kit.py (green, cream, amber, leather brown), League Gothic + Jost, paper texture. Never other colours or fonts.

## Set up
`bash setup.sh` (about 4 GB of downloads, several minutes). `python3 short.py 1,5,12` must then write stills.png.

## Steps
1. Read `episodes.md`. Take the first name in "Next" that is not in "Done" (or a stronger one, if the numbers of earlier Shorts point to it).
   On Sundays (Asia/Baku) take the first name not in "Done" from the list "Sundays: legends of Turkish football" instead.
   The user's rule (2026-12-24): FAMOUS retired players whom an ordinary viewer in Türkiye or Azerbaijan knows by name. Tell their LIFE, not statistics: childhood, poverty, a loss, a fall, a comeback, one decision that changed everything. If a lesser-known player must be used, a name everybody knows has to be in the title and in the first line.
   The famous name or the question about him is spoken and shown in the first 2 seconds, and stands in the title.
2. Research on the web. Every fact in the narration or on screen needs two good sources (FIFA, UEFA, federations, clubs, major news). Leave out anything disputed, private or defamatory. No invented quotes. Avoid suicide and graphic death.
3. Write 9-14 short spoken lines: a hook in the first 2 seconds, a turn, a payoff line. Past tense, simple Turkish.
   The first 15 seconds decide everything (user asked to fix them, 2026-12-29; for every Short from 2026-12-30 on). What the numbers of the first Shorts show:
   | Short | stayed past the first seconds (engaged_views / views) | still there at 15 s | where they left | views |
   |---|---|---|---|---|
   | Fontaine | 43% | 0.73 | slowly | 2,031 |
   | Ronaldo | 53% | 0.37 | 5-8 s "Roma, iki bin yılının nisanı", 11-13 s jump to Rio | 1,169 |
   | Maradona | 60% | 0.56 | 8-10 s "Buenos Aires'in yoksul bir mahallesi" | 1,070 |
   So there are two leaks: the first 2 seconds, and the moment the story stops to introduce a place, a date or a childhood.
   - Second 0: the very first frame is already the strongest picture of the story, in motion, large, with at most 4 words that contradict or shock ("ANNESİ YALAN SÖYLEDİ"). No empty background, no title card, no slow build-up, no lone name with a calm object.
   - The voice starts within 0.1 s. The first line lasts at most 2.5 s, holds the famous name and one thing that cannot be true or that hurts. No soft lead-in ("Biliyor musun", "Bugün").
   - Seconds 2.5-15: every line makes it worse, stranger or closer to the answer. NO scene-setting here: no city, year, neighbourhood, family background or "yıllar önce". If a place or date is needed, it is a small caption on a running scene. Background comes after 15 s, in one line, only if the story needs it.
   - The question raised in the first line stays open until the last third. Around 8-10 s add a second pull ("Ama asıl darbe sonra geldi", worded fresh for each story, and true).
   - The picture changes clearly every 1.5-2 s in the first 15 s.
   - Total length 35-45 s. Cut the weakest line rather than speaking faster.
   - Before rendering, write 3 different openings, put their first frames side by side as stills and take the strongest. Then read the first five lines alone: would a stranger who doesn't like football stay? If not, rewrite.
   - The hook must be true and the story must pay it off. No clickbait that the video doesn't answer.
   - Every day read these numbers for the Shorts that have them (Windsor get_data, account 254763: video, views, engaged_views, average_view_percentage; and elapsed_video_time_ratio, audience_watch_ratio with a filter on one video; they come about 2 days late). Keep a table in episodes.md. Aim: 65% past the first seconds, 0.75 at 15 s. When a line loses many viewers, note what kind of line it was and avoid it.
   From 2026-12-29 on, one line near the middle (about 40-60% of the running time) is a bold opinion that invites viewers to argue (user agreed, 2026-12-28; reason: 5,500 views, no comments from viewers and 3 subscribers). For example: "Bence Zidane, Messi'den büyüktü."
   - Spoken and shown large on screen, one sentence, at most about 9 words, 2-3 seconds. Replace a weaker line with it: the Short must not get longer, and the story stays whole.
   - It is clearly an opinion ("bence", "bizce"), about football and today's player: greatness, a decision, a comparison with another famous player. It must be one that a sensible fan could hold and another could reject. Never dress up a false fact as an opinion.
   - No insult to a player, club, country or fans, nothing on politics, religion, war, private life or guilt, no accusation about living people. On Turkish clubs compare players, never clubs. If today's story is about something grave, keep the opinion on football only.
   - The closing question picks the opinion up, so that answering is easy: "Zidane mi, Messi mi? Yorumlara yaz." This replaces a question on another subject. The description starts with the same question.
   - Different every day in subject and wording.
   - Note the opinion in the episode's row in episodes.md. After 7 Shorts (4 January 2027) compare comments and subscribers per 1,000 views with the 5 Shorts before, and tell the user honestly whether it helped.
   The last line, after the payoff, is a short question to the viewer (user's wish, 2026-12-24): spoken and shown, 2-3 seconds, at most about 10 words, in the spirit of "Sence en büyük forvet kimdi? Yorumlara yaz."
   - It grows out of today's story and is different every day. Easy to answer in one or two words, with more than one good answer; no insults to a player, club or country, no politics.
   - Give it its own picture (part of the 7-10 scenes), and end the video right after it, with no long outro: viewers leave during a slow ending.
   - Repeat the question as the first line of the video description.
   - Every Short from 2026-12-26 on: in the question scene also show the small line "Her gün 20:00'de yeni hikâye, ABONE OL" (user agreed, 2026-12-25; reason: 1,706 views brought almost no subscribers). Written only, not spoken, and it must not make the video longer. Draw it with `F.abone(c,t,t0)` from film.py, from about the start of the question, below everything else (baseline y up to 1620), with no overlap. Change the colours to suit the scene.
   - Right after the question, in the same scene, one more spoken line names tomorrow's player (user agreed, 2026-12-25): "Yarın Maradona, kaçırma." At most 5 words and 2 seconds; question and this line together at most 5 seconds. Also show the name on screen, away from the ABONE OL line. This is the only thing allowed after the question. Shorten the story, so that the Short doesn't get longer than before.
   - The name is a promise. Find it first: tomorrow's first name not in "Done" (when tomorrow is Sunday, from the Sunday list; the user's own order wins). Check quickly that two good sources carry a story about him, then write it in episodes.md under "Promised for tomorrow" with the date, replacing the old entry, in the same commit as "Done".
   - When you choose today's story, "Promised for tomorrow" with today's date comes before every other list. If one fact can't be confirmed, take another true story about the same player. Change the player only if nothing about him can be confirmed, and tell the user.
   - Later step, agreed with the user on 2026-12-25: when one Short gets 20 or more comments from viewers, tell the user that it is time to let viewers choose. From then on the ending asks "Kimi anlatalım? Yorumlara yaz" in place of tomorrow's name, and the most wanted player who fits the topic rule and passes the fact check is made. Until then keep naming tomorrow's player.
   - After a week compare subscribers gained per 1,000 views with the days before, and tell the user if it helps.
4. `mkdir -p sNNN/vo`; write `sNNN/script.json` like `ep1s/script.json`: id, shown text, spoken text (or null). In the spoken text write numbers as words and foreign names as a Turk would read them (Just Fontaine -> Jüst Fonten). Voice settings: `{"sid": 8, "speed": 1.0, "steps": 16}`, the channel's voice since 2026-12-25. Don't go back to sid 9 at 1.1: the user found it robotic (7 out of 10), and it rated near the bottom.
   - Write for the ear, so that it doesn't sound read out by a machine: short everyday sentences of different lengths, "ama", "peki", "işte", a question here and there, commas where a person breathes. One thought in a line. No lists of numbers and dates.
   - A line may have a 4th value, its own speed (0.94-1.06): slower for the sad or decisive line, faster in a rush. Use it on 2-4 lines, not on all.
   - Speech is about 8% longer than before: shorten the text, not the speed.
5. `python3 tts.py sNNN` keeps the best of 5 takes (clear, lively, natural). Also re-record lines whose `natural` is under 3.7, or reword them. Re-record any line whose cer is over 0.1: `python3 tts.py sNNN id 8`.
6. Copy `short.py` to `sNNN.py`, set EP to 'sNNN', give every line a gap in GAP, and DRAW NEW SCENES for this story, 7-10 of them, a visible change every 2-4 s. YouTube does not monetise videos that look made from one template, so new pictures, layouts and openings each time; reuse the drawing parts (boot, ball, shirt, net, lace, plate, tag, stamp, rays, Map, fig in film.py), not the scenes. Cue pictures to words with WD(line, word). Fill SFX with sfx().
   - Never draw a real face, club crest, federation or sponsor logo, or use photos or match footage. Players are shown from behind or by shirt number.
   - Keep text between y 200 and y 1620 and x 60 and x 1020.
7. `python3 sNNN.py 0.5,3,6,...` writes stills.png: look at it and fix overlaps, cut words and wrong letters (İ ı ğ ş ç).
8. Write a new score() for the story in `sNNN_audio.py` (start from short_audio.py; a new melody and mood, notes on the 0.3 s grid), then `SHORT=sNNN python3 sNNN_audio.py`.
9. `mkdir -p sNNN/v; SHORT=sNNN python3 render_short.py sNNN/v/short.mp4`
10. Check: ffprobe (1080x1920, under 60 s, has audio), a contact sheet, and `python3 check_voice.py mono48k.wav sNNN/timeline.json` (mean CER under 0.05).
11. Fix the facts, sound or picture before publishing. If it can't be made right, publish nothing and say so.

## Publishing
- Copy the mp4 to `videolar/NNN-slug-shorts.mp4` on the branch `videolar`, commit, push. Keep only the five newest mp4 files there. The file is then at https://hhekayequtusu-rgb.github.io/tozlu-krampon/videolar/NNN-slug-shorts.mp4 after the Pages build ends (check with the Actions runs of that commit).
- Title: at most 70 characters, a true hook, ends with #shorts. Description: 1-2 sentences, sources, then the line "Metin, ses, müzik ve çizimler yapay zekâ ile hazırlandı." and 3-4 hashtags.
- Afterwards add the episode to "Done" in episodes.md, and commit sNNN.py, sNNN_audio.py, sNNN/script.json, sNNN/timeline.json, sNNN/vo/lines.json to the branch `kit`.

## Traps
- kit's W and H come from KIT_W/KIT_H, which must be set before importing kit (short.py's first line does it).
- A crash inside render_short.py can hang; run it under `timeout 500`, and `python3 scan.py`-style test every frame if one fails.

## The user's standing wishes (2026-12-24)
- Everything stays free. No paid plan, no card, no trial that turns into a payment. If a free service stops, publish nothing through a paid one: tell the user and look for another free way.
- The user is tired of having to ask for ideas. When the numbers or the comments show something, close the daily message with ONE concrete suggestion and its reason, so that the user can agree or object. Nothing worth saying: no suggestion. Don't change the plan before the user agrees.
