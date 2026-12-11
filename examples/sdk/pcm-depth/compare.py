from pathlib import Path

from ostf_sdk.audio_analysis import recompute_implementation_observation_pcm

directory = Path(__file__).resolve().parent
resources = {
    "subject": (directory / "take-24.wav").read_bytes(),
    "reference": (directory / "reference-16.wav").read_bytes(),
}
result = recompute_implementation_observation_pcm(
    (directory / "profile.json").read_bytes(), 8192, "read-measurement", 0,
    (directory / "report.json").read_bytes(), 8192, resources, 4096, 8192, 2,
)
print(result["computedStatus"], result["comparedFrames"], int(result["computedValue"] * 8388608))
