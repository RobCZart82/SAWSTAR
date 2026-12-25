# A 2026. december 21-i SAWSTAR-audit mérési naplói

[A reprodukciók és a javítás feltételei](DEVELOPMENT_LOG_2026_12_21_FUNCTIONAL_AUDIT.md) a főági `c41c5c8` és a kiadott `cd8785f` változatra vonatkoznak.
A main és stable előtag a két Windows x64 VST3-at, a 32 és 64 utótag a mintapuffer pontosságát azonosítja.
A naplókban a nulla VST3 eredménykód sikert jelent. A hibát megismétlő próba sikere nem igazol javítást.

## Mérőprogramok

Az [eredeti mérőprogramok, naplók és futtatási útmutató](measurements/SAWSTAR-audit-2026-12-21-evidence.zip) ZIP-archívumának SHA-256 értéke
`ec8bfa4ec00689202cdd56ad8609ccf10ee9f2bf93e1d44f1f6113a4ab544ad4`.
Az alábbi kivonat a ZIP belső ellenőrzőösszegeivel összevetett naplókból készült.

Kibontás után a csomag könyvtárában ellenőrizd a fájlokat a
`SHA256SUMS.txt` alapján (macOS alatt `shasum -a 256 -c SHA256SUMS.txt`).
A `python3 -B check_results.py` a korábbi naplókat ellenőrzi, beleértve a
reprodukált hibákat is. A sikeres futás nem igazolja a javításokat.
Új méréshez külön munkamappában kövesd a `README.txt` fordítási és futtatási
lépéseit. A Windows x64 VST3-ak, az SDK és a fordító külön szükségesek.

## Esetkódok

overlap_case    0 váltás nélkül, 1 Mono, 2 Mono a régi felengedés nélkül, 3 CC120, 4 CC123, 5 Legato

id_control      0 idegen felengedés, 1 eltérő új hangmagasság, 2 ARP-leállítás utáni azonos hangmagasság

automation_mode 1 impulzus, 2 egyetlen lelépés a 384. mintán, 3 bontott impulzus, 4 bontott változatlan kontroll

pedal_case      0 normál játék, 1 ki-be-ki, 2 ugyanez ismételt CC64-gyel, 3 ARP végig be, 4 be-ki-be

one_toggle_or_voice_change_case    0 ARP be, 1 ARP ki, 2 Poly → Mono ARP nélkül, 3 Poly → Mono ARP mellett

transport_stop_arp_off_case       0 csak Stop, 1 egyidejű, 2 ARP kikapcsolása egy blokkal később

state_case      0–1 mentett bypass, 2 üres fejléc, 3 csak ismeretlen, 4 egy ismert, 5 csonkolt, 6 hibás bypass, 7–9 ismét a 2–4 más rövid olvasási válasszal. A result=0 a VST3 sikeres visszajelzése.

handover        0 régi hangszín, 1 teljes váltás, 2 váltás közbeni feldolgozás

old_editor      0 a host régi felengedése, 1 a képernyőbillentyű régi felengedése

## validation.log

```text
GitHub main c41c5c8c4e1005742668d935c680c3fe2ee88f27 11 successful jobs
main32 reproduced; delta_dB=-102.91 median_us 2147.30 over_budget 35/35 factory=30
main64 reproduced; delta_dB=-102.91 median_us 2149.30 over_budget 35/35 factory=30
stable32 reproduced; delta_dB=-102.91 median_us 2138.90 over_budget 35/35 factory=30
stable64 reproduced; delta_dB=-102.91 median_us 2144.00 over_budget 35/35 factory=30
Preset, callback, keyboard model and package observations verified.
This is a characterization check, not a pass criterion for a fixed build.
```

## main32.log

```text
build=main plugin=SAWSTAR sampleRate=48000 bits=32 stereo
latency=32 native=93 cc_params=130 bypass_params=0
mapped_all=130/2080 unique=130
inputEventBuses=1 channels=1 params=223 tailSamples=18240000
controller=1 ch1=>65539 mapped=1/16
controller=64 ch1=>65602 mapped=1/16
controller=120 ch1=>65658 mapped=1/16
controller=121 ch1=>65659 mapped=1/16
controller=123 ch1=>65661 mapped=1/16
controller=128 ch1=>65666 mapped=1/16
controller=129 ch1=>65667 mapped=1/16
State bytes=1148 first16=53415753544152000100000068040000
control_peak=0.0386347882
velocity=0.0049999999 first_peak=0
velocity=0.0078740157 first_peak=0.000382522674
velocity=0.0099999998 first_peak=0.000382522674
velocity=0.80000001 first_peak=0.0386347882
second_velocity=0.0049999999 original_still_held_peak=0
second_velocity=0.0078740157 original_still_held_peak=0.00029210886
second_velocity=0.80000001 original_still_held_peak=0.0295029953
tempo_flag=0 tempo_field=0 arp_onsets_samples=33,24032,48032,
tempo_flag=0 tempo_field=60 arp_onsets_samples=33,48032,
tempo_flag=1 tempo_field=60 arp_onsets_samples=33,48032,
tempo_flag=0 tempo_field=120 arp_onsets_samples=33,24032,48032,
tempo_flag=1 tempo_field=120 arp_onsets_samples=33,24032,48032,
tempo_flag=0 tempo_field=240 arp_onsets_samples=33,12032,24032,36032,48032,
tempo_flag=1 tempo_field=240 arp_onsets_samples=33,12032,24032,36032,48032,
pressure_points=0 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pressure_points=1024 next_note_peak=0.0296204668 after_extra_pressure0_peak=0.0273417085
pressure_points=1025 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pressure_points=1536 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pedal_case=0 after_noteoff_peak=0.0282360576 pedal_up_peak=0
pedal_case=1 after_noteoff_peak=0 pedal_up_peak=0
pedal_case=2 after_noteoff_peak=0.0282360576 pedal_up_peak=0
pedal_case=3 after_noteoff_peak=0.0388549343 pedal_up_peak=0
pedal_case=4 after_noteoff_peak=0 pedal_up_peak=0
held_sustain_1_0_1 peaks=0.0390449762 0 0.039051339
set_bypass1_result=0 stored_tail=1 output_peak=0
delay_on=0 cc120=1 tail_after_4096_peak=0
delay_on=1 cc120=0 tail_after_4096_peak=0.0183750298
delay_on=1 cc120=1 tail_after_4096_peak=0.0183750298
arp_gate100_cc121=0 held_mid_peak=0.0296204668 held_next_peak=0.0383047946
arp_gate100_cc121=1 held_mid_peak=0 held_next_peak=0.0384251215
transport_stop_arp_off_case=0 post_stop_peak=0 after_key_up_peak=0
transport_stop_arp_off_case=1 post_stop_peak=0.0281824935 after_key_up_peak=0
transport_stop_arp_off_case=2 post_stop_peak=0 after_key_up_peak=0
automation_mode=1 first_diff_from_unautomated=-1 max_abs_diff=0
automation_mode=2 first_diff_from_unautomated=32 max_abs_diff=0.0243827906
automation_mode=3 first_diff_from_unautomated=160 max_abs_diff=0.0141012948
automation_mode=4 first_diff_from_unautomated=-1 max_abs_diff=0
state_case=0 result=0 gain_before=-30 gain_after=-30 stored_tail=1 peak=0
state_case=1 result=0 gain_before=-30 gain_after=-30 stored_tail=1 peak=0
state_case=2 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=3 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=4 result=0 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.00523223076
state_case=5 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=6 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=7 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=8 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=9 result=0 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.00523223076
overlap_case=0 before_old_off=0.0324853361 while_11_held=0.0277025849 after_11_off=0
overlap_case=1 before_old_off=0.0326038972 while_11_held=0 after_11_off=0
overlap_case=2 before_old_off=0.0326038972 while_11_held=0.0277194232 after_11_off=0
overlap_case=3 before_old_off=0.0327224024 while_11_held=0 after_11_off=0
overlap_case=4 before_old_off=0.0326038338 while_11_held=0 after_11_off=0
overlap_case=5 before_old_off=0.0326038972 while_11_held=0 after_11_off=0
tempo_flag=0 tempo_field=0 wet_delay_first_echo_sample=24033
tempo_flag=0 tempo_field=60 wet_delay_first_echo_sample=48033
tempo_flag=0 tempo_field=120 wet_delay_first_echo_sample=24033
tempo_flag=0 tempo_field=240 wet_delay_first_echo_sample=12033
one_toggle_or_voice_change_case=0 while_pedal_down=0
one_toggle_or_voice_change_case=1 while_pedal_down=0
one_toggle_or_voice_change_case=2 while_pedal_down=0
one_toggle_or_voice_change_case=3 while_pedal_down=0
param_points=1023 processor_diffs=0 max_abs=1.8189894e-11 controller_diffs=0 max_abs=1.8189894e-11
enum_and_int_states=159 wrong_roundtrips=0 parse_errors=0
id_control=0 after_event_peak=0
id_control=1 after_event_peak=0.0277108625
id_control=2 after_event_peak=0
block_control=32 arp_onsets_samples=33,24032,48032,
block_control=64 arp_onsets_samples=33,24032,48032,
block_control=128 arp_onsets_samples=33,24032,48032,
block_control=256 arp_onsets_samples=33,24032,48032,
block_control=512 arp_onsets_samples=33,24032,48032,
block_control=1024 arp_onsets_samples=33,24032,48032,
block_control=2048 arp_onsets_samples=33,24032,48032,
pressure_cc121_points=1024 next_note_peak=0.0296204668 after_cc121_peak=0.0273417085
pressure_cc121_points=1025 next_note_peak=2.11862073e-07 after_cc121_peak=0.0273417085
pressure_cc121_points=1536 next_note_peak=2.11862073e-07 after_cc121_peak=0.0273417085
stress arp=0 events=0 roots=32 frames=64 median_us=640.70 p95_us=661.10 over_budget=0/35
stress arp=0 events=64 roots=32 frames=64 median_us=654.70 p95_us=730.00 over_budget=0/35
stress arp=0 events=256 roots=32 frames=64 median_us=678.10 p95_us=767.70 over_budget=0/35
stress arp=0 events=512 roots=32 frames=64 median_us=697.30 p95_us=706.80 over_budget=0/35
stress arp=0 events=1024 roots=32 frames=64 median_us=751.60 p95_us=790.90 over_budget=0/35
stress arp=1 events=0 roots=32 frames=64 median_us=56.70 p95_us=57.80 over_budget=0/35
stress arp=1 events=64 roots=32 frames=64 median_us=189.10 p95_us=195.40 over_budget=0/35
stress arp=1 events=256 roots=32 frames=64 median_us=580.00 p95_us=594.60 over_budget=0/35
stress arp=1 events=512 roots=32 frames=64 median_us=1101.60 p95_us=1145.20 over_budget=0/35
stress arp=1 events=1024 roots=32 frames=64 median_us=2147.30 p95_us=2375.30 over_budget=35/35
```

## main64.log

```text
build=main plugin=SAWSTAR sampleRate=48000 bits=64 stereo
latency=32 native=93 cc_params=130 bypass_params=0
mapped_all=130/2080 unique=130
inputEventBuses=1 channels=1 params=223 tailSamples=18240000
controller=1 ch1=>65539 mapped=1/16
controller=64 ch1=>65602 mapped=1/16
controller=120 ch1=>65658 mapped=1/16
controller=121 ch1=>65659 mapped=1/16
controller=123 ch1=>65661 mapped=1/16
controller=128 ch1=>65666 mapped=1/16
controller=129 ch1=>65667 mapped=1/16
State bytes=1148 first16=53415753544152000100000068040000
control_peak=0.0386347882
velocity=0.0049999999 first_peak=0
velocity=0.0078740157 first_peak=0.000382522674
velocity=0.0099999998 first_peak=0.000382522674
velocity=0.80000001 first_peak=0.0386347882
second_velocity=0.0049999999 original_still_held_peak=0
second_velocity=0.0078740157 original_still_held_peak=0.00029210886
second_velocity=0.80000001 original_still_held_peak=0.0295029953
tempo_flag=0 tempo_field=0 arp_onsets_samples=33,24032,48032,
tempo_flag=0 tempo_field=60 arp_onsets_samples=33,48032,
tempo_flag=1 tempo_field=60 arp_onsets_samples=33,48032,
tempo_flag=0 tempo_field=120 arp_onsets_samples=33,24032,48032,
tempo_flag=1 tempo_field=120 arp_onsets_samples=33,24032,48032,
tempo_flag=0 tempo_field=240 arp_onsets_samples=33,12032,24032,36032,48032,
tempo_flag=1 tempo_field=240 arp_onsets_samples=33,12032,24032,36032,48032,
pressure_points=0 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pressure_points=1024 next_note_peak=0.0296204668 after_extra_pressure0_peak=0.0273417085
pressure_points=1025 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pressure_points=1536 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pedal_case=0 after_noteoff_peak=0.0282360576 pedal_up_peak=0
pedal_case=1 after_noteoff_peak=0 pedal_up_peak=0
pedal_case=2 after_noteoff_peak=0.0282360576 pedal_up_peak=0
pedal_case=3 after_noteoff_peak=0.0388549343 pedal_up_peak=0
pedal_case=4 after_noteoff_peak=0 pedal_up_peak=0
held_sustain_1_0_1 peaks=0.0390449762 0 0.039051339
set_bypass1_result=0 stored_tail=1 output_peak=0
delay_on=0 cc120=1 tail_after_4096_peak=0
delay_on=1 cc120=0 tail_after_4096_peak=0.0183750298
delay_on=1 cc120=1 tail_after_4096_peak=0.0183750298
arp_gate100_cc121=0 held_mid_peak=0.0296204668 held_next_peak=0.0383047946
arp_gate100_cc121=1 held_mid_peak=0 held_next_peak=0.0384251215
transport_stop_arp_off_case=0 post_stop_peak=0 after_key_up_peak=0
transport_stop_arp_off_case=1 post_stop_peak=0.0281824935 after_key_up_peak=0
transport_stop_arp_off_case=2 post_stop_peak=0 after_key_up_peak=0
automation_mode=1 first_diff_from_unautomated=-1 max_abs_diff=0
automation_mode=2 first_diff_from_unautomated=32 max_abs_diff=0.0243827906
automation_mode=3 first_diff_from_unautomated=160 max_abs_diff=0.0141012948
automation_mode=4 first_diff_from_unautomated=-1 max_abs_diff=0
state_case=0 result=0 gain_before=-30 gain_after=-30 stored_tail=1 peak=0
state_case=1 result=0 gain_before=-30 gain_after=-30 stored_tail=1 peak=0
state_case=2 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=3 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=4 result=0 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.00523223076
state_case=5 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=6 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=7 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=8 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=9 result=0 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.00523223076
overlap_case=0 before_old_off=0.0324853361 while_11_held=0.0277025849 after_11_off=0
overlap_case=1 before_old_off=0.0326038972 while_11_held=0 after_11_off=0
overlap_case=2 before_old_off=0.0326038972 while_11_held=0.0277194232 after_11_off=0
overlap_case=3 before_old_off=0.0327224024 while_11_held=0 after_11_off=0
overlap_case=4 before_old_off=0.0326038338 while_11_held=0 after_11_off=0
overlap_case=5 before_old_off=0.0326038972 while_11_held=0 after_11_off=0
tempo_flag=0 tempo_field=0 wet_delay_first_echo_sample=24033
tempo_flag=0 tempo_field=60 wet_delay_first_echo_sample=48033
tempo_flag=0 tempo_field=120 wet_delay_first_echo_sample=24033
tempo_flag=0 tempo_field=240 wet_delay_first_echo_sample=12033
one_toggle_or_voice_change_case=0 while_pedal_down=0
one_toggle_or_voice_change_case=1 while_pedal_down=0
one_toggle_or_voice_change_case=2 while_pedal_down=0
one_toggle_or_voice_change_case=3 while_pedal_down=0
param_points=1023 processor_diffs=0 max_abs=1.8189894e-11 controller_diffs=0 max_abs=1.8189894e-11
enum_and_int_states=159 wrong_roundtrips=0 parse_errors=0
id_control=0 after_event_peak=0
id_control=1 after_event_peak=0.0277108625
id_control=2 after_event_peak=0
block_control=32 arp_onsets_samples=33,24032,48032,
block_control=64 arp_onsets_samples=33,24032,48032,
block_control=128 arp_onsets_samples=33,24032,48032,
block_control=256 arp_onsets_samples=33,24032,48032,
block_control=512 arp_onsets_samples=33,24032,48032,
block_control=1024 arp_onsets_samples=33,24032,48032,
block_control=2048 arp_onsets_samples=33,24032,48032,
pressure_cc121_points=1024 next_note_peak=0.0296204668 after_cc121_peak=0.0273417085
pressure_cc121_points=1025 next_note_peak=2.11862073e-07 after_cc121_peak=0.0273417085
pressure_cc121_points=1536 next_note_peak=2.11862073e-07 after_cc121_peak=0.0273417085
stress arp=0 events=0 roots=32 frames=64 median_us=646.10 p95_us=692.00 over_budget=0/35
stress arp=0 events=64 roots=32 frames=64 median_us=768.80 p95_us=811.30 over_budget=0/35
stress arp=0 events=256 roots=32 frames=64 median_us=673.90 p95_us=719.60 over_budget=0/35
stress arp=0 events=512 roots=32 frames=64 median_us=700.40 p95_us=753.50 over_budget=0/35
stress arp=0 events=1024 roots=32 frames=64 median_us=752.60 p95_us=804.90 over_budget=0/35
stress arp=1 events=0 roots=32 frames=64 median_us=56.70 p95_us=58.00 over_budget=0/35
stress arp=1 events=64 roots=32 frames=64 median_us=188.90 p95_us=195.60 over_budget=0/35
stress arp=1 events=256 roots=32 frames=64 median_us=581.10 p95_us=623.90 over_budget=0/35
stress arp=1 events=512 roots=32 frames=64 median_us=1100.20 p95_us=1218.10 over_budget=0/35
stress arp=1 events=1024 roots=32 frames=64 median_us=2149.30 p95_us=2350.30 over_budget=35/35
```

## stable32.log

```text
build=stable plugin=SAWSTAR sampleRate=48000 bits=32 stereo
latency=32 native=93 cc_params=130 bypass_params=0
mapped_all=130/2080 unique=130
inputEventBuses=1 channels=1 params=223 tailSamples=18240000
controller=1 ch1=>65539 mapped=1/16
controller=64 ch1=>65602 mapped=1/16
controller=120 ch1=>65658 mapped=1/16
controller=121 ch1=>65659 mapped=1/16
controller=123 ch1=>65661 mapped=1/16
controller=128 ch1=>65666 mapped=1/16
controller=129 ch1=>65667 mapped=1/16
State bytes=1148 first16=53415753544152000100000068040000
control_peak=0.0386347882
velocity=0.0049999999 first_peak=0
velocity=0.0078740157 first_peak=0.000382522674
velocity=0.0099999998 first_peak=0.000382522674
velocity=0.80000001 first_peak=0.0386347882
second_velocity=0.0049999999 original_still_held_peak=0
second_velocity=0.0078740157 original_still_held_peak=0.00029210886
second_velocity=0.80000001 original_still_held_peak=0.0295029953
tempo_flag=0 tempo_field=0 arp_onsets_samples=33,24032,48032,
tempo_flag=0 tempo_field=60 arp_onsets_samples=33,48032,
tempo_flag=1 tempo_field=60 arp_onsets_samples=33,48032,
tempo_flag=0 tempo_field=120 arp_onsets_samples=33,24032,48032,
tempo_flag=1 tempo_field=120 arp_onsets_samples=33,24032,48032,
tempo_flag=0 tempo_field=240 arp_onsets_samples=33,12032,24032,36032,48032,
tempo_flag=1 tempo_field=240 arp_onsets_samples=33,12032,24032,36032,48032,
pressure_points=0 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pressure_points=1024 next_note_peak=0.0296204668 after_extra_pressure0_peak=0.0273417085
pressure_points=1025 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pressure_points=1536 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pedal_case=0 after_noteoff_peak=0.0282360576 pedal_up_peak=0
pedal_case=1 after_noteoff_peak=0 pedal_up_peak=0
pedal_case=2 after_noteoff_peak=0.0282360576 pedal_up_peak=0
pedal_case=3 after_noteoff_peak=0.0388549343 pedal_up_peak=0
pedal_case=4 after_noteoff_peak=0 pedal_up_peak=0
held_sustain_1_0_1 peaks=0.0390449762 0 0
set_bypass1_result=1 stored_tail=0 output_peak=0.0386347882
delay_on=0 cc120=1 tail_after_4096_peak=0
delay_on=1 cc120=0 tail_after_4096_peak=0.0183750298
delay_on=1 cc120=1 tail_after_4096_peak=0.0183750298
arp_gate100_cc121=0 held_mid_peak=0.0296204668 held_next_peak=0.0383047946
arp_gate100_cc121=1 held_mid_peak=0 held_next_peak=0.0384251215
transport_stop_arp_off_case=0 post_stop_peak=0 after_key_up_peak=0
transport_stop_arp_off_case=1 post_stop_peak=0.0281824935 after_key_up_peak=0
transport_stop_arp_off_case=2 post_stop_peak=0 after_key_up_peak=0
automation_mode=1 first_diff_from_unautomated=-1 max_abs_diff=0
automation_mode=2 first_diff_from_unautomated=32 max_abs_diff=0.0243827906
automation_mode=3 first_diff_from_unautomated=160 max_abs_diff=0.0141012948
automation_mode=4 first_diff_from_unautomated=-1 max_abs_diff=0
state_case=0 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=1 result=0 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=2 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=3 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=4 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=5 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=6 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=7 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=8 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=9 result=0 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.00523223076
overlap_case=0 before_old_off=0.0324853361 while_11_held=0.0277025849 after_11_off=0
overlap_case=1 before_old_off=0.0326038972 while_11_held=0 after_11_off=0
overlap_case=2 before_old_off=0.0326038972 while_11_held=0.0277194232 after_11_off=0
overlap_case=3 before_old_off=0.0327224024 while_11_held=0 after_11_off=0
overlap_case=4 before_old_off=0.0326038338 while_11_held=0 after_11_off=0
overlap_case=5 before_old_off=0.0326038972 while_11_held=0 after_11_off=0
tempo_flag=0 tempo_field=0 wet_delay_first_echo_sample=24033
tempo_flag=0 tempo_field=60 wet_delay_first_echo_sample=48033
tempo_flag=0 tempo_field=120 wet_delay_first_echo_sample=24033
tempo_flag=0 tempo_field=240 wet_delay_first_echo_sample=12033
one_toggle_or_voice_change_case=0 while_pedal_down=0
one_toggle_or_voice_change_case=1 while_pedal_down=0
one_toggle_or_voice_change_case=2 while_pedal_down=0
one_toggle_or_voice_change_case=3 while_pedal_down=0
param_points=1023 processor_diffs=0 max_abs=1.8189894e-11 controller_diffs=0 max_abs=1.8189894e-11
enum_and_int_states=159 wrong_roundtrips=0 parse_errors=0
id_control=0 after_event_peak=0
id_control=1 after_event_peak=0.0277108625
id_control=2 after_event_peak=0
block_control=32 arp_onsets_samples=33,24032,48032,
block_control=64 arp_onsets_samples=33,24032,48032,
block_control=128 arp_onsets_samples=33,24032,48032,
block_control=256 arp_onsets_samples=33,24032,48032,
block_control=512 arp_onsets_samples=33,24032,48032,
block_control=1024 arp_onsets_samples=33,24032,48032,
block_control=2048 arp_onsets_samples=33,24032,48032,
pressure_cc121_points=1024 next_note_peak=0.0296204668 after_cc121_peak=0.0273417085
pressure_cc121_points=1025 next_note_peak=2.11862073e-07 after_cc121_peak=0.0273417085
pressure_cc121_points=1536 next_note_peak=2.11862073e-07 after_cc121_peak=0.0273417085
stress arp=0 events=0 roots=32 frames=64 median_us=632.80 p95_us=659.20 over_budget=0/35
stress arp=0 events=64 roots=32 frames=64 median_us=643.20 p95_us=681.30 over_budget=0/35
stress arp=0 events=256 roots=32 frames=64 median_us=665.10 p95_us=717.80 over_budget=0/35
stress arp=0 events=512 roots=32 frames=64 median_us=689.90 p95_us=712.10 over_budget=0/35
stress arp=0 events=1024 roots=32 frames=64 median_us=739.40 p95_us=780.80 over_budget=0/35
stress arp=1 events=0 roots=32 frames=64 median_us=57.10 p95_us=58.20 over_budget=0/35
stress arp=1 events=64 roots=32 frames=64 median_us=188.60 p95_us=195.90 over_budget=0/35
stress arp=1 events=256 roots=32 frames=64 median_us=582.70 p95_us=680.40 over_budget=0/35
stress arp=1 events=512 roots=32 frames=64 median_us=1109.10 p95_us=1170.80 over_budget=0/35
stress arp=1 events=1024 roots=32 frames=64 median_us=2138.90 p95_us=2298.50 over_budget=35/35
```

## stable64.log

```text
build=stable plugin=SAWSTAR sampleRate=48000 bits=64 stereo
latency=32 native=93 cc_params=130 bypass_params=0
mapped_all=130/2080 unique=130
inputEventBuses=1 channels=1 params=223 tailSamples=18240000
controller=1 ch1=>65539 mapped=1/16
controller=64 ch1=>65602 mapped=1/16
controller=120 ch1=>65658 mapped=1/16
controller=121 ch1=>65659 mapped=1/16
controller=123 ch1=>65661 mapped=1/16
controller=128 ch1=>65666 mapped=1/16
controller=129 ch1=>65667 mapped=1/16
State bytes=1148 first16=53415753544152000100000068040000
control_peak=0.0386347882
velocity=0.0049999999 first_peak=0
velocity=0.0078740157 first_peak=0.000382522674
velocity=0.0099999998 first_peak=0.000382522674
velocity=0.80000001 first_peak=0.0386347882
second_velocity=0.0049999999 original_still_held_peak=0
second_velocity=0.0078740157 original_still_held_peak=0.00029210886
second_velocity=0.80000001 original_still_held_peak=0.0295029953
tempo_flag=0 tempo_field=0 arp_onsets_samples=33,24032,48032,
tempo_flag=0 tempo_field=60 arp_onsets_samples=33,48032,
tempo_flag=1 tempo_field=60 arp_onsets_samples=33,48032,
tempo_flag=0 tempo_field=120 arp_onsets_samples=33,24032,48032,
tempo_flag=1 tempo_field=120 arp_onsets_samples=33,24032,48032,
tempo_flag=0 tempo_field=240 arp_onsets_samples=33,12032,24032,36032,48032,
tempo_flag=1 tempo_field=240 arp_onsets_samples=33,12032,24032,36032,48032,
pressure_points=0 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pressure_points=1024 next_note_peak=0.0296204668 after_extra_pressure0_peak=0.0273417085
pressure_points=1025 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pressure_points=1536 next_note_peak=2.11862073e-07 after_extra_pressure0_peak=0.0273417085
pedal_case=0 after_noteoff_peak=0.0282360576 pedal_up_peak=0
pedal_case=1 after_noteoff_peak=0 pedal_up_peak=0
pedal_case=2 after_noteoff_peak=0.0282360576 pedal_up_peak=0
pedal_case=3 after_noteoff_peak=0.0388549343 pedal_up_peak=0
pedal_case=4 after_noteoff_peak=0 pedal_up_peak=0
held_sustain_1_0_1 peaks=0.0390449762 0 0
set_bypass1_result=1 stored_tail=0 output_peak=0.0386347882
delay_on=0 cc120=1 tail_after_4096_peak=0
delay_on=1 cc120=0 tail_after_4096_peak=0.0183750298
delay_on=1 cc120=1 tail_after_4096_peak=0.0183750298
arp_gate100_cc121=0 held_mid_peak=0.0296204668 held_next_peak=0.0383047946
arp_gate100_cc121=1 held_mid_peak=0 held_next_peak=0.0384251215
transport_stop_arp_off_case=0 post_stop_peak=0 after_key_up_peak=0
transport_stop_arp_off_case=1 post_stop_peak=0.0281824935 after_key_up_peak=0
transport_stop_arp_off_case=2 post_stop_peak=0 after_key_up_peak=0
automation_mode=1 first_diff_from_unautomated=-1 max_abs_diff=0
automation_mode=2 first_diff_from_unautomated=32 max_abs_diff=0.0243827906
automation_mode=3 first_diff_from_unautomated=160 max_abs_diff=0.0141012948
automation_mode=4 first_diff_from_unautomated=-1 max_abs_diff=0
state_case=0 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=1 result=0 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=2 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=3 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=4 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=5 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=6 result=1 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.0122173931
state_case=7 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=8 result=0 gain_before=-30 gain_after=-12 stored_tail=0 peak=0.0122173931
state_case=9 result=0 gain_before=-30 gain_after=-30 stored_tail=0 peak=0.00523223076
overlap_case=0 before_old_off=0.0324853361 while_11_held=0.0277025849 after_11_off=0
overlap_case=1 before_old_off=0.0326038972 while_11_held=0 after_11_off=0
overlap_case=2 before_old_off=0.0326038972 while_11_held=0.0277194232 after_11_off=0
overlap_case=3 before_old_off=0.0327224024 while_11_held=0 after_11_off=0
overlap_case=4 before_old_off=0.0326038338 while_11_held=0 after_11_off=0
overlap_case=5 before_old_off=0.0326038972 while_11_held=0 after_11_off=0
tempo_flag=0 tempo_field=0 wet_delay_first_echo_sample=24033
tempo_flag=0 tempo_field=60 wet_delay_first_echo_sample=48033
tempo_flag=0 tempo_field=120 wet_delay_first_echo_sample=24033
tempo_flag=0 tempo_field=240 wet_delay_first_echo_sample=12033
one_toggle_or_voice_change_case=0 while_pedal_down=0
one_toggle_or_voice_change_case=1 while_pedal_down=0
one_toggle_or_voice_change_case=2 while_pedal_down=0
one_toggle_or_voice_change_case=3 while_pedal_down=0
param_points=1023 processor_diffs=0 max_abs=1.8189894e-11 controller_diffs=0 max_abs=1.8189894e-11
enum_and_int_states=159 wrong_roundtrips=0 parse_errors=0
id_control=0 after_event_peak=0
id_control=1 after_event_peak=0.0277108625
id_control=2 after_event_peak=0
block_control=32 arp_onsets_samples=33,24032,48032,
block_control=64 arp_onsets_samples=33,24032,48032,
block_control=128 arp_onsets_samples=33,24032,48032,
block_control=256 arp_onsets_samples=33,24032,48032,
block_control=512 arp_onsets_samples=33,24032,48032,
block_control=1024 arp_onsets_samples=33,24032,48032,
block_control=2048 arp_onsets_samples=33,24032,48032,
pressure_cc121_points=1024 next_note_peak=0.0296204668 after_cc121_peak=0.0273417085
pressure_cc121_points=1025 next_note_peak=2.11862073e-07 after_cc121_peak=0.0273417085
pressure_cc121_points=1536 next_note_peak=2.11862073e-07 after_cc121_peak=0.0273417085
stress arp=0 events=0 roots=32 frames=64 median_us=632.30 p95_us=676.50 over_budget=0/35
stress arp=0 events=64 roots=32 frames=64 median_us=642.60 p95_us=690.70 over_budget=0/35
stress arp=0 events=256 roots=32 frames=64 median_us=661.80 p95_us=683.10 over_budget=0/35
stress arp=0 events=512 roots=32 frames=64 median_us=688.70 p95_us=703.10 over_budget=0/35
stress arp=0 events=1024 roots=32 frames=64 median_us=736.60 p95_us=775.50 over_budget=0/35
stress arp=1 events=0 roots=32 frames=64 median_us=57.10 p95_us=58.10 over_budget=0/35
stress arp=1 events=64 roots=32 frames=64 median_us=192.20 p95_us=244.70 over_budget=0/35
stress arp=1 events=256 roots=32 frames=64 median_us=585.20 p95_us=691.30 over_budget=0/35
stress arp=1 events=512 roots=32 frames=64 median_us=1105.90 p95_us=1158.70 over_budget=0/35
stress arp=1 events=1024 roots=32 frames=64 median_us=2144.00 p95_us=2278.20 over_budget=35/35
```

## presets.log

```text
stale_save_rejected=1 actual_gain=-4 original_backup_gain=-40
stale_rename cached_gain=-40 target_gain=-4 original_path_exists=0 moved_file=Renamed.sawstar backup_gain=-40
stale_archive cached_gain=-40 target_gain=-4 original_path_exists=0 moved_file=Snapshot.sawstar.deleted backup_gain=-40
future_id=500 src_equal=0 sizes=1144,1144 imported=1 skipped=1 failed=0 duplicates=1 import_copies=1
managed_equal=1 sizes=1132,1132 known_parameters_unchanged=1 originals_exist=1
```

## callback.log

```text
handover=0 peak512=0.000274385529
handover=1 peak512=0.00403422024
handover=2 peak512=0.104649469
during_second_read=0 first_mode=1 engine_mode=1 reset_pending=0 first_peak=0.0959492251 later_peak=0.0728435069 held=1
during_second_read=1 first_mode=0 engine_mode=1 reset_pending=1 first_peak=0.0959492251 later_peak=0 held=0
old_editor=0 still_held=0 peak=0
old_editor=1 still_held=1 peak=0.0736548528
keyboard_model input_on=1 synth_held=1 idle_cache=1 lit=1
keyboard_model input_on=1 synth_held=1 idle_cache=1 lit=1
keyboard_model input_on=0 synth_held=1 idle_cache=1 lit=0
keyboard_model input_on=0 synth_held=0 idle_cache=0 lit=0
```

## packages.log

```text
main sha256 590a7c136494832544aabb2d56ae20766f9e94da156e964f78ded6c97b650b3d
version 1.2.2 commit c41c5c8c4e1005742668d935c680c3fe2ee88f27
members 29 unlisted [] listed 28
binary d43dcb09bb83cac2115df44bbe5920e69b4d3bca8411db7b16f5afe9c2921bda
docs/INSTALLATION.md 3 The current public release is 1.2.1; the 1.2.2 identity correction is in
docs/INSTALLATION.md 18 Ez az útmutató az 1.2.0 változathoz tartozik. A korábban kiadott csomagok
docs/INSTALLATION.md 20 Az 1.2.1-rc1 külön letölthető, nem publikált tesztjelölt. Csak az adott
docs/INSTALLATION.md 22 helyettesítsd a nyilvános 1.2.0 csomaggal.
docs/INSTALLATION.md 32 In maintenance builds following 1.2.0, guides and release notes retain their
docs/INSTALLATION.md 67 In this branch the English and Hungarian PDFs describe 1.2.1-rc1. The public
docs/INSTALLATION.md 68 1.2.0 release assets remain unchanged; screenshot captions identify their
relative_md_targets_checked 7 CRC_and_manifest_OK
stable sha256 c4dd16cdfb8e5d115e30cda3337ca5a69cb7931c94f3a237de8edc13b9d7954c
version 1.2.2 commit cd8785fb428bb94ff3fc1a62381c5294bf01c848
members 29 unlisted [] listed 28
binary 2e5d07c3be91ee5c2ee7e359b4cd8e3ceddc3e4108bb68509bf762937b3b9b9c
docs/INSTALLATION.md 3 The current public release is 1.2.1; the 1.2.2 identity correction is in
docs/INSTALLATION.md 18 Ez az útmutató az 1.2.0 változathoz tartozik. A korábban kiadott csomagok
docs/INSTALLATION.md 20 Az 1.2.1-rc1 külön letölthető, nem publikált tesztjelölt. Csak az adott
docs/INSTALLATION.md 22 helyettesítsd a nyilvános 1.2.0 csomaggal.
docs/INSTALLATION.md 32 In maintenance builds following 1.2.0, guides and release notes retain their
docs/INSTALLATION.md 67 In this branch the English and Hungarian PDFs describe 1.2.1-rc1. The public
docs/INSTALLATION.md 68 1.2.0 release assets remain unchanged; screenshot captions identify their
relative_md_targets_checked 7 CRC_and_manifest_OK
```

## mainfactory32.log

```text
build=main plugin=SAWSTAR sampleRate=48000 bits=32 stereo
preset=init snapshot=1 peak=0.038252264 recall_max=0 params_max=0
preset=wide_lead snapshot=1 peak=0.042365536 recall_max=0 params_max=0
preset=soft_pad snapshot=1 peak=0.025423771 recall_max=0 params_max=0
preset=saw_pluck snapshot=1 peak=0.051725812 recall_max=0 params_max=0
preset=deep_bass snapshot=1 peak=0.20058057 recall_max=0 params_max=0
preset=bright_keys snapshot=1 peak=0.040196232 recall_max=0 params_max=0
preset=supersaw_one snapshot=1 peak=0.046899486 recall_max=0 params_max=0
preset=soft_pad_one snapshot=1 peak=0.0088737439 recall_max=0 params_max=0
preset=pad_init snapshot=1 peak=0.011919928 recall_max=0 params_max=0
preset=lead_init snapshot=1 peak=0.036207583 recall_max=0 params_max=0
preset=pluck_init snapshot=1 peak=0.037776928 recall_max=0 params_max=0
preset=bass_init snapshot=1 peak=0.22972612 recall_max=0 params_max=0
preset=silk_lead snapshot=1 peak=0.27906576 recall_max=0 params_max=0
preset=warm_horizon snapshot=1 peak=0.014404595 recall_max=0 params_max=0
preset=glass_pluck snapshot=1 peak=0.033603776 recall_max=0 params_max=0
preset=simple_steps snapshot=1 peak=0.10859284 recall_max=0 params_max=0
preset=keys_init snapshot=1 peak=0.047903549 recall_max=0 params_max=0
preset=arp_init snapshot=1 peak=0.027475165 recall_max=0 params_max=0
preset=solid_saw snapshot=1 peak=0.046431553 recall_max=0 params_max=0
preset=velvet_pad snapshot=1 peak=0.01535659 recall_max=0 params_max=0
preset=trance_pluck snapshot=1 peak=0.045738749 recall_max=0 params_max=0
preset=round_sub snapshot=1 peak=0.18694064 recall_max=0 params_max=0
preset=octave_steps snapshot=1 peak=0.11216113 recall_max=0 params_max=0
preset=air_keys snapshot=1 peak=0.043653734 recall_max=0 params_max=0
preset=wheelfire snapshot=1 peak=0.12380119 recall_max=0 params_max=0
preset=velvet_orbit snapshot=1 peak=0.010017318 recall_max=0 params_max=0
preset=neon_current snapshot=1 peak=0.092589751 recall_max=0 params_max=0
preset=glass_circuit snapshot=1 peak=0.099710338 recall_max=0 params_max=0
preset=copper_pulse snapshot=1 peak=0.1610302 recall_max=0 params_max=0
preset=polar_keys snapshot=1 peak=0.035265394 recall_max=0 params_max=0
cases=30 state_mismatch=0 all_zero=0 repeated_state_audio_mismatch=0 param_vs_state_over_1e-6=0
```

## mainfactory64.log

```text
build=main plugin=SAWSTAR sampleRate=48000 bits=64 stereo
preset=init snapshot=1 peak=0.038252264 recall_max=0 params_max=0
preset=wide_lead snapshot=1 peak=0.042365536 recall_max=0 params_max=0
preset=soft_pad snapshot=1 peak=0.025423771 recall_max=0 params_max=0
preset=saw_pluck snapshot=1 peak=0.051725812 recall_max=0 params_max=0
preset=deep_bass snapshot=1 peak=0.20058057 recall_max=0 params_max=0
preset=bright_keys snapshot=1 peak=0.040196232 recall_max=0 params_max=0
preset=supersaw_one snapshot=1 peak=0.046899486 recall_max=0 params_max=0
preset=soft_pad_one snapshot=1 peak=0.0088737439 recall_max=0 params_max=0
preset=pad_init snapshot=1 peak=0.011919928 recall_max=0 params_max=0
preset=lead_init snapshot=1 peak=0.036207583 recall_max=0 params_max=0
preset=pluck_init snapshot=1 peak=0.037776928 recall_max=0 params_max=0
preset=bass_init snapshot=1 peak=0.22972612 recall_max=0 params_max=0
preset=silk_lead snapshot=1 peak=0.27906576 recall_max=0 params_max=0
preset=warm_horizon snapshot=1 peak=0.014404595 recall_max=0 params_max=0
preset=glass_pluck snapshot=1 peak=0.033603776 recall_max=0 params_max=0
preset=simple_steps snapshot=1 peak=0.10859284 recall_max=0 params_max=0
preset=keys_init snapshot=1 peak=0.047903549 recall_max=0 params_max=0
preset=arp_init snapshot=1 peak=0.027475165 recall_max=0 params_max=0
preset=solid_saw snapshot=1 peak=0.046431553 recall_max=0 params_max=0
preset=velvet_pad snapshot=1 peak=0.01535659 recall_max=0 params_max=0
preset=trance_pluck snapshot=1 peak=0.045738749 recall_max=0 params_max=0
preset=round_sub snapshot=1 peak=0.18694064 recall_max=0 params_max=0
preset=octave_steps snapshot=1 peak=0.11216113 recall_max=0 params_max=0
preset=air_keys snapshot=1 peak=0.043653734 recall_max=0 params_max=0
preset=wheelfire snapshot=1 peak=0.12380119 recall_max=0 params_max=0
preset=velvet_orbit snapshot=1 peak=0.010017318 recall_max=0 params_max=0
preset=neon_current snapshot=1 peak=0.092589751 recall_max=0 params_max=0
preset=glass_circuit snapshot=1 peak=0.099710338 recall_max=0 params_max=0
preset=copper_pulse snapshot=1 peak=0.1610302 recall_max=0 params_max=0
preset=polar_keys snapshot=1 peak=0.035265394 recall_max=0 params_max=0
cases=30 state_mismatch=0 all_zero=0 repeated_state_audio_mismatch=0 param_vs_state_over_1e-6=0
```

## stablefactory32.log

```text
build=stable plugin=SAWSTAR sampleRate=48000 bits=32 stereo
preset=init snapshot=1 peak=0.038252264 recall_max=0 params_max=0
preset=wide_lead snapshot=1 peak=0.042365536 recall_max=0 params_max=0
preset=soft_pad snapshot=1 peak=0.025423771 recall_max=0 params_max=0
preset=saw_pluck snapshot=1 peak=0.051725812 recall_max=0 params_max=0
preset=deep_bass snapshot=1 peak=0.20058057 recall_max=0 params_max=0
preset=bright_keys snapshot=1 peak=0.040196232 recall_max=0 params_max=0
preset=supersaw_one snapshot=1 peak=0.046899486 recall_max=0 params_max=0
preset=soft_pad_one snapshot=1 peak=0.0088737439 recall_max=0 params_max=0
preset=pad_init snapshot=1 peak=0.011919928 recall_max=0 params_max=0
preset=lead_init snapshot=1 peak=0.036207583 recall_max=0 params_max=0
preset=pluck_init snapshot=1 peak=0.037776928 recall_max=0 params_max=0
preset=bass_init snapshot=1 peak=0.22972612 recall_max=0 params_max=0
preset=silk_lead snapshot=1 peak=0.27906576 recall_max=0 params_max=0
preset=warm_horizon snapshot=1 peak=0.014404595 recall_max=0 params_max=0
preset=glass_pluck snapshot=1 peak=0.033603776 recall_max=0 params_max=0
preset=simple_steps snapshot=1 peak=0.10859284 recall_max=0 params_max=0
preset=keys_init snapshot=1 peak=0.047903549 recall_max=0 params_max=0
preset=arp_init snapshot=1 peak=0.027475165 recall_max=0 params_max=0
preset=solid_saw snapshot=1 peak=0.046431553 recall_max=0 params_max=0
preset=velvet_pad snapshot=1 peak=0.01535659 recall_max=0 params_max=0
preset=trance_pluck snapshot=1 peak=0.045738749 recall_max=0 params_max=0
preset=round_sub snapshot=1 peak=0.18694064 recall_max=0 params_max=0
preset=octave_steps snapshot=1 peak=0.11216113 recall_max=0 params_max=0
preset=air_keys snapshot=1 peak=0.043653734 recall_max=0 params_max=0
preset=wheelfire snapshot=1 peak=0.12380119 recall_max=0 params_max=0
preset=velvet_orbit snapshot=1 peak=0.010017318 recall_max=0 params_max=0
preset=neon_current snapshot=1 peak=0.092589751 recall_max=0 params_max=0
preset=glass_circuit snapshot=1 peak=0.099710338 recall_max=0 params_max=0
preset=copper_pulse snapshot=1 peak=0.1610302 recall_max=0 params_max=0
preset=polar_keys snapshot=1 peak=0.035265394 recall_max=0 params_max=0
cases=30 state_mismatch=0 all_zero=0 repeated_state_audio_mismatch=0 param_vs_state_over_1e-6=0
```

## stablefactory64.log

```text
build=stable plugin=SAWSTAR sampleRate=48000 bits=64 stereo
preset=init snapshot=1 peak=0.038252264 recall_max=0 params_max=0
preset=wide_lead snapshot=1 peak=0.042365536 recall_max=0 params_max=0
preset=soft_pad snapshot=1 peak=0.025423771 recall_max=0 params_max=0
preset=saw_pluck snapshot=1 peak=0.051725812 recall_max=0 params_max=0
preset=deep_bass snapshot=1 peak=0.20058057 recall_max=0 params_max=0
preset=bright_keys snapshot=1 peak=0.040196232 recall_max=0 params_max=0
preset=supersaw_one snapshot=1 peak=0.046899486 recall_max=0 params_max=0
preset=soft_pad_one snapshot=1 peak=0.0088737439 recall_max=0 params_max=0
preset=pad_init snapshot=1 peak=0.011919928 recall_max=0 params_max=0
preset=lead_init snapshot=1 peak=0.036207583 recall_max=0 params_max=0
preset=pluck_init snapshot=1 peak=0.037776928 recall_max=0 params_max=0
preset=bass_init snapshot=1 peak=0.22972612 recall_max=0 params_max=0
preset=silk_lead snapshot=1 peak=0.27906576 recall_max=0 params_max=0
preset=warm_horizon snapshot=1 peak=0.014404595 recall_max=0 params_max=0
preset=glass_pluck snapshot=1 peak=0.033603776 recall_max=0 params_max=0
preset=simple_steps snapshot=1 peak=0.10859284 recall_max=0 params_max=0
preset=keys_init snapshot=1 peak=0.047903549 recall_max=0 params_max=0
preset=arp_init snapshot=1 peak=0.027475165 recall_max=0 params_max=0
preset=solid_saw snapshot=1 peak=0.046431553 recall_max=0 params_max=0
preset=velvet_pad snapshot=1 peak=0.01535659 recall_max=0 params_max=0
preset=trance_pluck snapshot=1 peak=0.045738749 recall_max=0 params_max=0
preset=round_sub snapshot=1 peak=0.18694064 recall_max=0 params_max=0
preset=octave_steps snapshot=1 peak=0.11216113 recall_max=0 params_max=0
preset=air_keys snapshot=1 peak=0.043653734 recall_max=0 params_max=0
preset=wheelfire snapshot=1 peak=0.12380119 recall_max=0 params_max=0
preset=velvet_orbit snapshot=1 peak=0.010017318 recall_max=0 params_max=0
preset=neon_current snapshot=1 peak=0.092589751 recall_max=0 params_max=0
preset=glass_circuit snapshot=1 peak=0.099710338 recall_max=0 params_max=0
preset=copper_pulse snapshot=1 peak=0.1610302 recall_max=0 params_max=0
preset=polar_keys snapshot=1 peak=0.035265394 recall_max=0 params_max=0
cases=30 state_mismatch=0 all_zero=0 repeated_state_audio_mismatch=0 param_vs_state_over_1e-6=0
```

## direct-packaging.log

```text
.........
----------------------------------------------------------------------
Ran 9 tests in 0.518s

OK
```

## direct-preflight.log

```text
.........
----------------------------------------------------------------------
Ran 9 tests in 21.787s

OK
```
