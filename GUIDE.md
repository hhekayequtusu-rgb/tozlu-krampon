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
   From 2026-12-29 on, one line near the middle (from 2027-01-01 on at about 15-19 s) is a bold opinion that invites viewers to argue (user agreed, 2026-12-28; reason: 5,500 views, no comments from viewers and 3 subscribers). For example: "Bence Zidane, Messi'den büyüktü."
   - Spoken and shown large on screen, one sentence, at most about 9 words, 2-3 seconds. Replace a weaker line with it: the Short must not get longer, and the story stays whole.
   - It is clearly an opinion ("bence", "bizce"), about football and today's player: greatness, a decision, a comparison with another famous player. It must be one that a sensible fan could hold and another could reject. Never dress up a false fact as an opinion.
   - No insult to a player, club, country or fans, nothing on politics, religion, war, private life or guilt, no accusation about living people. On Turkish clubs compare players, never clubs. If today's story is about something grave, keep the opinion on football only.
   - USER'S CORRECTION, 2027-01-01, for every Short from 2027-01-02 on; it goes before the older lines about the opinion and about "Katılıyorsan". In Short 009 the opinion was "Bence Ronaldinho, Messi'den daha yetenekliydi" and then "Katılıyorsan abone ol". Most people don't agree with that, so they don't subscribe. Now it is a CHOICE in which today's player has a very large camp:
     "Pelé mi, Maradona mı? Pelé diyorsan abone ol, Maradona diyorsan yaz!" (at most 5 s together, at about 15-20 s, no "Bence" line before it).
     Today's player is always the side that subscribes. The rival is a real equal of the same kind and time that fans do compare him with (Pelé/Maradona, Ronaldo/Ronaldinho, Zidane/Ronaldinho); never Messi or Cristiano Ronaldo against a player whom most fans rank below them. Test before recording: would at least half of ordinary fans who watch a story about this player choose him? If not, take another rival. If there is no fair rival: "Pelé'yi seviyorsan abone ol!"
     On the screen both names large, and the button with `top='Pelé diyorsan'`. Note the pair in episodes.md. For Turkish legends compare players, never clubs.
   - SUBSCRIBE IN THE MIDDLE (user's wish, 2027-01-01, for every Short from today on; it replaces "abone ol" at the end, because only about a tenth of the viewers are still there at the end). Put the opinion at about 15-19 s (not before 15 s: the opening stays free of requests) and right after it the voice says: "Katılıyorsan abone ol, katılmıyorsan yaz!" At most 2.5 s, no pause before it, straight back into the story with a strong line. The wording may vary a little from day to day.
     The story's scene keeps MOVING behind it. `F.abone_orta(c,t,t0,press,t1)` from film.py slides a big button over the scene and presses it at the word "abone"; a click sound on the press. Nothing important under it (y 1330-1620). Move the day's caption out of the way.
     This is the only request to subscribe in the Short. The Short must not get longer: the end loses the same seconds.
   - The opinion and this request stand together in the middle. The question near the end is not about it (see THE ENDING); its own question may go on the second line of the description.
   - Different every day in subject and wording.
   - Note the opinion in the episode's row in episodes.md. After 7 Shorts (4 January 2027) compare comments and subscribers per 1,000 views with the 5 Shorts before, and tell the user honestly whether it helped.
   THE ENDING (user's decision, 2026-12-29, for every Short from 2026-12-30 on; it replaces the earlier endings that named tomorrow's player). The user disliked "Yarın Drogba, kaçırma" and wants the viewer to choose:
   - Order (the user left it to Claude, 2026-12-29): climax, then THE QUESTION, then the payoff line, which is the last thing spoken and loops into the first line. The question comes at about 80-88% of the running time, while the story's last answer is still open, so that people hear it and stay for the end.
   - Lead into it so that they know the end is still to come, in a few words ("Sonunu söylemeden önce:"). Then: "yarın kimi anlatalım? Yorumlara yaz." At most 3.5 seconds with the lead-in. No "abone ol" here any more (see SUBSCRIBE IN THE MIDDLE). Small changes of wording are fine, the meaning stays. Never "yarın X, kaçırma".
   - To make answering easy, the screen shows two well-known names as choices and a third empty card with "?" (for example RONALDINHO / BECKHAM / ?). The names are written, not spoken. Take the next two from the list that applies to tomorrow (for a Saturday Short: the Sunday list) that are not in "Done", and check quickly that two good sources carry a story about each. New picture for every Short: shirts, doors, lockers, cards, a tactics board and so on.
   - Below the names, small text on the screen only: "En çok istenen yarın burada". No button here; `F.secim` was used only in Short 008.
   - Say "en çok istenen yarın burada", not "yazdığın futbolcu": only one player can win, so nobody is promised his own.
   - Compare subscribers_gained per 1,000 views before (Shorts 001-007), in 008 (button at the end) and from 009 on (button in the middle). Also look at the retention at the second of the request: if many leave there, tell the user. Tell the user on 7 January whether it helped.
   - First line of the video description: the same question with both names, "Yarın kimi anlatalım: Ronaldinho mu, Beckham mı, başka biri mi? Yorumlara yaz." The evening task posts that line as a comment.
   - Write both names with tomorrow's date in episodes.md under "Offered for tomorrow", replacing the old entry, in the same commit as "Done".

   THE LOOP (user agreed, 2026-12-29, for every Short from 2026-12-30 on). A Short starts again by itself; the join must not be felt, so that people watch a second time.
   - Write the first line and the payoff as a pair: the payoff brings back the words or the object of the first line with a new meaning, so that the opening reads differently the second time (first line "Annesi hep aynı yalanı söylerdi", payoff "O yalanı bir ömür unutmadı").
   - The payoff line is the last thing spoken (2-3.5 s). While it is spoken the picture is already moving back to the opening: same background colour, the camera or an object returns to where second 0 begins, and the last frame matches the first frame closely (put both side by side and look).
   - No fade to black, no logo, no held end card. The video ends within 0.2 s after the last word; the first word comes within 0.1 s of the start.
   - Music without a final chord: the last bar leads into the first bar, same key and tempo, no reverb tail cut off. Join the end to the start once (last 3 s + first 3 s) and check picture and level at the join.
   - Never cut the story off or hide the ending to force a second view.
   - Retention so far shows that many leave when the closing question begins (Maradona: 0.37 before it, 0.10 at the end), which is why the question now stands before the payoff. Compare the share of viewers just before the question, just after it and at the last second with the earlier Shorts, and tell the user whether the new order holds more of them. Watch average_view_percentage: the loop works if it rises.

   CHOOSING TODAY'S STORY from 2026-12-31 on. First read the viewers' comments under yesterday's Short and the replies under the channel's question there (Zapier read commentThreads, part snippet,replies; Windsor shows top-level comments only). Count each viewer once. Leave out the channel itself and the user's own second channel (UCYkpffDHGV7n6zZR0gYpaZA).
   - The most wanted footballer wins, if he fits the topic rule (famous, retired, no political or court story) and passes the fact check. This comes before the numbered lists, and before the Sunday list if it is a Sunday.
   - A vote for a player who is already in "Done" counts in full: tell a DIFFERENT true story about him, with a new hook, new scenes and no repeated facts. Keep out of drugs, court cases, war and politics.
   - One vote is enough. With a tie take the one with the stronger story. The names that did not win go to "Viewer suggestions".
   - If the winner can't be done, take the next one. If nobody voted, take the first of the two offered names. Tell the user each day who was chosen and by how many votes; never claim votes that did not come.
   - Reply to those who asked for the winner that his story comes today at 20:00, only after the upload has succeeded.
   - In comments and replies write "akşam 8'de", never "20:00": YouTube turns 20:00 into a link to minute 20 of the video.
   - 30 December stays Roberto Baggio: he was named in the Drogba Short.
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

- For the loop copy the timing code at the top of s007.py (first word at 0, last word ends 0.06 s before END, END on the grid) and the `A.END=V.END+.7` line of s007_audio.py (no fade-out). Short words after a comma can be misplaced by WD(); use the pauses in lines.json for the payoff line.

## The user's standing wishes (2026-12-24)
- Everything stays free. No paid plan, no card, no trial that turns into a payment. If a free service stops, publish nothing through a paid one: tell the user and look for another free way.
- The user is tired of having to ask for ideas. When the numbers or the comments show something, close the daily message with ONE concrete suggestion and its reason, so that the user can agree or object. Nothing worth saying: no suggestion. Don't change the plan before the user agrees.
