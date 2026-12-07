# Sultana Steamboat - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 3,179,472 samples = 66.239 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.7 LU, max momentary -8.4 LUFS, max short-term -11.7 LUFS
- Stems: voice -13.8 LUFS, music -24.4 LUFS, sfx -32.0 LUFS (voice gain +7.15 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 4.70 dB, active (>0.1 dB) on 16.22 % of samples, >0.5 dB on 7.42 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.1 LUFS
  Loudness range:
    LRA:         2.7 LU
    Threshold: -34.2 LUFS
    LRA low:   -15.6 LUFS
    LRA high:  -12.9 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-6.41 | -12.8 | -22.3 | -42.8 | -22.2 | 9.5 | 11.3 | 4.6 |
| setting | 6.41-11.97 | -12.7 | -23.2 | -30.9 | -22.5 | 9.8 | 8.7 | 5.1 |
| action | 11.97-33.77 | -13.9 | -24.2 | -37.3 | -24.0 | 10.1 | 10.7 | 3.7 |
| burst (dropout) | 33.77-45.49 | -14.3 | -47.7 | -28.2 | -28.2 | 13.9 | 15.2 | 7.5 |
| return | 45.49-49.85 | -13.0 | -25.0 | -43.1 | -24.9 | 11.9 | 10.0 | 6.5 |
| bowl | 49.85-55.43 | -14.0 | -25.5 | -34.0 | -25.0 | 10.9 | 10.8 | 7.8 |
| consequence | 55.43-62.22 | -14.6 | -25.1 | -39.7 | -24.9 | 10.4 | 9.0 | 5.2 |
| callback | 62.22-66.24 | -14.8 | -26.9 | -39.4 | -26.7 | 11.9 | 10.6 | 7.1 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -12.4, setting -8.9, action -7.1, return -8.5, bowl -12.6, consequence -10.5, callback -12.9, dropout -7.1.

Rides (music only, dB): 5.50-6.40 s -3.0, 32.90-33.80 s -4.0, 64.00-66.00 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-3.95 under 'killed eight people.' |
| 6.50 | 195 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 8.40 | 252 | full band: theme A3-A4 (cymbal) under the great vat holding thousands of barrels of porter |
| 16.00 | 480 | action: soft oompah as Crick watches the hoop, snare roll crescendo into the dead stop |
| 18.10 | 543 | DEAD STOP on the burst - music silent through the burst, the wave and the deadpan |
| 42.35 | 1270 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes on 'Luckily, the brewery survived...' |
| 54.50 | 1635 | balloon: music-box theme A1 over the balloon analogy |
| 57.00 | 1710 | consequence: march returns soft, 6 whistlers, theme A1-A2 |
| 63.40 | 1902 | callback: relaxed swung version, laid-back vibes melody, walking pizzicato bass, brushes |
| 67.20 | 2016 | final Bb chord on 'drowned in beer', rings out, faded to silence at 67.60 |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.8 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | forest town air: breeze, river, distant birds (hook-setting) | -29 | -29.0 | -42.8 | +0.00 |
| 2 | 6.407 | 192.2 | family_murmur | valley town murmur | -10 | -16.0 | -29.8 | +0.00 |
| 3 | 22.619 | 678.6 | hands_strain | foundation strain whoosh | -10 | -16.0 | -29.8 | +0.00 |
| 4 | 22.619 | 678.6 | warning_clank | foundation strain clank | -7 | -13.0 | -26.8 | +0.00 |
| 5 | 33.768 | 1013.0 | amb_blast (bed, integrated) | dam-break wave rumble bed | -18 | -18.0 | -31.8 | +0.00 |
| 6 | 33.768 | 1013.0 | impact_boom | arch snap, then quiet | -12 | -18.0 | -31.8 | +0.00 |
| 7 | 33.768 | 1013.0 | release_clank | arch shattering crash | -10 | -16.0 | -29.8 | +0.00 |
| 8 | 34.180 | 1025.4 | exploded_hit | wave impact splash | -6 | -12.0 | -25.8 | +0.00 |
| 9 | 34.180 | 1025.4 | fall_whistle | great wave whoosh | -6 | -12.0 | -25.8 | +0.00 |
| 10 | 35.680 | 1070.4 | house_wreck | wave down valley whoosh | -5 | -11.0 | -24.8 | +0.00 |
| 11 | 37.945 | 1138.3 | doors_smash | floodwater reaching Frejus | -5 | -11.0 | -24.8 | +0.00 |
| 12 | 41.236 | 1237.1 | chickens_gone | hushed memorial murmur | -13 | -19.0 | -32.8 | +0.00 |
| 13 | 45.491 | 1364.7 | amb_farm2 (bed, integrated) | quiet river returns (deadpan-analogy-callback) | -30 | -30.0 | -43.8 | +0.00 |
| 14 | 45.491 | 1364.7 | cat_bell | soft memorial clink | -16 | -22.0 | -35.8 | +0.20 |
| 15 | 49.853 | 1495.6 | empty_swell | books leaning swell | -10 | -16.0 | -29.8 | +0.00 |
| 16 | 49.853 | 1495.6 | squeeze_creak | bookend creak | -9 | -15.0 | -28.8 | +0.00 |
| 17 | 52.560 | 1576.8 | empty_pop | bookend sliding soft thud | -14 | -20.0 | -33.8 | +0.00 |
| 18 | 55.429 | 1662.9 | survived_clank | memorial quiet clanks | -11 | -17.0 | -30.8 | +0.00 |
| 19 | 57.214 | 1716.4 | crater_steps | footsteps by memorial | -16 | -22.0 | -35.8 | +0.00 |
| 20 | 58.014 | 1740.4 | theatre_step | quiet footstep 2/3 by the crater | -16 | -22.0 | -35.8 | +0.20 |
| 21 | 58.814 | 1764.4 | theatre_step | quiet footstep 3/3 by the crater | -16 | -22.0 | -35.8 | +0.00 |
| 22 | 65.339 | 1960.2 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.8 | +0.30 |
