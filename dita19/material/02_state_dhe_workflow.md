# 02 - State dhe Workflow

## State

`State` eshte gjendja aktuale e programit.

Ne projektin tone, state mund te jete:

- `history`
- `notes`

Keto ndryshojne me kalimin e kohes, varesisht nga komandat e user-it.

## Workflow i agentit

Rrjedha e punes mund te pershkruhet keshtu:

`User Input -> Detect Intent -> Choose Tool -> Update State -> Return Result`

## Pse ka rendesi kjo ndarje?

Kur kodi ndahet ne kete menyre:

- eshte me i lehte per t'u kuptuar
- eshte me i lehte per t'u testuar
- eshte me i lehte per t'u zgjeruar

## Shembull zgjerimi

Sot kemi:

- calculator tool
- word count tool
- time tool
- note tool

Neser mund te shtojme edhe:

- file reader tool
- weather tool
- task manager tool

Pa e prishur logjiken baze, ne thjesht shtojme intent-e dhe tools te reja.
