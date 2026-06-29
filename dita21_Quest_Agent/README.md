# Dita 21 - Quest Agent

Ky ushtrim vazhdon idene e diteve 18-20 me AI Agents, intents, tools, history dhe ruajtje ne JSON.

`quest_agent.py` eshte nje mini-loje mesimore me interface grafike moderne. Agjenti kupton komandat, nis misione, jep quiz, ruan progresin dhe perdor disa tools per status, inventar, dyqan, pushim dhe histori.

## Si ta nisesh

```bash
python quest_agent.py
```

Nese je ne Windows dhe komanda `python` nuk punon, provo:

```bash
py quest_agent.py
```

Per ta hapur versionin e vjeter ne terminal:

```bash
python quest_agent.py --cli
```

## Komanda per prove

```text
emri: Arianit
status
mision
pergjigje: funksioni ne Python merr parametra dhe kthen rezultat
quiz
quiz: json
inventar
dyqan
blej: kafe
pushim
history
exit
```

## Cfare meson

- Si perdoret `detect_intent` per te kuptuar kerkesen.
- Si ndahen tools nga logjika kryesore e agentit.
- Si ruhet progresi ne `quest_save.json`.
- Si ruhet historia ne `quest_history.json`.
- Si krijohet nje workflow me mision, pergjigje, reward dhe level up.
