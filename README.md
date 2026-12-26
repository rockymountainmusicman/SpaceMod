# Space Mod

Eight movements, one wheel. Space Mod is SpaceWheel with modulation in place of reverb: five places on a wheel, each holding any of
eight modulation effects, and a motion program that carries your sound from one to the next: in a circle, back and forth, at
random, in a step sequence you write, or by hand. It follows the host's tempo or runs free. VST3, Audio Unit and standalone,
mono or stereo, no latency.

## The eight movements
Each has **Speed** (0.02 to 12 Hz), **Depth**, and a third knob of its own. A movement you have just chosen starts with settings of its own.

| Movement | What it is | Third knob |
| --- | --- | --- |
| Chorus | Up to three voices a side, each on its own sweep. The low end stays put. | **Voices**: one to three a side |
| Flange | One short delay sweeping from 0.35 to 7.8 ms, evenly in pitch. | **Regen** (feedback): hollow to the left, metallic to the right |
| Tape Flange | Two tape machines playing the same reel. One falls behind and then overtakes the other, so the sweep goes through zero. | **Wear**: fresh tape to an old reel |
| Tremolo | The level pulses, evened out so it does not get quieter. | **Shape**: lows against highs, smooth, chopped |
| Vibrato | True pitch vibrato, up to about 60 cents either way. | **Throb**: adds a pulse of level and treble |
| Rotary Speaker | A treble horn and a bass drum with a weight of their own, so they speed up and slow down apart. Two microphones. | **Horn**: more drum or more horn |
| Micro Pitch | The sound with a copy a little sharp on the left and a little flat on the right, up to 25 cents. | **Delay** of the copies |
| Phaser | Six stages. | **Regen** (feedback) |

Each gives a finished effect with its own share of the straight sound, so **Mix** starts at 100 %.

## The five places
* The **lamp** takes a place in or out of the wheel. Use one, or all five. The same movement can be in several places.
* The menu chooses the movement, and **Level** and **Pan** set it against the others.
* The small screen draws one turn of the movement, with a dot where it is now.

## Only one
Click a movement on the wheel and the wheel parks there: that one effect is all you hear. Click it again and the wheel turns.
The host sees this as the **Hold** parameter, so it can be automated. There is also an "Only ..." preset for each movement.

## Motion
* **Mode**: *Rotate*, *Ping-pong*, *Random*, *Sequence* (the steps of the grid) or *Manual* (the **Morph** knob goes once around the wheel).
* **Tempo sync** on: one step is a **Division** of the host's tempo, locked to its timeline. Off: one step is the **Rate** time (50 ms to 60 s).
* **Glide**: how much of each step is spent moving to the next movement.
* **Fade curve**: *Even loudness* and *S-curve* listen to the two movements in a fade and hold the level steady, however alike they are.
  *Linear* and *Exponential* are plain.
* **Spread**: the right channel runs ahead of the left. At 100 % each ear hears a different movement.
* **Effect speeds**: *As set*, or *On the beat*: each movement takes the note length nearest to its Speed, in step with the song.
* **Breeze**: slow waves that never line up move every speed and depth a little, up to 35 %, so nothing sounds like a machine.
  On the beat, only the depth moves. At 0 it is off.

## Sequence
Up to 16 steps. Top cell: the place (click for the next, right-click for the previous). Middle: the length in steps of the Rate or
Division. Bottom: the glide into the next step (drag). Steps on a place that is switched off are skipped.

## Presets
The factory presets set everything but Output. Your own are saved in `Documents / Umberfield Presets / Space Mod`.

## The standalone window
A maximize button in the upper right corner makes the panel as large as your screen allows. Dragging the corner stops at the
edges of the screen. `Source/StandaloneApp.cpp` is shared, unchanged, by every Umberfield plugin.

## Processing
`Source/dsp/ModEngines.h` holds the movements and `Source/dsp/WheelDsp.h` the wheel, both without JUCE. A movement you can't hear
isn't worked out, only its place in its cycle.

## The panel
Drawn by `art/make-panel.py`, and the icons by `art/make-icon.py`. Fonts: Monoton, Old Standard and Barlow Condensed (SIL Open Font
License, texts in `Source/assets`).

## Build
```
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release --parallel
ctest --test-dir build -C Release
```
The VST3 is in `build/SpaceMod_artefacts/Release/VST3`, the standalone in `.../Standalone`. The Windows installer
script is `installer/SpaceMod.iss` (the CI workflow builds it).

## Installing (Windows, Mac and Linux)

Every push builds all three on GitHub. Open the run under **Actions** and download from its artifacts:

- **SpaceMod-Windows** (from *Build*): run `SpaceMod-Setup.exe`. The VST3 goes to `C:\Program Files\Common Files\VST3\Umberfield Audio`, the app to
  `C:\Program Files\Umberfield Audio`, with a Desktop shortcut if you want one.
  A copy from before the Umberfield Audio folder is removed. The bare VST3 is in the download too.
- **SpaceMod-Mac** (from *Build Mac*): open `SpaceMod-Mac.pkg`, for Intel and Apple Silicon, macOS 11 or later. It installs the VST3, the Audio
  Unit (Logic, GarageBand), and the app in *Applications / Umberfield Audio* with a Desktop shortcut if you want one. It is not signed with an Apple developer account, so the first time macOS
  blocks it: open *System Settings > Privacy & Security* and click *Open Anyway*.
- **SpaceMod-Linux** (from *Build*): unpack `SpaceMod-Linux.tar.gz` and run `./install.sh`. The VST3 goes to `~/.vst3/Umberfield Audio`, the app to
  the applications menu, with a Desktop shortcut if you want one.
  `./install.sh --uninstall` removes it. Built on Ubuntu 24.04 (needs glibc 2.39 or later).

## Bookends

The strip along the bottom puts the two amplifiers of Umberto's hand-built pedal around the whole plugin: a MOSFET booster with a
fixed 5k resistor in front and a Fetzer Valve JFET stage behind, with a volume knob ahead of the JFET. It is off by default and then a plain wire, so songs
saved before it sound the same. **Volume** at 0 dB is as loud as without Bookends; higher is louder and warmer. Switched on, the
two stages add about one sample of delay (0.02 ms), which is not reported to the host. Factory presets leave the strip as it is,
except **Magi-Vibe**, the vibrato with Bookends switched on.
