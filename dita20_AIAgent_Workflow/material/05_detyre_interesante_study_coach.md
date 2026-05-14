# 05 - Detyre Interesante: Study Coach Agent

## Qellimi

Ne kete detyre, nxenesit do ta zgjerojne `Workflow Agent` dhe do ta kthejne ne nje `Study Coach Agent`.

Ky agent nuk duhet vetem te ruaje shenime, por duhet ta ndihmoje nxenesin te organizoje mesimin.

## Ideja

Nxenesi mund te shkruaje:

`krijo plan mesimi: Python functions`

Agjenti duhet te ktheje nje plan te shkurter mesimi.

Shembull rezultati:

```text
Plani per: Python functions
1. Lexo teorine per funksionet.
2. Shkruaj 3 funksione te thjeshta.
3. Provo funksione me parametra.
4. Krijo nje mini-projekt.
5. Ruaj cfare mesove ne notes.json.
```

## Kerkesa 1

Shto nje intent te ri:

`study_plan`

Ky intent duhet te aktivizohet kur user shkruan:

`krijo plan mesimi: ...`

## Kerkesa 2

Shto nje tool te ri:

`study_plan_tool(topic)`

Ky tool duhet te pranoje nje teme dhe te ktheje 5 hapa mesimi.

Shembuj temash:

- `Python functions`
- `AI Agents`
- `JSON files`
- `loops`
- `classes and objects`

## Kerkesa 3

Kur krijohet plani, agjenti duhet ta ruaje edhe ne `notes.json`.

Shembull i shenimit qe ruhet:

```text
Plan mesimi per Python functions u krijua.
```

## Kerkesa 4

Shto nje komande tjeter:

`kontrollo progresin`

Kur user e shkruan kete komande, agjenti duhet te shikoje sa shenime ka ne `notes.json` dhe te ktheje nje mesazh.

Shembull:

```text
Ke 4 shenime te ruajtura. Po ecen mire, vazhdo me ushtrime praktike.
```

Nese nuk ka shenime:

```text
Nuk ke ende shenime. Fillo duke krijuar nje plan mesimi.
```

## Kerkesa 5

Shto komandat e reja te `help`.

Te shfaqen edhe keto:

```text
- krijo plan mesimi: Python functions
- kontrollo progresin
```

## Bonus

Shto nje nivel motivimi sipas numrit te shenimeve:

- 0 shenime: `Fillo me nje hap te vogel.`
- 1-3 shenime: `Ke filluar mire.`
- 4-6 shenime: `Po nderton rutine te mire.`
- 7+ shenime: `Shume mire, je duke punuar seriozisht.`

## Pyetje per diskutim

- Pse ky version eshte me afer nje agenti real?
- Cili eshte dallimi mes `planner_tool` dhe `study_plan_tool`?
- Pse eshte mire qe plani te ruhet ne `notes.json`?
- Cfare tool-i tjeter do te shtonit per nje nxenes?

## Sfide ekstra

Krijo nje komande:

`fshij shenimet`

Kjo komande duhet te pastroje `notes.json`.

Kujdes: para se ta ekzekutosh, agjenti duhet te pyese perdoruesin:

```text
A je i sigurt? po/jo
```

Vetem nese perdoruesi shkruan `po`, shenimet duhet te fshihen.
