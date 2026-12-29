# Performance controls — 1.0.3

Pitch bend uses all 14 MIDI bits: 0 is full down, 8192 is center, 16383 is full
up. Bend Range defaults to +/-2 semitones and spans 0–24. A 5 ms pitch-ratio
smoother affects sounding and new voices without resetting oscillator phase or
detune smoothing. Note selection and the optional Glide are separate controls.

CC1 always contributes wheel/127 × Wheel Depth to filter cutoff in semitones.
Depth defaults to +24 and spans 0–48. Raise Filter Mix and lower the base cutoff
to hear this built-in routing. The four-route modulation matrix can additionally
route the wheel to other destinations; setting those routes Off does not disable
the built-in cutoff contribution. Set Wheel Depth to zero to disable that part.
Two LFOs also support pitch modulation, cutoff, amplitude and pan destinations.

Controller values are independent on all 16 MIDI channels. CC121 resets bend,
modulation and sustain on its channel, using the existing smooth controller
return. CC120 stops sound without resetting bend or mod. Engine reset centers
bend and clears mod. RPN bend-range negotiation, MPE and high-resolution CC1/33
pairing are not implemented.

## Mono, Legato and live changes

Mono/Legato choose physically held keys before pedal-latched keys, with last-note
priority within that class. Mono retriggers the envelopes for a new key; Legato
retains the envelope on overlap. Glide supports Overlap only and Always modes.
The glide history refers to a pitch that has actually rendered audio.
Release-only MIDI events at the same sample are resolved before rendering.

Retriggered LFOs follow the existing first-key policy. Off→On and On→Off at the
same sample can differ when one order momentarily releases the last held key.
The MIDI queue retains equal-offset arrival order. Free-phase LFOs do not reset
at this boundary. This is covered by `performance_policy`, not silently reordered.

Live voice-mode changes release the old phrase and reset held-key bookkeeping;
new notes use the selected mode. Tests cover lifecycle/release correctness, not
a promise of inaudible mode changes. No experimental RC7 mode crossfade is used.

## GUI and state

The bottom keyboard and wheels are shared by MAIN, ADVANCED and PRESETS. UI
wheels send MIDI on channel 1; incoming channel-1 MIDI updates their display.
Pitch returns to center on release; Mod stays where placed. Double-click resets
the wheel, but the first click can already send the clicked value. This gesture
is not an atomic reset and is a separate future interaction-design item.

Wheel positions are transient MIDI controllers; DAWs should record movements
as MIDI. Bend Range and Wheel Depth are saved parameters, with stable IDs 17/18.
The current v1 state contains 93 records: 1132 bytes (16-byte header + 93 × 12),
plus the optional four-byte VST3 bypass trailer. Older supported states retain
migration defaults. Host parameter automation is currently applied per block;
MIDI sample-offset/block-equivalence tests do not establish sample-accurate
parameter automation.

The header includes the quick preset selector. DSP CPU reports plugin render
time relative to the audio block duration, not whole-computer CPU usage.

## Validation scope

`performance`, `controller_lifecycle`, `glide_history`, `performance_policy`,
`release_order`, `state_roundtrip` and `block_midi_queue` cover the relevant
engine/state contracts. GUI gestures, external hardware and host-specific
behaviour still require actual host acceptance. See
[the release checklist](RELEASE_1.0.3_CHECKLIST.md) for candidate evidence and
remaining checks; historical 0.1-era results are not current acceptance.

## Shared-runner benchmark repeatability

The release comparison warms both executables before collecting eight pairs of
measurements, alternating baseline/current order. It compares median reports
with the existing +25% and +1 realtime-percentage-point CPU limits. The workload,
audio-level and DC checks are unchanged; invalid warm-up reports also fail.
This reduces startup and ordering bias but does not eliminate shared-runner noise.

## Development: editor wheel delivery

Mouse gestures on the GUI PITCH/MOD wheels (offset zero) publish the latest
value into a fixed, lock-free mailbox before iPlug2's finite editor MIDI FIFO.
The audio thread consumes each pending wheel value once at the start of a
nonempty block. Multiple GUI gestures between blocks coalesce to the last
value, including a pitch return to center or a modulation reset to zero.
There is no recurring replay of the GUI's displayed wheel state.

Host MIDI is processed after these GUI updates at its original offsets. At
sample zero, host control/reset wins over a simultaneous GUI gesture; a later
host event still takes effect at its own sample. This deliberately gives host
automation priority within the block. Editor notes, sustain, other messages
and nonzero-offset editor MIDI retain the existing FIFO path. This policy is
for GUI audition wheels, not a general replacement for timestamped MIDI.
Audio reset clears pending wheel updates. GUI feedback/repainting does not
publish wheel gestures. DSP smoothing and the layout are unchanged.

The editor_wheel_mailbox regression covers burst coalescing, all 16 channels,
14-bit values, reset, host ordering, and concurrent publication/consumption.
Manual host acceptance remains: drag/release PITCH and reset MOD while playing
host MIDI and automating the same controls; verify the documented priority,
then test project reset and editor reopen.

### Editor releases after reset (development)

The editor ownership tracker consumes Note Off (including Note On with zero
velocity) when it has no matching held/recovery editor press. Previously a late
GUI release after reset could decrement a fresh host-held note on the same MIDI
channel and pitch. Duplicate/unmatched releases now have no synth/ARP effect;
valid editor releases still consume exactly one editor contribution.

The regression fails on the previous tracker and passes with the guard in Poly,
Mono and Legato, channels 1/16, notes 0/60/127 and both release encodings. It also
checks duplicate releases, a fresh editor gesture and the host's own final
release. ASan/UBSan passed locally. This covers ownership after a reset boundary;
it does not establish full GUI-close/deactivation behavior or replace host tests.

### VST3 bypass policy (development)

SAWSTAR opts into continued processing during VST3 parameter bypass. MIDI,
ARP, envelopes, oscillators and FX advance on their normal timeline; only the
host audio output and peak meter are muted. Un-bypass does not replay queued
notes or reset the instrument. Bypass therefore does not suspend DSP CPU usage.
Hosts that stop process calls entirely (deactivation/offline/suspension) are a
separate lifecycle, not covered by this policy.

The pinned adapter default stays unchanged for other plugins. SAWSTAR overrides
ProcessAudioWhileBypassed and silences every connected output sample with the
shared output helper. Overflow recovery is eligible after positive bypassed
blocks only for opted-in plugins whose processor actually ran. Zero-frame calls
continue to defer recovery.

The headless lifecycle test compiles the adapter's actual branch condition and
post-audio callback with the real queue, tracker, ARP, Synth and output helper.
It checks pre/during/post-bypass notes, sample offsets, sustain, ARP on/off,
editor overflow with a same-note host press, silent outputs and bit-identical
post-bypass audio versus continuous processing in these cases. Restoring the old
adapter branch fails with stale queued MIDI. ASan/UBSan passes. This is not a
native VST3 host test; REAPER bypass acceptance remains pending.

### Closing the editor during a keyboard gesture (development)

`OnUIClose` now completes the virtual keyboard's active mouse gesture before
its controls are destroyed. It uses the existing `OnMouseUp` path, which emits
one matching editor Note Off and clears the touched-key state. Host-highlighted
keys are not iterated or released, and a keyboard without a mouse-held key does
nothing. Pending Note On/Off ordering and overflow recovery remain on the normal
editor MIDI path. No global panic or audio-thread mutation is issued from UI.

Code inspection: iPlug2's `IGEditorDelegate::CloseWindow` invokes `OnUIClose`
before destroying graphics; `ReleaseMouseCapture` only clears capture state.
The hook makes release explicit instead of relying on platform mouse-exit events.
This is a lifecycle hardening change; real host reproduction/acceptance remains
pending. In REAPER verify: close while mouse holds a GUI key; reopen; repeat
while a host note holds the same pitch; close with host-only notes highlighted;
close without a gesture; repeat while audio is suspended and then resume.
With sustain or ARP HOLD enabled, normal musical latch semantics still apply.
Host deactivation and reset are separate boundaries.

The close hook also ends active performance-wheel gestures. PITCH springs to
center only if the GUI mouse gesture owns a pending release; MOD remains latched.
Mouse-up, close and touch-cancel share an idempotent EndGesture. MIDI feedback
only updates display and never starts ownership, so closing an idle editor does
not reset a host bend. During an active GUI pitch gesture its release publishes
center just like normal mouse-up; the existing sample-zero host-priority rule
still applies. This is not a claim that an active GUI gesture cannot intentionally
supersede an earlier host value.

The wheel regression compiles the production control against a minimal graphics
shell and exercises close, cancellation, duplicate release, feedback-only input,
MOD latch and mailbox center delivery. ASan/UBSan passes; disabling cleanup makes
the regression fail. Native hit-testing/window dispatch still requires REAPER
acceptance. The shell is isolated to the test target.

## VST3 note ownership

2026-12-23 • [December audit](DEVELOPMENT_LOG_2026_12_21_FUNCTIONAL_AUDIT.md), 01 and 08.
Host note IDs survive the block queue. At the target sample each tagged release
first looks for a live channel, pitch and ID. Resets, mode changes, ARP transport
clears and overflow invalidate old notes. CC120/123 clear only their channel.
The fixed table holds 2048 simultaneous tagged presses. Duplicate live IDs on
the same key and untrackable presses beyond capacity are ignored.
Anonymous MIDI (-1) has separate per-key counts. A host that omits IDs or
reuses the same ID before an old release cannot disambiguate those presses.
Positive VST3 velocities below 1/127 map to 1. Zero retains release semantics.

The local host_note_ownership test compiles the patched note conversion and
checks timed delivery, channel isolation, release matching and recovery.
Repeat the two audit renders on the packaged instrument and check actual
host behavior using the [REAPER sheet](NATIVE_REAPER_CPU_ACCEPTANCE.md).

## MIDI release and pedal regression

Follow-up to #159, based on `6c01efb`. An untagged release consumes an
anonymous press first. If none exists, exactly one tagged press on this
channel and pitch can be released. Conversely an unmatched tagged release
can close a single anonymous press only if there are no tagged presses on
that key. Different explicit IDs never match. Editor events use their own
tracker. A late release with a missing ID is indistinguishable from a genuine
release of a single new press after a reset.

For overlapping tagged presses, releasing the latest restores the most
recent surviving velocity without another Note On. Poly and Mono update the
voice, Legato preserves its same-key envelope and level, and the ARP uses
the restored velocity on subsequent steps. Anonymous overlaps have no
recoverable press order. The audio thread uses fixed storage for 2048 IDs.

CC64 remains per channel through ARP enable, bypass and voice mode changes.
Only bypass forwards the held pedal to the synth so generated ARP steps
can end. Full resets, CC120, CC121 and CC123 still clear pedal state.

Regression checks in `host_note_ownership` and `arpeggiator` cover matching,
out-of-order releases, voice levels, channel isolation and pedal resets.
For native acceptance at 48 kHz, repeat with 32-bit and 64-bit samples.
With a 1 ms release, send note 60 at velocity 0.8 with ID 10 and release
with ID -1, then reverse the IDs. Both must be silent after one second.
Hold CC64 through ARP on/off and Poly to Mono, then play and release a new
note. It must sound until pedal up. With pedal up, overlap velocities 0.8
and 0.05 on distinct IDs and release in both orders. Check final silence.
