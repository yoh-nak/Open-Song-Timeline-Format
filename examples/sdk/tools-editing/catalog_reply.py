"""Bind a typed catalog to the request before exposing parameter values."""
from ostf_sdk.plugin import parse_draft_tool_parameter_catalog


def read_catalog_reply(source, instance_id, *, plugin=None, project_id=None, revision=None):
    catalog = parse_draft_tool_parameter_catalog(source)
    if (catalog["instanceId"] != instance_id
            or plugin is not None and catalog["plugin"] != plugin
            or project_id is not None and catalog["projectId"] != project_id
            or revision is not None and catalog["projectRevision"] != revision):
        raise RuntimeError("catalog identity does not match request")
    return catalog
