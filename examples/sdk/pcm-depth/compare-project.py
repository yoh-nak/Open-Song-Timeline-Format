from pathlib import Path

from ostf_sdk import OstfpLimits, inspect_ostfp, recompute_packaged_observation

directory = Path(__file__).resolve().parent
project = inspect_ostfp(
    (directory / "reference-project.ostfp").read_bytes(),
    OstfpLimits(max_archive_bytes=16384, max_expanded_bytes=16384, max_members=5),
)
comparison = recompute_packaged_observation(
    (directory / "profile.json").read_bytes(), 8192, "read-measurement", 0,
    project, "report.json", 8192, 4096, 8192, 2,
    external_resources={"subject": (directory / "take-24.wav").read_bytes()},
)
print(",".join(comparison["externallySuppliedResourceIds"]), comparison["computedStatus"],
      comparison["comparedFrames"], int(comparison["computedValue"] * 8388608))
