"""One-shot offline render offer on the reference host's serialized owner thread."""

from ostf_sdk import SdkError, check_draft_tool_parameter_proposal, parse_draft_tool_proposal_request


AUTOMATION = "automate-typed-plugin-parameter"
LINEAR_RAMP = "ramp-typed-plugin-parameter"
TARGET = "plugin-parameter"


class OfflineStepOffer:
    """Authorize one scoped offline step or ramp render without saving an edit."""

    def __init__(self, block, read_catalog, allows_step, render_steps, *, max_points=1, operation=AUTOMATION):
        self._block = block.copy()
        self._read_catalog = read_catalog
        self._allows_step = allows_step
        self._render_steps = render_steps
        self._max_points = max_points
        self._operation = operation

    def catalog(self):
        catalog = self._read_catalog()
        if catalog is None:
            return None
        return {
            **catalog,
            "parameters": [
                {**item, "access": {**item["access"], "automate": self._block is not None and self._allows_step(item["id"])}}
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

    def submit(self, source, *, confirm=None):
        """Preview with no callback; recheck both the live grant and block after confirmation."""
        try:
            request = parse_draft_tool_proposal_request(source)
        except SdkError:
            return {"status": "invalid-proposal"}
        if request["operation"] != self._operation:
            return {"status": "invalid-proposal"}
        decision = self._check(request)
        if decision != "checked" or confirm is None:
            return {"status": decision}
        if confirm() is not True:
            return {"status": "confirmation-declined"}
        decision = self._check(request)
        if decision != "checked":
            return {"status": decision}
        fields = request["input"]
        if self._operation == LINEAR_RAMP:
            points = [(int(point["frameOffset"]), int(point["durationFrames"]), point["value"]) for point in fields["points"]]
        else:
            points = [(int(point["frameOffset"]), point["value"]) for point in fields["points"]]
        self._block = None
        return self._render_steps(fields["parameterId"], points)
