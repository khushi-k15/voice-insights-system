"""
audio_features.py

BONUS (nice-to-have): No real audio file is used here — this is
pseudo-code showing how audio-derived features could enrich risk
detection, since transcribed text alone loses tone-of-voice signals.

Explanation:
- Pitch (fundamental frequency): sudden spikes or unusually high pitch
  can correlate with distress, panic, or anxiety.
- Energy/loudness (RMS): unusually low energy can indicate fatigue,
  low mood, or flat affect; sudden bursts can indicate agitation.
- Speaking rate / pause patterns: long pauses or rapid, pressured speech
  are both potential risk indicators when combined with keyword scoring.

These would NOT replace the text-based risk_flag; they'd be an
additional weighted input into urgency_scoring.py's score, e.g.
adding points if pitch variance or low energy crosses a threshold
on user turns specifically.
"""

def extract_audio_features(audio_filepath: str) -> dict:
    """
    Pseudo-code / stub. Would use librosa in a real implementation:

        import librosa
        y, sr = librosa.load(audio_filepath)
        pitch, _ = librosa.piptrack(y=y, sr=sr)
        avg_pitch = pitch[pitch > 0].mean()
        rms_energy = librosa.feature.rms(y=y).mean()
        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)

    Returns a dict of extracted features. Not implemented since no
    audio file is provided in this task.
    """
    raise NotImplementedError(
        "No audio file provided for this task. See docstring for the "
        "librosa-based approach that would be used with real audio."
    )


def audio_features_to_risk_adjustment(features: dict) -> int:
    """
    Pseudo-code: maps extracted audio features to an additional urgency
    score adjustment, to be added to the text-based score in
    urgency_scoring.py.

    Example logic (not executed, illustrative only):
        adjustment = 0
        if features["avg_pitch"] > HIGH_PITCH_THRESHOLD:
            adjustment += 2   # elevated pitch -> possible distress
        if features["rms_energy"] < LOW_ENERGY_THRESHOLD:
            adjustment += 1   # low energy -> possible fatigue/low mood
        return adjustment
    """
    raise NotImplementedError("Illustrative only — see docstring.")