# Nightly results

Written only by `.github/workflows/nightly.yml`. `latest.json` is the newest night (format in
`ci/nightly/README.md` on main), `SUMMARY.md` its readable summary, `history/` one file per night.
`link-missing.tsv` lists the names the rebuilt code refers to that nothing defines yet, most referred first.
`game/latest.json` is the last run that played the game; only such a run writes it.
`emission-forcers.json` is the emission-forcer audit and `odr-census.json` the one-definition census of the night
`latest.json` names; each is present only when `latest.json` names its SHA-256.
