# SAWSTAR — fejlesztési terv a következő nyilvános kiadásig

## MIDI – hiányzó azonosító, átfedő hangok és pedál

A [#159](https://github.com/RobCZart82/SAWSTAR/pull/159) utáni javítás
az egyértelműen párosítható felengedést hiányzó azonosítóval is kezeli.
Azonosított leütéseknél visszaáll a még tartott hang ereje, az ARP és
a játékmód váltásakor megmarad a pedál állapota (04).
Kiadás előtt Windows és macOS alatt REAPER-ben is ismételjük meg a próbákat.
[Párosítási szabályok és próbák](PERFORMANCE.md#midi-release-and-pedal-regression)

## 01 és 08 – VST3-leütések javítása

A `f777dc3` főágból indult [közös javítás](PERFORMANCE.md#vst3-note-ownership)
megőrzi a leütésazonosítót és a halk pozitív velocityt. A 14 célzott helyi
próba sikerült. Az alábbi lista az audit kiinduló állapotát mutatja.
A javítás végleges elfogadásához a kész VST3 és a REAPER ellenőrzése is szükséges.
A következő önálló fejlesztési feladat a 02-es automatizálási hiba.

## Aktuális feladatok a működési audit alapján — 2026-12-21

A [részletes hibajegyzék](DEVELOPMENT_LOG_2026_12_21_FUNCTIONAL_AUDIT.md) és a [mérési naplók](FUNCTIONAL_AUDIT_2026_12_21_RESULTS.md)
azonosítóit használjuk. Az alábbi lista frissíti a novemberi sorrendet.
Minden javításhoz őrizzük meg a hibát előidéző bemenetet, a javított kimenetet,
a commitot és a hozzá tartozó CI-t. A [natív próbák](NATIVE_REAPER_CPU_ACCEPTANCE.md)
eredményét külön rögzítsük.

### A főágon már javítva

- [x] **A1 / #156.** A rövid olvasás és a mentett bypass helyreállítása működik.
- [x] **A2 / #157.** A kitartott hang Sustain 1 → 0 → 1 után új leütés nélkül visszatér.
- [ ] **A1 és A2 natív elfogadása.** Windows és macOS alatt REAPER-projekt
  újranyitása, első blokk, rövid és hosszú Decay, szűrőburkoló és Note Off.
  A fenti két pipa a `c41c5c8` Windows x64 próbájára vonatkozik. A kiadott
  1.2.2 (`cd8785f`) még nem tartalmazza a javításokat.

### Első javítási kör

- [ ] **01. Hangazonosítók.** Módváltás vagy CC120/123 után a 10-es leütés
  felengedése ne állítsa le az azonos hangú 11-est. Annak saját felengedése
  szüntesse meg a hangot. Azonosító nélkül és host–szerkesztő párban is teszteljük.
- [ ] **02 / A3. Automatizálás.** A 128–383. mintára eső OSC1-halkítás
  egy 512-es és három 128 + 256 + 128 mintás blokkban azonos jelet adjon.
  A 384. mintán kért ugrás 32 mintás késéssel a 416. mintán jelenjen meg.
- [ ] **A3 külön bypass-próba.** A két vizsgált VST3 nem hirdet bypass paramétert.
  Az adapter időzítését és a DAW saját bypass működését külön vizsgáljuk.
  Némítás közben ellenőrizzük a MIDI, az ARP és az effektek folytonosságát.
- [ ] **03. MIDI-csatornák.** A kész VST3 mind a 16 csatornára adjon
  130 egyedi hozzárendelést. A CH1 azonosítói maradjanak változatlanok.
  Az összes csatornára küldött CC120 törölje a közös effektlecsengést.
- [ ] **04. Sustain pedál.** ARP- és játékmódváltás után az új hangot
  az egyszer lenyomott CC64 tartsa meg a tényleges pedálfelengedésig.

### Második javítási kör és csomagolás

- [ ] **05. Aftertouch.** 1024, 1025 és 1536 pont végén a nulla nyomás
  álljon helyre. Vizsgáljuk a CC121 sorrendjét és a csatornák elkülönítését.
- [ ] **06. Tempó.** Érvényes jelző nélkül a mező maradék értéke ne módosítsa
  a 120 BPM-es alaptempót. Ellenőrizzük az ARP, delay és LFO idejét.
- [ ] **07 / A4. CC121.** A fizikailag tartott ARP-lépés ne szakadjon meg
  és ne induljon újra. Külön próba kell a Hold és a pedál esetére.
- [ ] **08. Velocity.** A 0,005 erősségű VST3-leütés indítson hangot.
  A nulla és az 1/127 határérték is kapjon tesztet.
- [ ] **09. Presetműveletek.** Ha közben másik példány mentett, az átnevezés
  és az archiválás ellenőrizze a várt tartalmat a zárolás alatt. A megerősítés
  mutassa a fájl nevét, a helyreállíthatóság maradjon meg.
- [ ] **10 / A5. Csomagok.** A magyar és angol telepítési útmutató egyezzen
  a csomag verziójával. A PKG, a DMG gyökere és a Preview ZIP-ek hivatkozásait
  külön ellenőrizzük. A telepítők SHA-256 értékét vessük össze a csomagoló CI jegyzékével.

### Vizsgálatok és döntések

- [ ] **R1 / G1.** A kényszerített átfedés kevert hangerőt és eltérő VoiceMode-ot
  eredményezett. Nyitott szerkesztővel mérjük meg, majd ellenőrizzük, hogy
  a motor egy blokkon belül egyetlen teljes beállításkészletet kap.
- [ ] **R2.** Rögzítsük, melyik művelet élvez elsőbbséget az egyidejű Stop
  és ARP kikapcsolás esetén. Hasonlítsuk össze az egymást követő blokkokkal.
- [ ] **R3 / A4.** Azonos MIDI-sorrenddel mérjük meg az ARP újraépítésének
  költségét optimalizálás előtt és után. A 35/35 időtúllépés szintetikus eredmény.
- [ ] **R4.** Döntsünk az üres és az ismeretlen rekordokat tartalmazó hostállapotról.
  Az ismert rekordos régi részleges állapotok maradjanak betölthetők.
- [ ] **R5.** Importkor őrizzük meg az ismeretlen rekordokat vagy jelezzük
  az átalakítást. Eltérő jövőbeli rekordokkal ellenőrizzük a duplikátumszűrést.
- [ ] **R6.** Két azonos leütés első felengedése után a még tartott hang
  kiemelése maradjon látható. Ellenőrizzük a valódi szerkesztőben.
- [ ] **G2 / K1 és G3.** A Triangle/Sine negatívok okának keresése és a macOS
  CPU-mérés szórásvizsgálata a novemberben leírt kontrollokkal folytatódik.

## Korábbi állapot — Forrásauditból átvezetett kiadási feladatok — 2026-11-21

Alap: `fbf967a` main. A nyilvános stabil kiadás az 1.2.2.
A [forrásaudit fejlesztési naplója](DEVELOPMENT_LOG_2026_11_21_SOURCE_AUDIT.md) tartalmazza a reprodukciókat és
a pontos lezárási feltételeket. A lista a következő kiadás előkészítésére
szolgál. A verzió és a publikálás külön döntés.

- [ ] **A1. VST3 projektállapot.** Beolvadt, főági CI sikeres. Írási hiba és rövid írás elutasítása.
  Régi, jelenlegi és hibás állapot ellenőrzése. Sikeres visszatöltésnél
  a mentett VST3 bypass a processzor állapotában és a kimenetben is érvényes.
  Az adapterteszt ellenőrzi a vezérlőparaméter szinkronját, ha regisztrált.
  Windows/macOS REAPER projekt újranyitása és első audioblokk vizsgálata.
- [ ] **A2. Kitartott hang Sustain.** Implementálva. Premium render rövid és
  hosszú Decay mellett. A hangerő visszatér új Note On nélkül. Note Off
  után a voice felszabadul. Külön filter cutoff és átmenetellenőrzés.
- [ ] **A3. VST3 automatizáció.** Először a kért mintán váltó bypass és a
  MIDI/ARP/FX folytonos futása. Utána a normál paraméterpontok önálló
  javítása. Több blokkméretű REAPER render mindkettőhöz.
- [ ] **A4. Arpeggiátor.** CC121 regresszió tartott gyökérrel, pedállal,
  HOLD-dal és több csatornával. Külön változtatásban mért sűrű MIDI
  terhelés azonos eseményárammal és egyező kimeneti sorrenddel.
- [ ] **A5. Csomagolás.** Távoli csomagok fájljegyzéke és relatív linkjei
  minden elrendezésben. A telepített PKG dokumentumai, a csatolt DMG
  gyökere és platformonként a Preview ZIP legyen külön ellenőrizve.
  Igazítsuk a terjesztett telepítési útmutatót az aktuális kiadáshoz.
  A tervezetbe kerülő telepítők egyezzenek a csomagoló CI SHA-256 jegyzékével.

Nyitott vizsgálatok az igazolt hibák mellett.

- [ ] **G1.** Célzottan előidézett GUI/audio átfedésben ellenőrizni a
  preset- és VoiceMode-adatok koherenciáját.
- [ ] **G2.** Véges offline és Rosetta K1 A/A és Reference/Candidate
  kontroll. A reset hipotézisének vizsgálata, az első eltérés előzményeinek
  mentése, az eredeti negatív bizonyíték megőrzése.
- [ ] **G3.** A macOS Classic CPU-kapu szórásához jelenetenként összevetni
  a szál CPU-idejét és a falióraidőt, változatlan terheléssel és küszöbbel.

A tételeknél külön rögzítendő a helyi reprodukció, a javítás és regressziós
teszt, az aktuális forráshoz tartozó CI és ahol szükséges, a natív hostpróba.
A K1 lezárásához a dokumentált eltérés magyarázata és ellenőrzése szükséges.
A [fejlesztési útiterv](DEVELOPMENT_ROADMAP.md) adja a lépések sorrendjét.

## Korábbi állapot — 2026-11-15

A nyilvános stabil kiadás az 1.2.2, publikálva 2026. november 13-án.
A [lezárt kiadási ellenőrzőlista](RELEASE_1.2.2_CHECKLIST.md) a fagyasztott
`cd8785f` build bizonyítékait tartalmazza. A november 15-i auditjavítás a stabil
csomagok relatív dokumentumhivatkozásainak ellenőrzését és az elavult
publikálási státuszokat rendezi. [Auditjavítási napló](DEVELOPMENT_LOG_2026_11_15_PACKAGE_LINK_AUDIT.md).
A K1 és a blokkalapú normálparaméter-automatizáció továbbra is ismert,
nyitott probléma; ez a csomagolási javítás nem állít rájuk DSP-javítást.
Az alábbi dátumozott előkészítési bejegyzések történeti állapotok.

## Következő fejlesztési lépés — UTF-8 metaadatkezelés — 2026-11-13

A `b2e7998` főágra beolvadt #150 négy kötelező workflow-ja és 11 jobja zöld;
a privát 1.2.1 tervezetet készítő ötödik workflow és job is sikeres. A nyolc
tervezetfájl főági CI-vel való egyezése és hashjegyzéke ellenőrzött. A build
november 12-i dátumjelölése megmaradt; publikálás nincs, a nyilvános Latest
kiadás az ellenőrzéskor 1.2.0. [Végleges kiadási ellenőrzőlista](RELEASE_1.2.1_CHECKLIST.md).

RobCZart82 engedélyével a következő munka külön ágon a metaadatszinkronizáló
UTF-8 hordozhatósági javítása. Két nem UTF-8 alapbeállítást modellező próba
igazolta az olvasási/írási hibát; a javítás után a 30 helyi release-guard
teszt sikeres. Az új head távoli CI-je külön kapu; a hangmotor és a már
ellenőrzött 1.2.1 fájljai változatlanok. [Reprodukció, javítás és következő lépések](DEVELOPMENT_LOG_2026_11_13_UTF8_METADATA.md).
Az alábbi dátumozott állapotok történeti feljegyzések.


## 1.2.1-rc1 jelölt — CI és felhasználói géppróba sikeres — 2026-11-11

A `406e76dbe0f763e9fe3d5cfaa1150748f5939d52` pontos main mind a négy szükséges
workflow-ja és 11 jobja sikeres. Az első próbálkozás GitHub belső szerverhibái
miatt jobok nélkül piros lett; a második próbálkozás minden jobja zöld. RobCZart82
visszajelzése szerint az 1.2.1 Windows és macOS alatt jól működött, és
meghallgatást, betöltést, mentést is végzett. Részletek, artifactlinkek és
hashok: [gépi elfogadási napló](DEVELOPMENT_LOG_2026_11_11_1.2.1_HOST_ACCEPTANCE.md).

Az `1.2.1-rc1` továbbra is kiadatlan jelölt. Stabil kiadás előtt még szükséges
RobCZart82 külön, kifejezett 1.2.1 publikálási döntése, valamint annak tisztázása,
hogy a dokumentált K1 numerikus eltérés nyitott ismert hibaként maradhat-e a
kiadásban. K1 nincs javítottnak minősítve. Windows ARM64 natív minősítés,
részletes CPU/dropout lefedettség és minimum OS-verziók ellenőrzése nincs ezzel
a visszajelzéssel igazolva. Stabil metadata, végleges release assets/tag vagy
publikálás ebben a lépésben nem történt.


## Történeti állapot: 1.2.1-rc1 jelöltbuild — 2026-11-08

Az 1.2.0 2026-11-07-én megjelent, a kalibrált Premium hangúttal és 30 factory
presettel. A #144 diagnosztika beolvadt `c82e26d` mainre; mind a négy főági
workflow sikeres. K1 továbbra ismeretlen eredetű, nem javított.
A #145 csomagolási/kiadáskapu-javítás `378bc7e` mainre olvadt; öt workflow-ja
és 12 jobja sikeres. Az aktuális lépés az [1.2.1 terv](RELEASE_1.2.1_PLAN.md)
szerinti `1.2.1-rc1` jelölt előkészítése. Ez nem nyilvános kiadás; a pontos RC
hosttesztje és külön publikálási döntése nyitott.
[Helyi RC1 előkészítési napló](DEVELOPMENT_LOG_2026_11_08_RC1.md).
Az alábbi korábbi RC-célok és kapuk dátumozott történeti állapotok; nem az
aktuális publikációs állapotot vagy újonnan megadott elfogadást jelentik.


## 1.2.0 kiadási döntés — 2026-11-07

RobCZart82 a 003b007 Premium RC Windows/macOS működését hibamentesnek jelezte és
engedélyezte a publikálást. A végleges kiadás explicit Premium buildet és
telepítőket kap. [Kiadási döntés és ellenőrzések](RELEASE_1.2.0_CHECKLIST.md),
[ismert K1 eltérés és használati korlátok](RELEASE_NOTES_1.2.0.md).
Az alábbi korábbi RC-bejegyzések dátumozott történeti állapotok.


## Történeti kiadási cél: 1.2.0 rc1 — 2026-11-05

RobCZart82 az 1.2.0 publikálását jelölte ki célként és engedélyezte az előkészítő
fejlesztés folytatását. [Kiadási sorrend, bizonyítékok és nyitott kapuk](RELEASE_1.2.0_CHECKLIST.md).
Az akkori végrehajtási alap; az alábbi dátumozott feljegyzések
történetiek. A hat új exportált preset zenei jóváhagyása megtörtént; a teljes
pontos RC elfogadása ettől külön marad. Az 1.1.0 rc1 korábbi fejlesztési jelölt,
nem publikált kiadás. Az új metaadat 1.2.0 rc1, üres kiadási dátummal.


## Forrásaudit és ARP bypass teljesítményjavítás — 2026-11-05

[Igazolt találatok, javítások, helyi tesztek és nyitott vizsgálati lépések](SOURCE_AUDIT_2026_11_05.md).
A kikapcsolt ARP felesleges mintarendezése megszűnik; nyolc elavult src README
frissül. A teljes natív CI és a kiadási kapuk külön ellenőrzendők.


## Windows/macOS működési visszajelzés — 2026-11-05

RobCZart82 a legutóbb linkelt main buildet Windows és macOS alatt is
hibamentesnek jelezte. [Visszajelzés, csomagkapcsolat és hatókör](NATIVE_HOST_FEEDBACK_2026_11_05.md).
Mindkét platform alapműködésére van pozitív felhasználói tapasztalat.
A részletes CPU-/dropout-/GUI/state/preset adatok és a külön Premium RC
elfogadása ettől még nem teljes. Következő: a konkrét RC fennmaradó
célzott ellenőrzései **(sajátgépes reaper)**; külön publikálási jóváhagyás.


## Új kérés: performance factory bank — 2026-11-03

RobCZart82 kérésére hat új, modulált/effektezett/arp hang bővíti a bankot 24-ről
30-ra, a korábbi hangok megőrzésével. [Hanglista, játék és ellenőrzési kapuk](EXPRESSIVE_FACTORY_PRESETS_2026_11_03.md).
A hat exportált új hang zenei elfogadása megtörtént; a teljes RC natív elfogadása külön kapu.


## #133 beolvadt, main CI sikeres — 2026-11-03

A Premium integráció és RC-előkészítés #133-ként beolvadt `b9f35574` mainre.
A pontos PR-head 22 workflow / 67 job, az új main 5 workflow / 12 job sikeres.
A tényleges macOS Universal/Windows x64 RC-k és a három factory CSV ellenőrzött.
[Teljes CI-/csomagbizonyíték, dirty-provenance és RC-PDF állapot](PREMIUM_RC_CI_EVIDENCE_2026_11_03.md).
A 15 oldalas magyar/angol RC-kézikönyvek elkészültek; a végleges publikáláskor
a jóváhagyott buildhez újra felülvizsgálandók. A native/zenei/K1 kapuk nem
zárultak le. Az alábbi korábbi „helyi/függő” bejegyzések történeti állapotok.


## Aktuális fejlesztési lépcső — 2026-11-03

#132 beolvadt `d0bad8edd44e418c1a7b3527a2e20f862b0ebc4a` mainre:
a végső PR-head 23 workflow / 71 job sikeres; a merge utáni main mind a négy
workflow-ja sikeres (macOS 41570979286, Windows 41570979317,
Code quality 41570979245, workflow-validálás 41570979369).
A két korábbi negatív CPU-futás megmarad, a későbbi zöld nem gyökérok-bizonyítás.

RobCZart82 kérésére az M4/M6/M8 előkészítése előrekerült az M2/M3 lezárása elé.
[Premium production RC: működés, migráció és kapuk](PREMIUM_PRODUCTION_RC.md).
Az 1.1.0 rc1 explicit SAWSTAR-identitású integráció implementált; a kalibrált
lookup referencia motor, eredeti paraméter-ID-k és state-formátum, 32 mintás
késleltetés. Az alapértelmezett Classic build megmarad az elfogadásig.
[Factory műszaki mérés és nyitott hallgatási kapu](PREMIUM_FACTORY_RC_2026_11_03.md).
A helyi ellenőrzés nem távoli CI, natív host-, K1- vagy publikálási elfogadás.
Következő: új integrációs PR minden CI-je, validált RC-csomagok, majd a nyitott
M2/M3/M5 és pontos RC host/zenei elfogadási feltételek teljesítése.
A lentebb dátumozott korábbi állapotok történetiek.


Történeti terv dátuma: **2026-10-17**, állapotfrissítés: **2026-11-08**. Tulajdonos és zenei elfogadó: RobCZart82.
Az aktuális nyilvános verzió 1.2.0; a következő karbantartási cél 1.2.1, de
az `rc1` jelöltmetaadat már beállított, a publikálás dátuma továbbra is üres. A végrehajtási terv nem jelent
release-, tag- vagy publikálási engedélyt.

[Dokumentációs index és karbantartási rend](DEVELOPMENT_DOCUMENTATION_INDEX.md).
A kiinduló PR/main-azonosítók dátumozott ellenőrzési alapok; a mindenkori
CI-állapotot a pontos aktuális headen külön kell ellenőrizni.

## K1 — aktuális állapot a #126 után

#126 beolvadt (`e2b27054`), hét PR-workflow / 22 job sikeres.
Az eredeti bináris natív Intel-kontrollja 1680, újabb Apple Silicon/Rosetta
replay-e 3360, a négy kalibrált ASan/UBSan konfiguráció 1920 esetmegfigyeléssel
hibamentes. A nyers csomagok helyileg újraellenőrzöttek.
[Eredmények, bizonyíték és következő döntés](K1_NATIVE_SANITIZER_RESULTS_2026_10_20.md).

K1 megőrzött, nyitott, most nem újra előidézett numerikus anomália.
A kijelölt diagnosztikai kör befejezett; további Rosetta/IE-próba új negatív
esethez vagy konkrét hipotézishez kötött. A következő prioritás a natív
Reference/Candidate host-/REAPER-elfogadás. Production/RC/publikálási kapu
ettől nem teljesült; az új main és e dokumentáció friss CI-je külön kapu.

## macOS CI futtatókörnyezet — 2026-10-27

A fő `Build macos foundation` workflow a kivezetés alatt álló `macos-14`
helyett rögzített `macos-15` gépet kér.
[Indok, megőrzött elakadás és ellenőrzési feltételek](CI_MACOS_RUNNER_2026_10_27.md).
Az új head teljes CI-je külön kapu; ez nem K1-javítás vagy natív host-elfogadás.

## macOS alappróba — visszajelzés 2026-10-27

RobCZart82 mindkét telepített Reference/Candidate plugin működését és hangját
hibamentesnek jelezte. [Pontos hatókör, forrás és telepített hashok](NATIVE_HOST_SMOKE_2026_10_27.md).
Ez sikeres felhasználói alappróba; a 28 eset / 112 ablak CPU-/dropout-mérése,
a külön GUI/state/preset-próbák és a Windows-elfogadás még nyitottak.
Következő: a C 48 kHz /128 AUTO négy módjának rögzített AB/BA előszűrése
**(sajátgépes reaper)**. K1 és a production/RC/publikálási kapuk változatlanok.

## Előkészítés története — 2026-10-21

#127 beolvadt (`28ec3c1`), négy PR-workflow / 11 job sikeres.
A [macOS natív méréselőkészítő](NATIVE_HOST_KIT.md) külön fejlesztési lépés:
azonos forrású Reference/Candidate csomagellenőrzés és a meglévő 28 eset /
112 ablak üres adatlapjának előállítása. Nem DSP-módosítás vagy új K1-próba.
A pontos új PR/head CI-je, a friss páros artifactok, célgépes telepítési smoke,
majd RobCZart82 tényleges REAPER-mérése és elfogadása továbbra külön kapu.
A Windows x64 preflight #129-ként beolvadt (`fa03b3cf`), a csomagolóval közös
SDK factory-/eredetellenőrzővel. Ennek a mainnek mind az öt workflow-ja sikeres.
A [négy valódi #128-csomag auditja](NATIVE_PACKAGE_PREFLIGHT_2026_10_21.md)
rögzíti a pontos forrást és hashokat; továbbra nincs natív host-/CPU-elfogadás.
A következő előkészítés [rögzített 1/8/16 hangos P0 MIDI-bemeneteket](NATIVE_HOST_MIDI_INPUTS.md)
ad a mérési adatlaphoz és külön letölthető CI-artifactként. A MIDI nem preset,
nem cutoff-automatizálás és nem végrehajtott REAPER-próba. A sajátgépes
telepítési/hostkapuk és P1 zenei bemenet még hátravannak.

## 1. Kiinduló állapot

**Friss audit és javítási munkacsomag:**
[BUGFIX_DEVELOPMENT_PLAN_2026_10_20.md](BUGFIX_DEVELOPMENT_PLAN_2026_10_20.md).
A 2026-10-20-án ellenőrzött main `547f84d4` (#115) négy fő workflow-ja sikeres.
#116 beolvasztás nélkül lezárt, megőrzött head `fb3114eb`; az eredeti Triangle x86_64/Rosetta biteltérés
oka nem ismert. Ez külön M1 numerikus blokkoló; a későbbi zöld diagnosztika
nem okbizonyítás. A részletes bizonyíték a #116 rögzített headjén van, nem mainben.

A B1 szubnormális mixer/MIDI-simítóállapot P2 [javítása/regressziója](B1_CONTROL_SMOOTHING_FIX.md)
#118-ként beolvadt: 17 PR-workflow és az új `feda3ea9` main négy fő workflow-ja
sikeres, natív elfogadás külön. A B2 SUB-frekvenciaplafon P3
[policyja/javítása és regressziója](B2_SUB_FREQUENCY_FIX.md) implementált
M3-feladatként #119-ben beolvadt, 12 PR-workflow sikeres; új main/natív kapu külön.
Az R1 többpéldányos preset-lock [process-local részjavítása](R1_PRESET_MUTATION_CONTENTION.md)
#120-ként beolvadt, hét PR-workflow sikeres; új main és teljes natív/I/O-elfogadás M5-ben külön kapu.
D1/D2/D3 a dokumentáció/metadata munkája, Q1 a pontos RC natív jegyzőkönyve;
T1 opcionális CMake-minimum kontroll. A javító PR-k az érintett M1/M2/M5
ellenőrzéseket új forrásazonossággal végzik el; a lezárt régi kampányok megmaradnak.
Az alábbi korábbi implementációs eredmények ettől nem válnak natív elfogadássá.

- A #102–#111 fejlesztési sorozat beolvadt, a javító #106-tal együtt.
  A #111 merge-je `f1b559fa6a74f0931bfe748e432c93644cfcce06`.
  Előtte mind a 15 releváns workflow és 50 job sikeres volt. RobCZart82 kizárólag
  ehhez a PR-hez engedélyezte a korábbi piros main feltételének egyszeri feloldását.
  A merge utáni main CI-t külön kell ellenőrizni; ez nem általános kivétel.
- A #112 a lezárt célgépes bizonyíték ráta-/pufferösszesítőjével és e tervvel
  beolvadt (`d434bf03`). A beolvasztás nem CPU-/natív elfogadás.
- A #113 kalibrált motorpár numerikus kapuja beolvadt (`dd5853b1`), 7 workflow /
  18 job sikerével. A [külön natív Candidate identitása és macOS csomagolási útja](NATIVE_PREVIEW_PAIR_QUALIFICATION.md)
  a #114-ben beolvadt, 16 workflow / 55 job sikeres. A [Windows x64 csomagolás](PREMIUM_PREVIEW_WINDOWS.md)
  implementált; friss CI/validator és mindkét célgép tényleges telepítési próbája szükséges.
- Production: **Classic filter**. Premium: külön, alapból kikapcsolt Preview.
  A Saw-dispatch csak az explicit, külön Candidate identitásban választható;
  a meglévő Premium Preview a natív pár változatlan referenciája.
- A hangerőkorrekció RobCZart82 által elfogadva: a Premium átlagos RMS-szintje
  0,44 dB-lel alacsonyabb maradhat. Ez lezárt döntés; nem indítunk újabb globális
  hangerőemelést vagy automatikus hangerő-kiegyenlítést.
- M1 és Windows: azonos forrású, platformonként 32 grides offline gyűjtés,
  minden nyers ellenőrzés és az összevetés kész. Nem indítjuk újra kedvezőbb számokért.
  A p50-javulás mellett p99-romlások és túllépések maradtak; CPU-elfogadás nyitott.
- A GUI-méret host-state javítása implementált (#109), natív projekt-visszatöltési
  elfogadása még nyitott. Nem csupán dokumentált, de még nem igazolt natív siker.
- A korábbi negatív main/CPU bizonyítékok megmaradnak. Egy későbbi zöld CI nem
  magyarázza meg automatikusan a korábbi mérés okát.

## 2. Fejlesztési sorrend és mérföldkövek

| Sorrend | Mérföldkő | Elvégzendő munka | Lezárás bizonyítéka |
| --- | --- | --- | --- |
| M0 | Stabil fejlesztési alap | #114 utáni main és minden új PR pontos headjének ellenőrzése; szükséges CI-hibajavítás. | Minden releváns PR-workflow és job sikeres, a main négy fő workflow-ja is sikeres; szabályos soros merge. |
| M0 audit-munkacsomag | B1 és súlyos reprodukált hibák | B1 eredeti-forrást elutasító regresszió és célzott javítás; R1 vizsgálatából származó súlyos hiba előresorolása. | Bizonyíték, pontos forrás/CI és az érintett numerikus/natív kontrollok; részletes feltételek a hibajavítási tervben. |
| M1 | Natív tesztelhető jelölt | Pontosan azonosított, külön Reference/Candidate tesztbuild a Premium lookup és Saw-dispatch úthoz; azonos filter, gain, paraméterek és buildpolicy. Numerikus regressziók, validator, telepítési próba. | Két egyértelmű buildazonosság és binárishash, azonos tesztprojekt; a jelölt nincs ettől productionné minősítve. |
| M2 | Natív CPU-/dropout-elfogadás | Az alábbi REAPER-terv végrehajtása M1 és Windows célgépen, minden eredménnyel és külön tartalékvizsgálattal. | Konfigurációnként kitöltött jegyzőkönyv; hibák rendezve; RobCZart82 név szerint elfogadja a megjelölt buildet és tartományt. |
| M3 | Filterminőség és végleges ráta-/pufferpolicy | LP12/LP24/HP12/BP12, rezonancia, Drive, cutoff, módváltás, magas hangok, nagy ráta; zenei és műszaki ellenőrzés. | Dokumentált minőség/költség döntés és támogatási tartomány; hibás és nem vizsgált tartományok is feltüntetve. |
| M4 | Premium production-integráció | Elfogadott motor beépítése a Classic helyére, a meglévő GUI/paraméter-ID-k megőrzésével; bypass, latency, state, automatizálás és régi projektek kezelése. | Tesztek/validator és natív integrációs próba sikeres; a hallható filtercsere és kompatibilitási viselkedés leírva. |
| M5 | GUI, preset és életciklus lezárása | 75/100/125% mentés/újranyitás; több példány; editor reopen; preset/import/mentés lejátszás közben; unload, eszköz- és rátaváltás, tail/idle. | M1/Windows natív jegyzőkönyv, ismételhető megmagyarázatlan hiba nélkül. |
| M6 | Factory hangszínek véglegesítése | Minden factory preset ellenőrzése a végleges motoron; megfelelő headroom, hangszínkoherencia, mentés/visszatöltés. | Presetenkénti lista, rögzített tesztterhelés és peak/RMS; clipping nélkül, a 0,44 dB-es elfogadott korrekció megtartásával. |
| M7 | Végleges RC | Verzió/RC kijelölése, tiszta forrásból Windows/macOS csomag, hashok, validator; telepítés és natív végellenőrzés az RC pontos binárisaival. | RC-forrás és csomagazonosság, végső host/CPU/state teszt és összes kiadási CI sikeres. |
| M8 | Kiadás előkészítése | Kézikönyv, README, install, release notes, ismert korlátok, támogatott rendszerek/architektúrák és mérési állítások frissítése. | Nincs elavult készültségi állítás; letöltési/telepítési útvonal és végső csomagok ellenőrzöttek. |
| M9 | Publikálás | RobCZart82 a konkrét RC-t és kiadási tartalmat jóváhagyja; ezután tag/release és a jóváhagyott csomagok publikálása. | Publikus letöltés, csomaghashok és telepítési smoke-teszt visszaellenőrizve. |

A kritikus bug és a piros funkcionális CI megelőzi a következő lépést.
A natív próbára adott engedély nem jelenti automatikusan a motor production-promócióját.
Linux plugin, 32 voice és függőségfrissítés továbbra halasztott.

## 3. Mit jelent a CPU-/natív elfogadás?

**Egy konkrét buildet, konkrét gépen, audioeszközzel, rátával/pufferrel és
terheléssel fogadunk el.** Nem kell minden cellában gyorsabbnak lennie a
Classicnál vagy a Serumnál. A zenei haszon mellett működnie kell stabilan,
megfelelő tartalékkal. A piaci pluginok összevetése tájékoztató, nem kiadási kapu.

Három eltérő összehasonlítás marad külön:

| Pár | Mire ad választ? | Mire nem ad elfogadást? |
| --- | --- | --- |
| Classic ↔ jelenlegi Premium Preview | Zenei használhatóság, hangerő, jelenlegi Preview natív költsége. A már elfogadott hang/hangerő megőrzendő. | A még nem integrált Saw-dispatch optimalizációra. |
| Premium lookup Reference ↔ azonos Premium filterű Saw-dispatch Candidate | A kutatási optimalizáció natív CPU-/dropout-viselkedése, azonos zenei munkával. Ez az M2 fő összehasonlítása. | A későbbi production wrapper és végleges RC teljes elfogadására. |
| Elfogadott Premium tesztbuild ↔ production RC | Az integráció és csomagolás utáni működés/CPU/state ellenőrzése. | Másik, később módosult binárisra. |

A Reference/Candidate legyen külön azonosítható és szükség esetén egymás
mellé telepíthető. A pontos VST3-azonosság és projektállapot ne keveredjen.
DSP-/host-adapter-/buildpolicy-változás után az érintett natív eseteket újra
kell értékelni; egy dokumentációs módosítás önmagában nem indok új célgépes kampányra.

## 4. Valós REAPER CPU-tesztterv

### 4.1 Környezet és bizonyíték

A [részletes natív jegyzőkönyv](NATIVE_REAPER_CPU_ACCEPTANCE.md) a végrehajtási
adatlap. Minden platform külön eredményt kap. Kezdés előtt rögzítjük:

- dátum, gép/CPU/RAM/OS, hálózati táp és energiaprofil, ismert háttérterhelés;
- REAPER verzió/architektúra, plugin név/szerep/architektúra, forráscommit,
  build-eredet, VST3-csomag és tényleges executable SHA-256;
- audioeszköz, CoreAudio/ASIO driver, sample rate, tényleges puffer;
- anticipative FX, multiprocessing, live monitoring, többi sáv/FX állapota;
- tesztprojekt `.rpp`, MIDI és cutoff-automatizálás, preset és minden paraméter;
- a használt REAPER-mérő pontos neve és a leolvasás módja. FX CPU%, teljes CPU,
  RT CPU és a plugin saját DSP%-a külön adat, nem helyettesítik egymást.

A fő CPU-összevetésben **egyszerre egy instrument online**, a másik offline.
Némítás önmagában nem elég. Párhuzamos példányok csak külön tartalék-/stresszpróbában.

### 4.2 Két rögzített teszthangszín

- **P0 — filter/motor kontroll:** azonos saw-alap, azonos két oszcillátor,
  unison, detune, sub/noise, borítékok és kimenet; chorus/delay/reverb kikapcsolva.
- **P1 — zenei/FX terhelés:** RobCZart82 korábbi összevetésének mentett hangszíne
  vagy egy előre kijelölt factory pad/saw preset, rögzített FX-beállításokkal.

A MIDI 1/8/16 ténylegesen megszólaló hangot adjon. A 16 hangos műszaki tesztnek
nem kell zeneinek lennie; velocity, hanghossz, release-átfedés és akkordmenet
azonos legyen a két buildnél. Az automatizált cutoff-görbe is ugyanaz a mentett
adat legyen; ne kézzel próbáljuk hasonlóan mozgatni a potmétert.

A headroomot **a futás előtt** állítjuk be és elmentjük, majd nem módosítjuk.
Nem használunk új limitert/AGC-t a hiba elfedésére. A factory presetek saját,
változatlan alapértékű clippingtesztje az M6-ban külön feladat marad.

### 4.3 Futtatási szabály és időigény

Egy mérési ablak: **10 s bemelegítés + 60 s megfigyelés**. Egy A/B esetre
A→B, majd B→A sorrend készül: összesen négy ablak. Minden eredmény megmarad.
A hibás eredményt nem írjuk felül kedvezőbb újrapróbálással; javítás utáni új
futás külön azonosítót és okot kap. Külső zavar esetén a futás „nem értékelhető”,
az eredeti bizonyíték akkor is megmarad.

| Tesztcsalád | Ráta / puffer | Hang | Mód / cutoff / GUI | Esetszám gépenként |
| --- | --- | --- | --- | ---: |
| C — fő CPU-mátrix, P0 | 48 kHz / 128 és /64 | 16 | Mind a 4 filtermód × statikus és automatizált cutoff; GUI zárva. | 16 |
| V — hangszámkontroll, P0 | 48 kHz / 128 | 1 és 8 | Mind a 4 mód, automatizált cutoff, GUI zárva. | 8 |
| G — GUI-terhelés, P0 | 48 kHz / 128 és /64 | 16 | LP24, automatizált cutoff, GUI nyitva; a zárt kontroll a C megfelelő esete. | 2 |
| F — zenei FX-terhelés, P1 | 48 kHz / 128 és /64 | 16 | Előre kijelölt mód, automatizált cutoff, GUI nyitva. | 2 |

Összesen **28 összehasonlítás × 4 ablak = 112 ablak / gép**: nettó 130 perc
40 másodperc, plusz setup, állapotváltás, tail/idle és jegyzetelés. Részekre
bontható, a kihagyott eset „nincs mérve”; nem teljes körű paraméter-keresztszorzat.
Ez egy Reference/Candidate pár becslése, nem minden későbbi buildre ismétlendő vak kampány.

Gyors előszűrésként előbb a C 48 kHz /128 automatizált, 16 hangos négy módját
futtatjuk le: nettó 18 perc 40 másodperc/gép. Ez korai hibát találhat, de nem
helyettesíti a teljes kijelölt elfogadási mátrixot. A sorrend: /128, majd /64.

### 4.4 Külön stressz-, idle- és hostpróbák

- **Tartalékpróba:** a fő összevetés után két előre kijelölt, azonos terhelésű
  példány együtt, 60 s megfigyeléssel, az alapbeállítások változtatása nélkül.
  Ez rendszerterhelési próba; nem keverjük a fő A/B CPU-számaival.
- **Tail/idle:** MIDI-stop után a teljes release/FX-tail kifutása; utána 60 s
  aktív hang nélküli megfigyelés. GUI nyitva és zárva külön, mindkét pufferen.
  VU-csendből nem következtetünk a motor leállására.
- **Sűrű MIDI/voice steal:** release-átfedések, sustain, all-notes-off/panic;
  nincs beragadt hang, váratlan ugrás vagy hosthiba.
- **Minőség:** rezonancia/Drive szélei, cutoff végpontok, filtermódváltás;
  a szándékos torzítás megkülönböztetendő a nem kívánt hibától.
- **State/GUI:** 75/100/125%, editor bezárás/újranyitás, projekt mentés/újranyitás,
  két példány eltérő mérettel, presetváltás. A tesztelt GUI-fix natív lezárása külön rögzítendő.

### 4.5 Magas ráta, kis puffer és támogatási döntés

A 32 minta és 96/192 kHz **külön kiterjesztési kapu**. A meglévő offline
negatív eredményeket a [ráta-/pufferösszesítő](measurements/target-rate-readiness-2026-10-17.md)
őrzi. Ha ezekre is teljesítményígéretet teszünk, előre kijelölt natív mátrixot
kell hozzájuk végrehajtani. Ha nincs bizonyíték, „nem elfogadott/nem vizsgált”
állapot szerepel a dokumentációban; a plugin nem kap ettől automatikus tiltást
vagy alacsonyabb minőséget. A 44,1 kHz-es audio/state kompatibilitás is ellenőrzendő;
a 48 kHz-es CPU-elfogadás nem címkézhető át 44,1 kHz-es mérési eredménnyé.

## 5. Mit rögzítünk minden ablakban?

| Adat | Követelmény |
| --- | --- |
| Teszteset, build és sorrend | C/V/G/F azonosító, paraméterek, A vagy B, AB/BA, pontos dátum/idő. |
| CPU | Ugyanazon REAPER-mérő átlag/maximum, ha elérhető; egyébként megfigyelt tartomány, egyértelműen így címkézve. |
| RT-tartalék | A projekt RT-mérője külön, ha értelmezése/skálázása igazolt; nem számoljuk át az FX CPU%-ból. |
| Xrun/dropout | Host/driver számláló induló és végértéke, ha van; elérhetetlenség „N/A”, nem nulla. |
| Hang | Hallható kimaradás/recsegés, nem kívánt kattogás, torzulás, clipping; időpont és reprodukció. |
| Kimenet | Peak és szükség esetén RMS, rögzített headroom mellett. A már elfogadott 0,44 dB eltérés megengedett. |
| Működés | Crash, fagyás, elvesző state, beragadt MIDI, GUI-hiba külön. |
| Bizonyíték | RPP/preset/MIDI, képernyőkép vagy képernyőfelvétel, render és napló elérési helye/hash. |

Szemmel leolvasott CPU-ból nem készül p99. Az offline motoridő, a REAPER
CPU-kijelző és a hallható dropout három eltérő bizonyíték.

## 6. Elfogadás vagy további fejlesztés?

| Eredmény | Döntés |
| --- | --- |
| A kijelölt mátrix teljes, azonos build/környezet; nincs megmagyarázatlan pluginhoz köthető xrun, hallható hiba, instabilitás vagy clipping; dokumentált tartalék és RobCZart82 zenei elfogadása megvan. | Az adott gép/build/tartomány elfogadható. A másik platform külön döntés. |
| Minden hangpróba jó, de hiányzik eset, számláló/tartalék-bizonyíték vagy pontos buildazonosság. | Nyitott / részleges; nem „PASS”. Az N/A nem bizonyít nulla hibát. |
| Ismételhető dropout, hanghiba, crash vagy működést megzavaró CPU-csúcs. | Az érintett tartomány blokkolt. Hibajegy, reprodukció, célzott javítás és annak újraellenőrzése szükséges. |
| Csak a kisebb puffer vagy magas ráta hibás. | A sikeres tartomány külön elfogadható; a hibás tartományhoz javítás vagy őszinte támogatási döntés kell. |
| P99 relatíve kissé rosszabb, de a natív működés jó és van tartalék. | A relatív szám önmagában nem kizáró ok; az abszolút határidő/túllépés és natív bizonyíték együtt értékelendő. A régi offline hiba megmarad. |
| Ugyanazon kijelzőn a Candidate kicsit drágább, de stabil és zeneileg indokolt. | Nem kötelező optimalizálni pusztán egy alacsonyabb százalékért; a rögzített CPU-tartalék és scope döntsön. |

**Javasolt, futás előtt rögzítendő natív tartalékcél:** legalább 20% megfigyelt
RT-tartalék a kijelölt tesztprojektben, azaz legfeljebb 80% megfigyelt RT-terhelés,
ha a REAPER-mérő értelmezése ezt lehetővé teszi. Ez e terv javasolt működési célja,
nem iparági kötelező határ és nem a meglévő offline küszöb módosítása.
Ha csak FX CPU% áll rendelkezésre, ebből nem állítunk RT-tartalékot: a tartalék
vizsgálatának módját a futás előtt kell rögzíteni, vagy ez a kapu nyitott marad.
A kétpéldányos stresszpróba kiegészítő, nem a hiányzó RT-adat számszerű pótlása.

Az elfogadási sorban szerepeljen: **RobCZart82; dátum; build és binárishash;
gép/audioeszköz/driver; ráta/puffer; terhelés/preset; PASS / nyitott / blokkolt;
indok; ismert korlátok; bizonyíték**. A határt nem igazítjuk utólag a kedvező
méréshez. Hiba esetén a hiba okát vagy az elfogadott scope-ot tisztázzuk.

## 7. Végső release kapu

A production-integráció utáni RC pontos binárisával a kijelölt natív CPU-eseteket
és a host/state/regressziós próbákat ismételten igazolni kell; korábbi Preview
vagy más executable eredménye nem másolható át. A factory szintek végső ellenőrzése
változatlan presetekkel történjen. Minden kiadni kívánt architektúrához legyen
validator/build-bizonyíték és a ténylegesen elvégzett natív próbák pontos leírása;
a nem vizsgált architektúrát ne nevezzük natívan elfogadottnak.

A végső forrás/head összes releváns workflow-ja és jobja sikeres legyen,
a csomagok tiszta forrást, rögzített függőségeket és ellenőrzött hashokat használjanak.
A kézikönyv/release notes nevezze meg a Classic→Premium hangzásváltozást,
a kompatibilitást és a támogatási korlátokat. RobCZart82 a konkrét RC és release
áttekintése után ad külön publikálási engedélyt.

## 8. Felelősség és munkaritmus

- Fejlesztői munka: implementáció, tesztbuild, projekt/tesztadat előkészítése,
  automatizált numerikus/CI/validator ellenőrzés, nyers bizonyíték kiértékelése.
- RobCZart82: a valódi célgépes lejátszás/hallgatás, környezetadatok, mérők és hibák
  rögzítése, zenei és megjelölt natív tartomány elfogadása.
- Natív adatot kizárólag tényleges géphozzáféréssel és megfigyeléssel rögzítünk.
  Felhős/Linux futásból nem állítunk M1- vagy Windows REAPER-sikert.
- Minden fejlesztési fázis külön ellenőrzött PR. Squash merge csak a pontos
  head összes releváns sikeres workflow-ja/jobja és az előző main kapui után,
  expected head SHA-val. Nincs force, védelmi bypass vagy vak auto-merge.

Kapcsolódó dokumentumok: [roadmap](DEVELOPMENT_ROADMAP.md),
[natív végrehajtási jegyzőkönyv](NATIVE_REAPER_CPU_ACCEPTANCE.md),
[ráta-/pufferpolicy](RATE_BUFFER_ACCEPTANCE_POLICY.md),
[GUI-state elfogadás](GUI_SCALE_PROJECT_STATE.md),
[elfogadott hangerő](PREMIUM_PREVIEW_LEVELS.md).
