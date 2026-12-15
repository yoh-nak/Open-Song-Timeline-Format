# SPDX-License-Identifier: MIT
"""Control-thread admission of a reviewed sidechain route at an audio frame boundary."""

from frozen_restore_boundary import BINDING_FORMAT, READY_FORMAT, RETAINED_FORMAT, counter, select_frozen_source


def admit_sidechain_boundary(approval, retained, live_project, *, route_activation, generation,
                             playback_start_frame, boundary_frame, prepared_generation, ready_frame):
    """Bind the matching audition to the current saved project and transport.

    The resulting decision goes to the host's audio selector. Both sources must
    already be aligned and prepared. The selector must independently reject a
    missed boundary or a new transport generation.
    """
    if retained["selectedSource"] != "retained-audio":
        raise ValueError("Expected a reviewed retained source.")
    if approval["status"] != "eligible":
        return {"selectedSource": "retained", "diagnostics": [{
            "code": "native-audition-unqualified", "pointer": "/prepared/audition",
            "targetId": retained["diagnostic"]["targetId"],
            "cause": "The native audition did not qualify for this route.",
        }]}
    candidate = approval["nativeCandidate"]
    subjects = candidate["subjects"]
    playback = retained["playback"]
    if (subjects["archive"] != retained["files"]["source.ostfp"]
            or subjects["inputsAndState"]["device-state.bin"] != retained["files"]["device-state.bin"]
            or subjects["plan"] != retained["files"]["native-plan.json"]
            or subjects["clock"] != playback["clock"]):
        raise ValueError("The audition and retained source must bind the same reviewed sidechain.")
    if (not all(map(counter, (playback_start_frame, boundary_frame)))
            or not playback_start_frame <= boundary_frame < playback_start_frame + playback["clock"]["frames"]):
        raise ValueError("The playback boundary must be inside the aligned render window.")
    binding = {
        "format": BINDING_FORMAT, "archiveSha256": subjects["archive"]["sha256"],
        "reviewSha256": retained["files"]["render-review.json"]["sha256"],
        "stateSha256": retained["files"]["device-state.bin"]["sha256"],
        "waveSha256": retained["files"][playback["media"]]["sha256"],
        "channelId": subjects["sourceChannelId"], "rendererKind": "native-sidechain",
        "rendererId": subjects["routeId"], "routeId": route_activation, "generation": generation,
        "sampleRateHz": playback["clock"]["sampleRateHz"], "boundaryFrame": boundary_frame,
    }
    backup = {"format": RETAINED_FORMAT, "binding": binding, "verifiedWaveSha256": binding["waveSha256"]}
    if prepared_generation is None and ready_frame is None:
        return select_frozen_source(binding, backup)
    if not counter(prepared_generation) or not counter(ready_frame):
        raise ValueError("The ready receipt must carry a transport generation and frame together.")
    if candidate["preparedProject"] != live_project:
        choice = select_frozen_source(binding, backup)
        choice["diagnostics"] = [{"code": "wrong-prepared-project", "pointer": "/prepared/project",
                                  "targetId": binding["channelId"],
                                  "cause": "The auditioned project changed before playback."}]
        return choice
    ready = {"format": READY_FORMAT, "binding": {**binding, "generation": prepared_generation},
             "readyFrame": ready_frame, "readbackSha256": candidate["deviceState"]["sha256"]}
    return select_frozen_source(binding, backup, ready)
