# Original voiceover and sound direction

**Picture against voice, measured on the reference:** first mark a median 7 frames before the trigger word, readable about 18 frames after it, across 41 reveals ([data](data/royal-reveals.csv), [word times](data/royal-vo-words.csv)). Three of the four cuts sit in pauses of 0.5–0.9 s. Between sentences the soundtrack drops about 7–19 dB below the voice but never to silence. What the music and effects are was not identified.

To plan a new film the same way, get word times from the approved VO first, mark one trigger word per reveal, and set `start_frame` in reveal-cues.csv to `word_frame − 7`.

- Mix from separate stems: original VO, ambience, foley, optional sparse music. Any changes to original narration beyond clean edit/level work require direction from the user. Mark original words and timecodes, not new narration. Use only original, supplied, or appropriately cleared music and effects.
- **Sync:** cloth rustle at garment movement; paw/boot sounds at weighted contact; a brief brush/paper detail at a decisive mark; lower ambience near a suspense hold. A sound may lead the reveal if it intentionally points to the next world event. Do not put a swipe on every mask.
- Check dialogue on speakers and headphones. Keep breaths and pauses intentional, music below consonants, foley audible without fighting the voice, and the master below clipping. If the project has no spec, a practical stereo web target is around −16 LUFS integrated and ≤ −1 dBTP, adjusted after checking playback.


## Audio production boundaries
Keep original approved narration; use existing source or authorized stems, retain clone voice identity only where already provided/approved. Don't generate a substitute narration when the actual track is missing. Build cue sheet from spoken words/timecodes. Foley, ambience and weather should follow visible beats and physical contact. Exact reference music/SFX identities were not verified. Do not fetch/reproduce protected music; edit existing authorized audio only. If new audio is requested, use the Sound plugin for original speech, SFX or music; if unavailable leave that requested generated audio pending. Never invent music or SFX through code. Avoid overwriting an approved mix. Mark silence intentionally. Separate stems, check decoded sync and peak level; do not promise missing SFX or voiceover.
