# Detyre - Dita 21: Quest Agent

Qellimi i kesaj detyre eshte te kuptosh si punon nje agent i thjeshte me intent, tools, ruajtje ne JSON dhe workflow me misione.

## Pjesa 1 - Provo Agentin

Nise programin:

```bash
python quest_agent.py
```

Pastaj provo keto komanda:

```text
emri: emri yt
status
mision
pergjigje: funksioni ne Python merr parametra dhe kthen rezultat
quiz
inventar
dyqan
pushim
history
exit
```

Shiko cfare ndryshon ne file-at:

- `quest_save.json`
- `quest_history.json`

## Pjesa 2 - Pyetje

Pergjigju shkurt:

1. Cfare ben funksioni `detect_intent`?
2. Pse perdoret file-i `quest_save.json`?
3. Cili eshte dallimi mes `intent` dhe `tool_used`?
4. Cfare ndodh kur perfundon nje mision?
5. Pse perdoret `json.dump` ne kete projekt?

## Pjesa 3 - Ndrysho Kodin

Shto nje mision te ri te lista `Sfidat`.

Misioni duhet te kete:

```python
{
    "id": "debug_challenge",
    "title": "Sfida e Debug-ut",
    "topic": "Debugging",
    "task": "Shpjego si e gjen nje gabim ne kod.",
    "reward_xp": 50,
    "reward_coins": 15,
    "item": "debug_lens",
}
```

Pastaj nise programin dhe provo komanden:

```text
mision
```

## Pjesa 4 - Shto Nje Komande Te Re

Shto komanden:

```text
statistika
```

Kur perdoruesi shkruan `statistika`, agenti duhet te shfaqe:

- sa misione jane perfunduar
- sa item-a ka ne inventar
- sa komanda jane ruajtur ne histori

Ndihme:

1. Shto intent-in ne `detect_intent`.
2. Krijo nje funksion `statistics_tool`.
3. Thirre ate funksion ne `agent_response`.
4. Shto komanden te `help_tool`.

## Pjesa 5 - Bonus

Shto nje item te ri ne dyqan:

```text
usb: 20 coins, shton item-in usb_drive ne inventar
```

Komanda duhet te jete:

```text
blej: usb
```

## Rezultati Final

Ne fund, programi duhet te kete:

- te pakten 1 mision te ri
- komanden `statistika`
- opsionalisht item-in `usb` ne dyqan
- ruajtje te sakte ne `quest_save.json`
- histori te sakte ne `quest_history.json`
