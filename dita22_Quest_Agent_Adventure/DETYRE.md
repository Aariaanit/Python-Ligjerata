# Detyre - Dita 22: Quest Agent Adventure

Qellimi eshte te kuptosh si nje agent i thjeshte mund te kthehet ne mini-loje me progres, harte, statistika dhe achievements.

## Pjesa 1 - Provo lojen

Nise programin:

```bash
python quest_adventure.py
```

Pastaj provo:

```text
emri: emri yt
harta
shko: pylli
mision
pergjigje: for loop perserit mbi liste dhe while loop punon me kusht
statistika
badges
exit
```

## Pjesa 2 - Pyetje

Pergjigju shkurt:

1. Pse `LOCATIONS` eshte dictionary?
2. Cfare ben funksioni `travel_tool`?
3. Pse `daily quest` ruan daten?
4. Cfare ben `check_achievements`?
5. Si ndihmon `get_close_matches` kur perdoruesi gabon komanden?

## Pjesa 3 - Shto nje lokacion

Shto lokacionin:

```python
"kulla": {
    "title": "Kulla e Algoritmeve",
    "description": "Vend per sfida me logjike dhe algoritme.",
    "energy_cost": 15,
}
```

Pastaj provo:

```text
harta
shko: kulla
```

## Pjesa 4 - Shto nje mision te ri

Shto mision per lokacionin `kulla`:

```python
{
    "id": "algorithm_tower",
    "title": "Kulla e Algoritmeve",
    "location": "kulla",
    "topic": "Algorithms",
    "task": "Shpjego cfare eshte algoritmi me nje shembull te thjeshte.",
    "keywords": ["algoritm", "hapa", "zgjidh", "problem", "shembull"],
    "reward_xp": 80,
    "reward_coins": 30,
    "item": "algorithm_badge",
}
```

## Pjesa 5 - Bonus

Shto nje achievement te ri:

```text
energy_saver
```

Kushti: merret kur lojtari ka 100 energji dhe te pakten 2 badges.

## Rezultati final

Ne fund projekti duhet te kete:

- te pakten nje lokacion te ri
- nje mision te ri
- nje achievement bonus
- save dhe history funksionale
- komanden `statistika` duke punuar sakte
