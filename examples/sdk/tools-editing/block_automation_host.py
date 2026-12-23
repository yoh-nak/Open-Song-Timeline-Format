"""One-shot offline render offer on the reference host's serialized owner thread."""

from sys import float_info

from ostf_sdk import MAX_SAFE_INTEGER, SdkError, check_draft_tool_parameter_proposal, parse_draft_tool_proposal_request


AUTOMATION = "automate-typed-plugin-parameter"
LINEAR_RAMP = "ramp-typed-plugin-parameter"
TARGET = "plugin-parameter"


class OfflineStepOffer:
    """Authorize one scoped offline step or ramp render without saving an edit."""

    def __init__(self, block, read_catalog, allows_step, render_steps, *, max_points=1, operation=AUTOMATION,
                 sample_rate=None, pcm_channels=None, pcm_layout="planar"):
        self._block = block.copy()
        if "linearParameterIds" in block:
            self._block["linearParameterIds"] = list(block["linearParameterIds"])
        self._read_catalog = read_catalog
        self._allows_step = allows_step
        self._render_steps = render_steps
        self._max_points = max_points
        self._operation = operation
        self._sample_rate = sample_rate
        self._pcm_channels = pcm_channels
        self._pcm_layout = pcm_layout
        self._caller_scope = None

    @property
    def has_pcm_format(self):
        return (type(self._sample_rate) is int and 0 < self._sample_rate <= MAX_SAFE_INTEGER
                and type(self._pcm_channels) is int and 0 < self._pcm_channels <= MAX_SAFE_INTEGER
                and self._pcm_layout in ("planar", "interleaved"))

    @property
    def pcm_byte_length(self):
        if self._block is None or not self.has_pcm_format:
            return None
        frames = self._block["frameCount"]
        return frames * self._pcm_channels * 8 if type(frames) is int and frames > 0 else None

    def _audio_format(self, block):
        return {"sampleRate": self._sample_rate, "frameCount": block["frameCount"],
                "channelCount": self._pcm_channels, "layout": self._pcm_layout}

    def expire(self):
        """Withdraw the offer when the host advances or abandons the block."""
        self._block = None

    def bind_discovery(self, caller_scope):
        """Bind the issued offer to one local connection until the host withdraws it."""
        if self._caller_scope is None:
            self._caller_scope = caller_scope
        return self._caller_scope is caller_scope

    def issued_for(self, caller_scope):
        return self._caller_scope is caller_scope

    def describe(self, project_id, instance_id, allows_parameter):
        """Describe only parameters eligible for this caller on the current block."""
        block = self._block
        if block is None or not self.has_pcm_format:
            return None
        catalog = self.catalog()
        if (block is not self._block or catalog is None or catalog["projectId"] != project_id
                or catalog["instanceId"] != instance_id):
            return None
        linear = self._operation == LINEAR_RAMP
        parameter_ids = [
            item["id"] for item in catalog["parameters"]
            if item["access"]["read"] and item["access"]["automate"]
            and allows_parameter("read", item["id"]) is True and allows_parameter("automate", item["id"]) is True
            and (not linear or (item["type"] == "number" and item["id"] in block.get("linearParameterIds", ())))
        ]
        if block is not self._block or not parameter_ids:
            return None
        return {
            "operation": self._operation, "target": TARGET, "revision": 1,
            "requiredHostFeatures": ["offline-linear-render" if linear else "offline-step-render"],
            "projectId": project_id, "instanceId": instance_id,
            "projectRevision": catalog["projectRevision"], "catalogRevision": catalog["catalogRevision"],
            "block": {"id": block["id"], "frameCount": block["frameCount"],
                      "sampleRate": self._sample_rate},
            "audioFormat": self._audio_format(block),
            "parameterIds": parameter_ids, "maxPoints": self._max_points,
        }

    def catalog(self):
        catalog = self._read_catalog()
        if catalog is None:
            return None
        return {
            **catalog,
            "parameters": [
                {**item, "access": {**item["access"], "automate": self._block is not None and self._allows_step(item["id"]) is True}}
                for item in catalog["parameters"]
            ],
        }

    def _check(self, request):
        if self._block is None:
            return "stale-block"
        catalog = self.catalog()
        if catalog is None:
            return "denied"
        decision = check_draft_tool_parameter_proposal(catalog, request, self._block)
        if decision == "checked" and len(request["input"]["points"]) > self._max_points:
            return "unsupported"
        return decision

    def submit(self, source, *, confirm=None, authorize=None, before_render=None, is_current=None):
        """Preview with no callback; recheck both the live grant and block after confirmation."""
        try:
            request = parse_draft_tool_proposal_request(source)
        except SdkError:
            return {"status": "invalid-proposal"}
        if request["operation"] != self._operation:
            return {"status": "invalid-proposal"}
        if authorize is not None and authorize(request["input"]) is not True:
            return {"status": "denied"}
        decision = self._check(request)
        if decision != "checked" or confirm is None:
            return {"status": decision}
        if confirm() is not True:
            return {"status": "confirmation-declined"}
        if authorize is not None and authorize(request["input"]) is not True:
            return {"status": "denied"}
        decision = self._check(request)
        if decision != "checked":
            return {"status": decision}
        fields = request["input"]
        block = self._block
        if before_render is not None:
            before_render()
            # The handoff may revoke access, advance the project or consume this offer.
            decision = self._check(request)
            if decision != "checked":
                return {"status": decision}
        if authorize is not None and authorize(fields) is not True:
            return {"status": "denied"}
        if is_current is not None and is_current() is not True:
            return {"status": "stale-block"}
        if block is None or self._block is not block:
            return {"status": "stale-block"}
        if self._operation == LINEAR_RAMP:
            points = [(int(point["frameOffset"]), int(point["durationFrames"]), point["value"]) for point in fields["points"]]
        else:
            points = [(int(point["frameOffset"]), point["value"]) for point in fields["points"]]
        self.expire()
        result = self._render_steps(fields["parameterId"], points)
        if not self.has_pcm_format:
            return result
        if not isinstance(result, dict) or not isinstance(result.get("status"), str):
            return {"status": "invalid-render-result"}
        if result["status"] != "rendered":
            return result
        samples = result.get("samples")
        expected = block["frameCount"] * self._pcm_channels
        if (not isinstance(samples, list) or len(samples) != expected
                or any(type(sample) not in (int, float) or not -float_info.max <= sample <= float_info.max
                       for sample in samples)):
            return {"status": "invalid-render-result"}
        return {**result, "audioFormat": self._audio_format(block)}
