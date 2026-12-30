# `machine-universe`

A sound-design remix: grains, uneven drums, many LFOs and long effect chains.
It is standard [`octabam`](../../octabam/README.md) plus five modules, less two.

| | |
|---|---|
| Machines | **[GRANULAR](../../../modules/granular/README.md)** (four grains on any FLEX slot or live R1-R8 recording), **[DRUMMER](../../../modules/drummer/README.md)** (a sliced loop played as a drummer: 29 styles, swing, ghosts, breaks), **OCTA303**, **WAVE** |
| Modulation | Three LFOs a track, with **LFO WAVES** (sine, gliding random, one-sided shapes), **SLOW LFO** (down to 1/8X) and **LFO PHASE SMOOTH** (phase and glide for each) |
| Filters and colour | **SPECTRUM** (Moog ladder, SEM, isolator, vowels, its own envelope and LFO), **CHARACTER**, **MODULATION**, **SHATTER**, and the stock effects |
| Chains | Stock NEIGHBOR tracks with **[NEIGHBOR LINK](../../../modules/neighbour-link/README.md)** |
| Rhythm | **SEQ** (Euclidean rhythms, generated melodies), **MORPH** |
| To a computer | **[USB MIDI TRACKS](../../../modules/usb-midi-tracks/README.md)**: every trig of an audio track as a USB MIDI note, for visuals or a DAW. Set BRAIN > SETTINGS > SEND to NOTES |
| Left out | CX OSC (not a MACHINES client, so the two conflict) and MACHINE ARP |

## A chain of 8 to 10 effects

Each track has two effects. A NEIGHBOR track takes the track before it as its
input, so every NEIGHBOR adds two more:

| tracks | effects in series | tracks left |
|---|---|---|
| T1 GRANULAR, T2-T4 NEIGHBOR | 8 | T5-T8 |
| T1 GRANULAR, T2-T5 NEIGHBOR | 10 | T6-T8 |

Each NEIGHBOR has its own three LFOs, so the 8-effect chain has 12.

Turn LINK on only when the NEIGHBOR tracks should follow the source's trigs:
it replaces their trigs, and turning it off does not bring them back.

## Limits

- DRUMMER's KIT BALANCE page takes no step or scene locks here: PLOCKS P2 and
  SCENES P2 hold the same stock sites. LIVE and CONFIG are stock pages and lock
  as usual.
- A Part holds at most two synth machines: GRANULAR, OCTA303 and WAVE counted
  together, so two GRANULAR, or one GRANULAR and one OCTA303, and so on. A third
  pick shows `MACHINE LIMIT` and leaves the track on FLEX; a paste or an undo
  that would make a third is refused. A Part saved elsewhere with more keeps the
  first two in track order, and the rest load as plain FLEX: save it under a
  new name if you want the original back. DRUMMER is not counted.
- Because of that limit a sample whose name begins `GRAN` does not turn a FLEX
  track into GRANULAR here, as it does in other remixes. Choose GRANULAR from
  the machine list.
- GRANULAR at full density costs about 18 % of the ColdFire frame a track
  (its README, measured in the emulator on a smaller remix).
- Only so many of SPECTRUM, CHARACTER, MODULATION, SHATTER and the
  side-chain compressor are loaded at once; they share four places.

## Build

```bash
make image REMIX=machine-universe BUILD=1
```
