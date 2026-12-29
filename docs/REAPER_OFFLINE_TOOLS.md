# REAPER – helyi mérési eszközök

A parancsokat a repository gyökeréből futtasd Python 3.9 vagy újabb verzióval.
Csak a standard könyvtár szükséges. A bemeneteket és az eredményeket tartsd
külön, privát mappában. A projektek tartalmazhatnak fájlútvonalat, MIDI-adatot
és mentett bővítményállapotot. Az eszközök nem indítják el a REAPER-t.

## A korábbi CPU-próba előkészítése

```sh
python3 scripts/reaper_fixtures.py ../private/SAWSTAR-CPU-Matrix.RPP ../private/fixtures
```

A 2026. november 2-i páros sablon szükséges. Az első sáv Premium Candidate,
a második Premium Preview. Mindkét sáv egy SAWSTAR VST3-at, egy aktív
cutoff-burkolót (8:8) és a 48–63 közötti 16 beágyazott MIDI-hangot használja.
A sablon a helyi archívumban van, a megfelelő plugineket külön kell biztosítani. Csak megbízható
sablonnal dolgozz. Az eszköz az ismert szerkezetet kezeli, általános RPP
szerkesztésére nem alkalmas.

Új, még nem létező célkönyvtárba 20 beállításpár és egy relatív fájlneveket,
SHA-256 értékeket és szükséges pufferméretet tartalmazó FIXTURES.json kerül.
A négy szűrőmódhoz 16 hanggal 128 statikus, 64 statikus és 64 automatizált,
1 és 8 hanggal 128 automatizált eset készül. A számok mintában értendők.
A puffert a hostban kell beállítani. Ellenőrizd a sávokat és a ténylegesen
betöltött binárisokat. Ez külön próba a [sűrű ARP-terheléstől](NATIVE_REAPER_CPU_ACCEPTANCE.md#r3-terhelési-próba).

## CPU-ablak és megfigyelések

```sh
python3 scripts/reaper_qa.py append ../private/log.json ../private/window.json ../private/next.json
python3 scripts/reaper_qa.py report ../private/next.json
python3 scripts/reaper_qa.py report ../private/native.json
```

Új sorozathoz a log.json tartalma lehet `{}`. A window.json szintetikus mintája

```json
{"id":"test-01","role":"reference","readings":[[10,7.2,1.3,0.12,0,0,5.1]]}
```

A hét mező sorrendje az eltelt másodperc, CPU %, RT CPU %, megtartott RT
blokkidő ms-ban, RT és média xrun számláló, majd összes FX %. Egyedi ablakazonosítót
és szigorúan növekvő időt használj. Az append új fájlba másol, a meglévő
összesítéseket nem számítja újra. A report a raw_windows mért tartományait
és a korábbi natív QA measurements rekordjait írja a szabványos kimenetre.
A mintákból nem következik folyamatos maximum vagy p99.

## Hangfájlok összevetése

```sh
python3 scripts/reaper_qa.py audio ../private/reference.wav ../private/candidate.wav
python3 -B tests/reaper_qa_test.py
```

A sorrendben első fájl a referencia. Azonos mintavétel, csatornaszám és
hossz szükséges, időbeli igazítás nélkül. A bemenet tömörítetlen, 24 bites
PCM WAV. A fájloknak el kell férniük a memóriában. A jelentés a PCM-adat
hashét, a csúcsot, az RMS-t, a végértéket elérő minták számát és a különbség
RMS-ét adja meg. A dBFS mezőben a null érték nulla amplitúdót jelent.
Egyetlen jelentés sem igazol önmagában natív vagy zenei elfogadást.

## Fejlesztési napló – 2026-12-29

A mérési segédprogramok útvonalai most argumentumok. A korábbi mérési sorok
és helyi projektfájlok a privát archívumban maradnak. A 40 generált projekt
hashértéke helyben egyezett az eredeti FIXTURES.json adataival. A két régi
JSON-formátum beolvasása és a szintetikus próbák sikerültek. Ez fájlszintű
ellenőrzés. Új hangminőségi vagy teljesítménymérés nem történt.
