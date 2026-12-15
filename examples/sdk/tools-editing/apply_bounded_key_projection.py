# SPDX-License-Identifier: MIT
"""Submit a bounded key projection only through a host-owned guarded transaction."""

from bounded_key_projection import refusal
from check_bounded_key_projection import stage
from preflight_editing_profile import NATIVE_REVISION_GUARD


def apply_bounded_key_projection(source, proposal, reviewed, current, *, project_id,
                                 reviewed_revision, current_revision, host_features, commit=None):
    """Return (report, candidate) on success, or a refusal report.

    The host callback must compare the project ID, revision and snapshot digest
    at the same serialization boundary as the mutation. It returns the new
    revision on commit or None if the reviewed state is stale. The candidate
    bytes are returned for separate storage only after the host accepts.
    """
    if (not isinstance(host_features, (list, tuple))
            or any(not isinstance(feature, str) or not feature for feature in host_features)):
        raise ValueError("Expected a list of declared host feature names.")
    if NATIVE_REVISION_GUARD not in host_features or commit is None:
        report = refusal("TOOLS.HOST_FEATURE_UNAVAILABLE", "/host/features",
                         "The host has no guarded key-edit transaction.")
        report["diagnostic"]["missingHostFeatures"] = [NATIVE_REVISION_GUARD]
        return report
    if not callable(commit):
        raise ValueError("Expected a host-owned compare-and-commit callback.")
    if not all(isinstance(value, str) and value.strip()
               for value in (project_id, reviewed_revision, current_revision)):
        raise ValueError("A guarded key edit needs a host project ID and opaque revisions.")
    if current_revision != reviewed_revision:
        return refusal("SDK.STALE_ARTIFACT", "/nativeProject/revision",
                       "The native project revision changed after preview.")
    staged = stage(source, proposal, reviewed, current)
    if isinstance(staged, dict):
        return staged
    plan, candidate = staged
    committed_revision = commit(project_id, reviewed_revision, plan["reviewedProjectSha256"],
                                plan["startFrame"], plan["key"])
    if committed_revision is None:
        return refusal("SDK.STALE_ARTIFACT", "/nativeProject/revision",
                       "The host refused the edit because its native project changed before commit.")
    if (not isinstance(committed_revision, str) or not committed_revision.strip()
            or committed_revision == reviewed_revision):
        raise ValueError("The host did not return a new committed revision.")
    return {**plan, "status": "applied", "nativeRevision": committed_revision}, candidate
