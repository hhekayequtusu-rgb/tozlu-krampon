# Football quiz engine (@questadium)
`python3 quiz.py part5.json still 3,6,11` draws stills, `python3 quiz.py part5.json out.mp4` the silent video (53.53 s, 1606 frames).
Add the sound of an earlier part: `ffmpeg -i out.mp4 -i part4.mp4 -map 0:v -map 1:a -c copy final.mp4`; every part keeps the same timing. The sound is not stored here.
Fonts: Anton.ttf and Inter.ttf (google/fonts, OFL) in `fonts/`. Flags: circle-flags (MIT).
Levels: 1 easy (4 options), 2 true/false, 3 hard (4), 4 odd one out (4), 5 career path (6-7 clubs). Every answer needs two good sources.
Used answers: part 4 Brazil, FALSE (Messi/Ronaldo UCL goals), PSG 2026, Ronaldinho, Mascherano; part 5 Real Madrid, TRUE (Zlatan), James, Henry, Seedorf. Parts 1-3 not seen yet, only Salah is known (part 2).
