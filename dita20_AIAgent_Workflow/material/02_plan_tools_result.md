# 02 - Plan, Tools, Result

## Struktura kryesore

Per kete ore perdorim kete ide:

`Input -> Intent -> Plan -> Tool -> Result -> JSON`

## Input

Input eshte ajo qe shkruan perdoruesi.

Shembull:

`llogarit 25 * 4`

## Intent

Intent tregon qellimin e perdoruesit.

Shembuj:

- `math`
- `plan`
- `add_task`
- `check_text`
- `show_tasks`

## Plan

Plan eshte lista e hapave qe agenti do te ndjeke.

Shembull per matematike:

1. Nxirr shprehjen matematike
2. Verifiko karakteret
3. Llogarit rezultatin

## Tool

Tool eshte funksioni qe e ben punen konkrete.

Shembuj:

- `calculator_tool`
- `planner_tool`
- `add_note_tool`
- `show_notes_tool`
- `text_checker_tool`

## Result

Result eshte pergjigjja finale qe i shfaqet perdoruesit.

## JSON

Ne kete shembull perdorim dy file JSON:

- `history.json`
- `notes.json`

`history.json` ruan kerkesat qe jane bere, ne menyre qe me vone te mund te shohim cfare ka ndodhur.

`notes.json` ruan shenimet ose detyrat qe i shton perdoruesi.

Kjo e ben agentin me te kuptueshem dhe me te lehte per debugging.

Pa JSON, te dhenat ruhen vetem ne memorie dhe humbin kur programi mbyllet.

Me JSON, te dhenat mbesin edhe pas mbylljes se programit.
