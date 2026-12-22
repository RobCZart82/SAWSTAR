# SAWSTAR • Működési audit

**2026. december 21.**  |  Windows x64 VST3  |  48 kHz, sztereó  |  32 és 64 bites minták

**Kiadási javaslat** — A következő stabil build előtt a 01–04. pontot javítanám, a 05–09. ponthoz pedig automatikus ellenőrzést és célzott javítást készítenék. A vizsgált változatokban régi hangfelengedés szakíthat meg egy új hangot, eltűnhet az automatizálás, és egy módváltás elfelejtheti a sustain pedált. A VST3 vezérlői a dokumentált 16 csatornából csak egyen érhetők el a szabványos lekérdezéssel.

**Nyolc működési hibát** mindkét lefordított bővítményen megismételtem. **Egy további hibát** a főág presetkezelésében igazoltam. A telepítési útmutató külön dokumentációs hiba. A jelentésben hat további kockázat szerepel, köztük a terhelési határ és két olyan eset, amelyhez az időzítést vagy a kezelőfelület viselkedését modelleztem. A tételek egy része a [november 21-i auditban](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/docs/DEVELOPMENT_LOG_2026_11_21_SOURCE_AUDIT.md) is szerepelt. A korábbi A1 és A2 javítását külön ellenőriztem.

[Kiadási feladatok](NEXT_RELEASE_DEVELOPMENT_PLAN.md) · [Mérési naplók](FUNCTIONAL_AUDIT_2026_12_21_RESULTS.md) · [Natív ellenőrzések](NATIVE_REAPER_CPU_ACCEPTANCE.md)

A 01–10 és R1–R6 azonosítók a decemberi auditon belül érvényesek.
A 02 a novemberi A3 normálparaméteres része, a 07 és R3 az A4 két külön próbája.
A 10 az A5 verziószövegeit érinti, az R1 a G1 irányított próbája.
A régi K1 megnevezés továbbra is a Triangle/Sine eltérést jelöli.

## Melyik változatot mértem?

| Változat | Forrás és csomag | Eredmény |
|---|---|---|
| Fejlesztői főág | [c41c5c8](https://github.com/RobCZart82/SAWSTAR/commit/c41c5c8c4e1005742668d935c680c3fe2ee88f27) · [Windows x64, 15143843791](https://github.com/RobCZart82/SAWSTAR/actions/runs/45874439116/artifacts/15143843791) | A korábbi állapotmentési és Sustain-hiba ezen a builden javult. |
| Nyilvános [v1.2.2](https://github.com/RobCZart82/SAWSTAR/releases/tag/v1.2.2) | [cd8785f](https://github.com/RobCZart82/SAWSTAR/commit/cd8785fb428bb94ff3fc1a62381c5294bf01c848) · Windows x64 Manual ZIP | A két javítás még hiányzik. |

Mindkettő 1.2.2-ként azonosítja magát. A fájlok eltérnek. Az összehasonlításhoz a csomagban lévő forrásazonosítót és a VST3 SHA-256 értékét használtam. A főág VST3 azonosítója `d43dcb09bb83cac2115df44bbe5920e69b4d3bca8411db7b16f5afe9c2921bda`, a kiadotté `2e5d07c3be91ee5c2ee7e359b4cd8e3ceddc3e4108bb68509bf762937b3b9b9c`.

A mérőprogram a csomagokból betöltött hangszert közvetlenül a VST3 felületén hajtotta meg. Az azonos próbaesetek friss példányokkal indultak. A csúcsérték a két csatornán mért legnagyobb abszolút mintaérték. A nulla ténylegesen nulla volt a megfigyelt ablakban. A naplókban a pont a tizedesjel. A mintapozíciók nullától indulnak.

## Javítási sorrend

| Sorszám | Tünet | Bizonyíték | Prioritás |
|---|---|---|---|
| 01 | Egy régi Note Off elnémítja az új leütést | Mindkét VST3 | Magas |
| 02 | Rövid automatizálás eltűnik vagy idő előtt érvényesül | Mindkét VST3 | Magas |
| 03 | Csak a CH1 vezérlői vannak hozzárendelve | Mindkét VST3 | Magas |
| 04 | Az ARP vagy a játékmód váltásakor elvész a lenyomott pedál | Mindkét VST3 | Magas |
| 05 | Túlcsorduláskor beragad a csatornanyomás | Mindkét VST3, sűrű adatfolyam | Közepes |
| 06 | Érvénytelen tempó átállítja a ritmust és az ismétlési időt | Mindkét VST3 | Közepes |
| 07 | A CC121 megszakítja az aktuális ARP-hangot | Mindkét VST3 | Közepes |
| 08 | Nagyon kis pozitív leütési erősség hangfelengedéssé válik | Mindkét VST3 | Közepes |
| 09 | Elavult kijelöléssel újabb presetet lehet átnevezni vagy archiválni | A főág fájlkezelője | Közepes |
| 10 | Több különböző verzióra mutat a telepítési útmutató | Mindkét ZIP | Alacsony |

A prioritás a saját mérnöki értékelés. A hangvesztést, a normál használatban várható gyakoriságot és az automatizált projektek megismételhetőségét vettem alapul.

## Részletes megállapítások

### 01. A korábbi leütés felengedése elnémítja az új hangot

**Próba.** MIDI 60, `noteId=10` lenyomva marad. Poly módból Mono módra váltok, majd ugyanazon a csatornán ugyanarra a hangra `noteId=11` érkezik. Csak a 10-es azonosítót engedem fel. A 11-es még le van nyomva.

**Eredmény.** A csúcsérték 0,032604-ről nullára esik. A régi felengedés kihagyásával 0,027719 marad, módváltás nélkül 0,027703. Ha a második hang MIDI 61, a korábbi MIDI 60 felengedése után is szól. A jelenség Poly → Legato váltás, CC120 és CC123 után is megismételhető. Az ellenkező irányt külön motorpróbával is ellenőriztem. Régi hostfelengedés leállíthat egy új képernyőbillentyűt, míg a régi szerkesztői felengedés ellen már van védelem.

**Ok és javítás.** Az [iPlug2 eseményátalakító](https://github.com/iPlug2/iPlug2/blob/d54f69050f517e43b941d88c2a170f0a840b9ee4/IPlug/VST3/IPlugVST3_ProcessorBase.cpp#L82-L95) elhagyja a [VST3 noteId mezőjét](https://github.com/steinbergmedia/vst3_pluginterfaces/blob/4f547e8e102b47de4a8b8aaf343c73b700786372/vst/ivstevents.h#L43-L62). A [módváltás](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/plugin/SAWSTAR.cpp#L197-L204) üríti az előző leütéseket. Ezután a [számláló](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/midi/Arpeggiator.h#L43-L55) csak csatorna és hangmagasság szerint tud dönteni. A VST3 azonosítót meg kell őrizni az elengedésig, az ismeretlen vagy már törölt azonosítóhoz tartozó felengedést ki kell szűrni. Az azonosító nélküli MIDI-hez külön maradjon a számlálás. Ellenőrzéskor a 11-es szóljon a saját felengedéséig, majd álljon le.

*Napló* — `overlap_case=0..5`, `id_control=1`, `callback.log / old_editor`.

### 02. Ugyanaz az automatizálás más hangot ad eltérő blokkmérettel

**Próba.** Tartott hang alatt az OSC1 szintje a 127., 128., 383. és 384. mintán rendre 100, 0, 0 és 100 százalék. Ez a [VST3 lépcsős változásának](https://github.com/steinbergmedia/vst3_pluginterfaces/blob/4f547e8e102b47de4a8b8aaf343c73b700786372/vst/ivstparameterchanges.h#L38-L78) két széle. Ugyanezt három blokkra bontva is elküldtem, 128 + 256 + 128 mintában.

**Eredmény.** Egyetlen 512 mintás blokkban a sztereó kimenet mintáról mintára megegyezett az automatizálás nélküli jellel. Három blokkban a 160. mintától változott, a legnagyobb eltérés 0,014101. A bontás önmagában nulla eltérést adott. Amikor csak a 384. mintán kértem lehalkítást, már a 32. kimeneti mintán megjelent. A bővítmény 32 mintás késésével a helyes kezdőpont 416 lett volna. A változás így 384 mintával, azaz 8 ms-mal korábban indult.

**Ok és javítás.** A [helyi iPlug2-módosítás](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/scripts/patch-iplug2-midi-overflow.py#L100-L136) a normál paraméterekből csak az utolsó pontot alkalmazza. A [motorvezérlés](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/plugin/SAWSTAR.cpp#L195-L206) a blokk elején egyszer olvas. Az összes töréspont és időpozíció alapján kell frissíteni a vezérlést. A folytonos görbék interpolációját a lépcsős értékektől külön kell kezelni, a meglévő simítás megtartásával. A bontott és egyben renderelt jelnek egyeznie kell.

A korábbi A3 normálparaméteres része igazolt. A két hangszer **0** `kIsBypass` jelölésű paramétert hirdetett. A DAW saját bypass automatizálására ebből nem vonható le következtetés. A mentett bypass állapotot külön próbáltam.

*Napló* — `automation_mode=1..4`, `latency`, `bypass_params`.

### 03. A 16 csatornás vezérlés csak az első csatornán érhető el a VST3 hozzárendelésével

**Próba és eredmény.** Mind a 16 csatornán lekérdeztem a 128 CC-t, az aftertouchot és a pitch bendet. **2080-ból 130** lekérdezéshez érkezett azonosító, mind a CH1-en. A hangszer egy eseménybemenetet és azon egy csatornát közöl. A 223 paraméterből 93 hangparaméter és 130 MIDI-vezérlő. A CH2–16 sustain, CC1, CC120, CC121, CC123, csatornanyomás és pitch bend hozzárendelése hiányzik.

**Következmény.** A [leírt független vezérlés](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/docs/PERFORMANCE.md#L15-L19) többcsatornás használatkor nem biztosítható ezen az útvonalon. A [kézikönyv](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/scripts/build-manuals.py#L167) a közös effektek teljes törléséhez mind a 16 csatornán CC120-at kér, és a [motor](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/engine/Synth.cpp#L161-L168) valóban erre vár. A hozzáférhető CH1 CC120 után a bekapcsolt delay hangja még 0,018375 csúcsértékkel szólt. Kikapcsolt delay mellett a kimenet nulla volt. A megmaradó effekt egyetlen csatorna leállításakor szándékos. A gond a teljes törléshez szükséges többi hozzárendelés hiánya. A nyers MIDI-hangok továbbítása fogadóprogramonként eltérhet.

**Ok és javítás.** A két [iPlug2 alapérték](https://github.com/iPlug2/iPlug2/blob/d54f69050f517e43b941d88c2a170f0a840b9ee4/IPlug/VST3/IPlugVST3_Defs.h#L3-L13) egy csatorna, ezt használja a [bemenet](https://github.com/iPlug2/iPlug2/blob/d54f69050f517e43b941d88c2a170f0a840b9ee4/IPlug/VST3/IPlugVST3_ProcessorBase.h#L94) és a [hozzárendelés](https://github.com/iPlug2/iPlug2/blob/d54f69050f517e43b941d88c2a170f0a840b9ee4/IPlug/VST3/IPlugVST3.cpp#L174-L182). A [jelenlegi teszt](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/tests/host_midi_points.cpp#L69-L83) közvetlenül állítja elő a paraméterazonosítókat. A VST3 célon mindkét csatornaszámot 16-ra kell állítani, a meglévő CH1 azonosítók megőrzésével. Az elkészült bővítményen kell ellenőrizni az egyedi hozzárendeléseket, a csatornák függetlenségét és a közös effekt törlését.

*Napló* — `mapped_all`, `inputEventBuses`, `controller`, `delay_on` és `ci.json`.

### 04. Az ARP vagy a játékmód váltásakor elvész a sustain pedál

**Próba.** CC64 le, majd az ARP be- vagy kikapcsolása. Csak ezután ütök le és engedek fel egy új hangot, a pedál közben végig lent van. Ugyanezt kipróbáltam Poly → Mono váltással. Az amplitúdó lecsengése 1 ms, az ARP Hold ki van kapcsolva.

**Eredmény.** A váltás után az új hang elhallgat, a csúcs nulla. Váltás nélkül a normál hang 0,028236, az ARP 0,038855 csúccsal tovább szól. A CC64 ismételt elküldése visszaállítja a működést. A próba az átkapcsolás után induló hangot vizsgálja, így a régi, reteszelt hangok szándékos törlése nem magyarázza az eredményt.

**Ok és javítás.** Az [ARP váltáskor és törléskor](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/midi/Arpeggiator.h#L15-L26) minden csatornán felengedi a pedált, majd törli a belső állapotát. A [módváltás](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/plugin/SAWSTAR.cpp#L198-L204) is ezt használja. A fizikai pedál állapotát külön kell tartani a lezárandó hangoktól. Az új játékmódhoz a pedál aktuális állapotát kell továbbítani. A CC121, a pánik és az újrainicializálás maradjon külön eset. Ellenőrzéskor az új hangnak a tényleges pedálfelengedésig kell szólnia.

*Napló* — `pedal_case=0..4`, `one_toggle_or_voice_change_case=0..3`.

### 05. MIDI-túlcsorduláskor elvész az aftertouch visszaengedése

**Próba.** A modulációs mátrix első útvonala Channel Pressure → Amp Level, −100%. Teljes nyomás után egy 2048 mintás blokkba egymást követő, különböző mintapozíciókra 1024, 1025 vagy 1536 nyomásértéket tettem. Az utolsó mindig nulla. A következő hangot csak a blokk és további 16 000 minta után indítottam.

| Nyomásértékek a blokkban | Következő hang csúcsa | Megismételt nulla után |
|---|---|---|
| 1024 | 0,02962047 | 0,02734171 |
| 1025 | 0,000000212 | 0,02734171 |
| 1536 | 0,000000212 | 0,02734171 |

A 1024 → 1025 határ átlépése **102,91 dB** csökkenést okozott. A hatás a modulációs beállítástól függ. A CC121 szintén helyreállítja a hangerőt. A túlcsorduló blokk hangjainak biztonsági eldobása szándékos, itt a későbbi, új hang is érintett.

**Ok és javítás.** A [sor helyreállítása](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/midi/BlockMidiQueue.h#L51-L83) megőrzi a pitch bendet, a CC1-et és a CC121-et. A `0xD0` kimarad, miközben a [motorban a nyomás](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/engine/Synth.cpp#L183-L185) tovább él. A végső csatornanyomást csatornánként és az eredeti mintapozícióval kell visszajátszani. Tesztelendő a CC121 előtti és utáni, azonos időpontra érkező és következő blokkra átnyúló érték is.

*Napló* — `pressure_points`, `pressure_cc121_points`.

### 06. Az érvénytelenként jelölt tempó megváltoztatja az ARP és a delay időzítését

**Próba.** A [VST3 tempóérvényességi jelzője](https://github.com/steinbergmedia/vst3_pluginterfaces/blob/4f547e8e102b47de4a8b8aaf343c73b700786372/vst/ivstprocesscontext.h#L108-L135) ki van kapcsolva. A fogadóprogram által ilyenkor nem garantált mezőbe külön futásoknál 0, 60, 120 és 240 került. Az ARP és a delay osztása egyaránt negyedhang.

| A nem érvényes mező tartalma | ARP első három hangindítása, ha belefér az ablakba | Első visszhang 100% wet beállítással |
|---|---|---|
| 0 | 33, 24 032, 48 032 | 24 033 |
| 60 | 33, 48 032 | 48 033 |
| 120 | 33, 24 032, 48 032 | 24 033 |
| 240 | 33, 12 032, 24 032 | 12 033 |

A [dokumentált alapérték](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/docs/DELAY.md#L7-L12) hiányzó tempónál 120 BPM. A két szélső érték négyszeres eltérést okozott az ismétlési időben. Érvényes tempójelnél a negyedek üteme helyes volt.

**Ok és javítás.** Az [iPlug2 időadat-átvétele](https://github.com/iPlug2/iPlug2/blob/d54f69050f517e43b941d88c2a170f0a840b9ee4/IPlug/VST3/IPlugVST3_ProcessorBase.cpp#L251-L270) feltétel nélkül olvassa a tempót. Az [ARP](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/midi/Arpeggiator.h#L29-L35) és a [delay](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/dsp/Effects/Delay.h#L24-L28) csak az értéket vizsgálja. A VST3 átalakításkor ellenőrizni kell a `kTempoValid` bitet és a pozitív, véges számot. Hiányzó kontextus esetére is legyen külön próba. A szinkronizált LFO ugyanebből a forrásból kapja a tempót, ennek kimenetét külön nem mértem.

*Napló* — `tempo_flag`, `block_control`.

### 07. A CC121 idő előtt megszakít egy fizikailag tartott ARP-hangot

**Próba és eredmény.** 120 BPM, egy negyed, 100% Gate, 1 ms Release. A 4096. mintán CC121 érkezik, miközben a MIDI 60 továbbra is le van nyomva. A 8192–16 383. mintán a kontrolljel csúcsa 0,0296205, a vezérlőnullázás után pontosan nulla. A következő ütemlépés újra szól. A novemberi A4 megfigyelése a két kész VST3-on is igazolható.

**Ok és javítás.** Az [ARP](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/midi/Arpeggiator.h#L61-L67) a fizikailag lenyomott gyökeret megőrzi, mégis leállítja az azonos csatornán generált aktív hangot. A CC121 kezelésekor az aktív lépés forrását kell vizsgálni. A lenyomott gyökér és a csak pedállal vagy Hold funkcióval megőrzött hang külön eset. A megmaradó lépés ne induljon újra, és a következő lépés fázisa se változzon meg.

*Napló* — `arp_gate100_cc121`.

### 08. Nagyon halk VST3-leütésből felengedés lesz

**Próba és eredmény.** A VST3 lebegőpontos leütési erősségénél a 0,005 pozitív, szabályos érték. Az első hang így teljesen néma. Az 1/127 érték már 0,0003825 csúcsot ad. Ha az első, 0,8 erősségű hang még le van nyomva és azonos magasságra újabb 0,005-ös Note On érkezik, az előző hang is elnémul. Ez főként finom felbontású vagy skálázott VST3-eseményeket érint. A szokásos hétbites MIDI legkisebb pozitív lépése működött.

**Ok és javítás.** A [VST3 velocity](https://github.com/steinbergmedia/vst3_pluginterfaces/blob/4f547e8e102b47de4a8b8aaf343c73b700786372/vst/ivstevents.h#L43-L50) a [szorzás](https://github.com/iPlug2/iPlug2/blob/d54f69050f517e43b941d88c2a170f0a840b9ee4/IPlug/VST3/IPlugVST3_ProcessorBase.cpp#L82-L86) után [egész számra csonkolódik](https://github.com/iPlug2/iPlug2/blob/d54f69050f517e43b941d88c2a170f0a840b9ee4/IPlug/IPlugMidi.h#L145-L153). A [nullás Note On](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/midi/Arpeggiator.h#L43-L54) felengedést jelent. Pozitív bemenethez legalább 1-es erősséget kell rendelni. A valódi nullát és a Note Off eseményt külön kell ellenőrizni.

*Napló* — `velocity`, `second_velocity`.

### 09. Elavult presetkijelöléssel átnevezhető vagy archiválható egy újabb változat

**Próba.** Két külön presetkönyvtár-objektum ugyanazt az ideiglenes mappát használja. Az első kiválasztja a −40 dB kimenetű fájlt. A második szabályosan felülírja −4 dB-re. Az első az eredeti kijelöléssel próbál menteni, átnevezni vagy törölni. A három eset külön fájlokon futott.

**Eredmény.** Az elavult mentés helyesen hibát jelez. Az átnevezés a −4 dB-es változatot mozgatja át, törléskor ez a változat kerül a `.deleted` fájlba. Az eredeti név mindkét esetben eltűnik a könyvtárból. A változatok visszaállíthatók. A próba a főág tényleges fájlkezelőjét használta, képernyőn megnyitott szerkesztő nélkül.

**Ok és javítás.** A [mentés](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/presets/UserPresets.cpp#L329-L351) zárolva ellenőrzi a várt tartalmat. Az [átnevezés és archiválás](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/presets/UserPresets.cpp#L310-L327) csak az útvonalat veszi át. A [törlési megerősítés](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/gui/Controls/PresetBrowser.h#L59-L62) általános kérdést tesz fel, az [átnevezés](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/gui/Controls/PresetBrowser.h#L125) sem ellenőrzi a kiválasztás óta eltelt változásokat. A kiválasztott fájl tartalmát vagy ujjlenyomatát a művelet előtt zárolva újra kell ellenőrizni. Eltéréskor új kijelölést kell kérni. A megerősítés jelenítse meg a pontos fájlnevet.

*Napló* — `presets.log / stale_save_rejected`, `stale_rename`, `stale_archive`.

### 10. A csomaghoz mellékelt telepítési útmutató téves verziókra utal

A kiadott és a fejlesztői Windows x64 kézi ZIP-ben az [angol szöveg](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/docs/INSTALLATION.md#L3-L6) 1.2.1-et nevez aktuálisnak, az 1.2.2-t előkészületben lévőnek. A [magyar rész](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/docs/INSTALLATION.md#L18-L22) 1.2.0-hoz tartozónak mondja magát, a [PDF-eknél](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/docs/INSTALLATION.md#L66-L69) pedig 1.2.1-rc1 szerepel. A két archívum nyilvántartása 1.2.2. Mindkét ZIP sértetlen, mind a 28 jegyzett fájl ellenőrzőösszege egyezett, és hét-hét helyi Markdown-hivatkozás célja megtalálható volt. A verziószövegeket a következő csomagolás előtt közös adatforrásból kell előállítani vagy verziófüggetlenné tenni. Az ellenőrzés a létrehozott archívumban mindkét nyelvet vizsgálja.

*Napló* — `packages.log`.

## Hat további kockázat és eldöntendő viselkedés

### R1. Presetváltás közben kevert állapot juthat a motorba

A korábbi audit G1 pontjához a [szerkesztő íróciklusát](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/plugin/SAWSTAR.cpp#L115-L125), az [audioblokk vezérlését](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/plugin/SAWSTAR.cpp#L195-L206) és a [tényleges motort](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/plugin/EngineControls.h#L9-L18) használtam. A tesztprogram a host és a kezelőfelület hívásait helyettesíti. A próba két előre meghatározott ponton szakítja meg a beállítások írását vagy olvasását.

- A hangszín −60 dB kimenettel, teljes OSC1 szinttel szól. A cél −6 dB, nulla OSC1. Ha a blokk az első paraméter átírása után fut, a csúcs 0,104649. Teljes váltás után ugyanabban az 512 mintás ablakban 0,004034, váltás nélkül 0,000274. A köztes kimenet a teljes váltás csúcsának közel 26-szorosa. A két végállapot extrém tesztbeállítás.
- Ha a preset a két VoiceMode-olvasás között vált, a blokk eleje Poly módot, a motor már Mono módot lát. A függőben maradt törlés a következő blokkban elengedi a közben leütött hangot. A későbbi csúcs nulla, a váltás befejezése után indított kontrollnál 0,072844.

**Következő lépés.** Egy kész paraméterkészletet és a hozzá tartozó törlési jelzést együtt kell átadni egy blokk határán. A módot ugyanabból a példányból kell olvasni. A megoldás az audioszálon ne várjon a szerkesztőre. A valós előforduláshoz célzott, nyitott szerkesztős mérés kell. *Bizonyíték* — `callback.log`, `make_callback.py`, `callback_probe.cpp`.

### R2. A lejátszás megállítása és az ARP kikapcsolása ugyanabban a blokkban

Lejátszás közben tartott MIDI 60, ARP bekapcsolva. Önálló megállításkor vagy egy blokkal későbbi kikapcsoláskor a hosszabb távú csúcs nulla. Ha ugyanabban a blokkban áll meg a lejátszás és kapcsol ki az ARP, a hang újra megszólal, és 0,028182 csúccsal tart a felengedésig. Az [átkapcsolási ág](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/midi/Arpeggiator.h#L21-L35) helyreállítja a lenyomott hangot, majd az új, kikapcsolt állapot alapján kihagyja a megállási törlést. A [két szabály](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/docs/ARPEGGIATOR.md#L10-L32) együttes elsőbbségét rögzíteni kell. A lejátszás megállításakor a korábbi ARP-frázis lezárását javaslom. Megállított állapotban az új leütések továbbra is működjenek. *Napló* — `transport_stop_arp_off_case=0..2`.

### R3. Sűrű ARP-eseményeknél elfogyhat a feldolgozási idő

Azonos gépen, egymás után futott a négy mérés. A 48 kHz-es, 64 mintás blokk ideje 1,333 ms. Harminckét tartott alaphang mellé azonos blokkon belül összesen 1024 váltakozó Note On és Note Off esemény jött, vagyis még éppen a sor kapacitásán belül maradtunk. Hét bemelegítő blokk után 35 alkalommal közvetlenül a VST3 `process` hívást mértem.

| Változat és mintatípus | ARP kikapcsolva, medián | ARP bekapcsolva, medián | ARP bekapcsolva, 95. percentilis | Időkeret felett, ARP be |
|---|---|---|---|---|
| Főág, 32 bit | 0,752 ms | 2,147 ms | 2,375 ms | 35/35 |
| Főág, 64 bit | 0,753 ms | 2,149 ms | 2,350 ms | 35/35 |
| Kiadott, 32 bit | 0,739 ms | 2,139 ms | 2,299 ms | 35/35 |
| Kiadott, 64 bit | 0,737 ms | 2,144 ms | 2,278 ms | 35/35 |

A főág 32 bites ARP-próbáján 64 eseménynél 0,189 ms, 256-nál 0,580 ms, 512-nél 1,102 ms volt a medián. Az [eseményenkénti újraépítés](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/midi/Arpeggiator.h#L43-L65) végigjárja a [teljes billentyűtáblát és rendez](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/midi/Arpeggiator.h#L85-L95). Azonos mintapozícióra eső eseményeknél a felesleges munkát érdemes csökkenteni, az eseménysorrend, a Hold-csere és az oktávok megőrzésével. Ez szintetikus terhelés. A mérésből nem számítható ki egy konkrét DAW-projekt hangkimaradásának gyakorisága. *Napló* — `stress`.

### R4. Üres vagy csak ismeretlen rekordot tartalmazó projektállapot visszaállítja a paramétereket

A szabályos v1 fejléccel, de nulla hosszú tartalommal, illetve csak egy 1002-es azonosítójú ismeretlen rekorddal végzett betöltés sikeres választ adott. A korábban −30 dB-re állított kimenet visszaolvasva −12 dB lett. Ez egyetlen paraméter változása, a teljes kimeneti jelszintre nem jelent automatikusan 18 dB-es ugrást. Egy ismert rekordos részleges állapot megtartotta a −30 dB-t. A főág a csonkolt adatsort és a hibás bypass értéket elutasította.

A [hostdekóder](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/plugin/State.cpp#L44-L75) alapértékkel pótolja a hiányokat, az [önálló preset](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/plugin/State.cpp#L77-L86) legalább egy ismert hangparamétert kér. Az [előre kompatibilis olvasás](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/docs/PARAMETERS.md#L46-L59) szándékos. Dönteni kell, mit tegyen a program, ha semmilyen hangparamétert nem ismer fel. A jelenlegi hang megőrzését javaslom az ilyen esetekben, a régi részleges állapotok megtartásával. *Napló* — `state_case=2..9`, különösen a mindkét változaton összevethető 7–9.

### R5. Importáláskor elveszhetnek egy későbbi verzió adatai a könyvtári példányból

Két tesztfájl az ismert 93 paraméteren túl egy-egy 500-as azonosítójú rekordot tartalmazott, eltérő értékkel. A főág az egyiket duplikátumnak minősítette. Az azonos beállítású másolatok engedélyezése után a két 1144 bájtos forrásból két egymással azonos, 1132 bájtos fájl lett. Az eredetik sértetlenek, az ismert hangparaméterek változatlanok.

A [dokumentált másolás](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/docs/USER_PRESETS.md#L47-L51) közben az [import](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/presets/UserPresets.cpp#L257-L300) az aktuális beállításokat olvassa be, majd a [mentés](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/presets/UserPresets.cpp#L69-L74) újrakódolja azokat. Ez ma a saját ismert hangoknál nem okozott eltérést. Újabb fájlból importálva érdemes megőrizni az ellenőrzött eredeti rekordokat, vagy érthető figyelmeztetést adni az átalakítás előtt. *Napló* — `presets.log / future_id`, `managed_equal`.

### R6. A képernyőbillentyű elsötétülhet egy még szóló hang alatt

A képernyőbillentyűzetet a próbában egyszerű állapotmodell helyettesítette. Két azonos Note On után egyetlen Note Off érkezik. A [motor](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/engine/Synth.cpp#L361-L365) még lenyomott hangot jelez. Az [iPlug2 időzítője](https://github.com/iPlug2/iPlug2/blob/d54f69050f517e43b941d88c2a170f0a840b9ee4/IPlug/IPlugAPIBase.cpp#L142-L154) a nyers üzenetet az OnIdle előtt továbbítja. A [billentyűvezérlő](https://github.com/iPlug2/iPlug2/blob/d54f69050f517e43b941d88c2a170f0a840b9ee4/IGraphics/Controls/IVKeyboardControl.h#L204-L217) erre kikapcsolja a kiemelést. A [SAWSTAR összehasonlítása](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/src/plugin/SAWSTAR.cpp#L270-L279) nem küld új állapotot, mert szerinte a hang változatlanul le van nyomva. A modellben `synth_held=1`, `idle_cache=1`, `lit=0`. Valódi ablakban ellenőrizendő. Egységesen a motor összesített billentyűállapotából célszerű frissíteni a kijelzést. *Napló* — `callback.log / keyboard_model`.

## Két már javított hiba a nyilvános kiadáshoz képest

| Ellenőrzés | Kiadott 1.2.2 | Fejlesztői főág |
|---|---|---|
| Kitartott hang, amplitúdó Sustain 1 → 0 → 1 | Néma maradt | A csúcs 0,039051-re tért vissza |
| Érvényes állapot, a rövid utolsó olvasás `kResultFalse` értéket ad és közli a beolvasott bájtokat | A betöltést elutasította | A mentett bypass visszaállt, a hang néma |
| Ugyanez sikeres rövid olvasással | Sikeres választ adott, de a bypass elveszett, a hang szólt | A mentett bypass értéke 1 maradt, kimenet nulla |

A visszatöltés a [#156](https://github.com/RobCZart82/SAWSTAR/pull/156), a kitartott hang a [#157](https://github.com/RobCZart82/SAWSTAR/pull/157) javítását ellenőrzi a fenti esetekre. A kísérlet a bővítmény saját elmentett állapotára vonatkozik. *Napló* — `held_sustain_1_0_1`, `state_case=0..1`.

## Ellenőrzési háttér és korlátok

- **GitHub.** A vizsgált főági revízión négy push munkafolyamat mind a 11 feladata sikeres volt. [Windows](https://github.com/RobCZart82/SAWSTAR/actions/runs/45874439116), [macOS](https://github.com/RobCZart82/SAWSTAR/actions/runs/45874438867), [kódminőség](https://github.com/RobCZart82/SAWSTAR/actions/runs/45874438928), [munkafolyamatok](https://github.com/RobCZart82/SAWSTAR/actions/runs/45874438948). A [Windows x64 VST3 feladatban](https://github.com/RobCZart82/SAWSTAR/actions/runs/45874439116/job/140097837398) 183/183 ellenőrzés és 47/47 VST3-validatorpróba sikerült. Ezek mellett a fenti célzott esetek továbbra is előjöttek.
- **Helyi forráspróbák.** Külön főági példányban Premium Production és hosszú lecsengési tesztek, Release fordítás. A bővítmény saját fordítása ki volt kapcsolva, a natív próbákhoz a GitHub elkészült VST3 fájljait használtam. LLVM-MinGW alatt a DaisySP `RAND_MAX` hibája miatt a fordításkor betöltöttem a `cstdlib` fejlécet. A 287 fordítási lépés elkészült. Az első CTest-futás 180/182. A két kivétel, `premium_rc_packaging_contract` és `dispatch_target_source_preflight` ideiglenes Git-tár inicializálásánál állt meg. Az elsőnél a napló hiányzó `GIT_CONFIG_VALUE_0` értéket jelzett. Közvetlenül futtatva mindkét tesztprogram 9/9 próbája sikerült. Egyetlen teljes 182/182 helyi futást nem igazoltam.
- **Kontrollok.** Mindkét VST3 mindkét pontossággal megfelelt a 93 paraméter 11-11 beállításának és mind a 159 felsorolt egész vagy választóérték szöveges oda-vissza alakításának. A legnagyobb paramétereltérés 1,82 × 10⁻¹¹ volt. 120 BPM és változatlan beállítások mellett a 32, 64, 128, 256, 512, 1024, 2048 mintás blokkok ugyanazokat az ARP-indulási időket adták.
- **Gyári hangok.** A főág 30 gyári beállítását mindkét VST3-on, mindkét mintatípussal kipróbáltam. A GUI-méret és a hangbeállítások visszaolvashatók voltak. A közvetlen paraméterezés, a mentett állapot és az ismételt betöltés sztereó kimenete a mért felbontásban egyezett. A próba MIDI 60, 4096 minta lenyomva, 4096 minta felengedve, 48 kHz. A 64 bites hostpufferből az összehasonlításhoz 32 bites minták készültek. Ez nem igazol bitazonosságot 64 bites felbontásban. A [korábbi Triangle/Sine K1 eltérés](https://github.com/RobCZart82/SAWSTAR/blob/c41c5c8c4e1005742668d935c680c3fe2ee88f27/docs/RELEASE_NOTES_1.2.2.md#L22-L26) oka továbbra is nyitott.
- **Határok.** Nem futott interaktív REAPER- vagy más DAW-próba, valódi pedálos játék, képernyős ellenőrzés, hallgatási teszt, telepítő vagy eltávolító. A macOS és Windows ARM64 működéséről itt csak CI-adat áll rendelkezésre. A forrásfájlok, a meglévő projektek és a felhasználói presetek érintetlenek maradtak. Nem készült commit, PR vagy kiadás.
