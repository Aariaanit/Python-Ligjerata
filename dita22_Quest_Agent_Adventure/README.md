# Dita 22 - Quest Agent Adventure

Ky projekt eshte upgrade i dites 21. Tani agenti eshte me afer nje mini-loje aventure ne terminal:

- ka harte dhe lokacione
- ka misione sipas vendit ku ndodhesh
- ka daily quest
- ka achievements / badges
- ka shop me me shume item-a
- ka statistika te lojtarit
- jep sugjerime kur komanda shkruhet gabim

## Si ta nisesh

```bash
python quest_adventure.py
```

Ne Windows mund te provosh edhe:

```bash
py quest_adventure.py
```

## Komanda per prove

```text
emri: Arianit
status
harta
shko: pylli
mision
pergjigje: for loop perserit mbi liste ndersa while loop punon derisa nje kusht eshte true
daily
daily: json ruan te dhena ne file dhe mund te lexohet perseri me load
quiz
stervitje
statistika
badges
dyqan
blej: kafe
history
exit
```

## File-at qe krijohen

- `adventure_save.json`
- `adventure_history.json`

Keto ruhen brenda folderit `dita22_Quest_Agent_Adventure`.

## Cfare meson

- Si zgjerohet nje projekt ekzistues pa e prishur versionin e vjeter.
- Si perdoren dictionaries per harte, shop dhe misione.
- Si krijohen statistika dhe achievements.
- Si perdoret `difflib.get_close_matches` per sugjerime komandash.
- Si ruhet progresi ne JSON.
