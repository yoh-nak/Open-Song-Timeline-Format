# SPDX-License-Identifier: MIT
"""Bind the two WASAPI reference configurations to selected Portable DSP graphs."""

import json

from ostf_sdk import SdkError, inspect_edition_ostfp, inspect_ostfp_host_inventory


def reference_graph(processor, rate, width):
    main = {"kind": "input", "id": "main"}
    inputs = [{"id": "main", "binding": "main", "channels": width, "required": True}]
    detector_matrix = processor == "mono-sidechain-compressor" and width == 2
    if processor == "gain-filter-delay":
        settings = [
            ("gain", {"gain": 0.5}),
            ("biquad", {"b0": 0.5, "b1": 0.5, "b2": 0, "a1": 0, "a2": 0}),
            ("delay", {"delayFrames": 3}),
        ]
        edges = []
    else:
        settings = [("compressor", {"thresholdDb": 0, "ratio": 2, "kneeDb": 0,
                                     "attackFrames": 0, "releaseFrames": 0, "makeupDb": 0})]
        inputs.append({"id": "sidechain", "binding": "sidechain", "channels": 1, "required": True})
        detector = {"kind": "input", "id": "sidechain"}
        edges = []
        if detector_matrix:
            edges.append({"from": detector, "to": {"kind": "node", "id": "detector-width", "port": "in"}})
            detector = {"kind": "node", "id": "detector-width"}
        edges.append({"from": detector, "to": {"kind": "node", "id": "compressor", "port": "detector"}})
    nodes = []
    for kind, parameters in settings:
        nodes.append({"id": kind, "kind": kind, "channels": width, **parameters})
        edges.append({"from": main, "to": {"kind": "node", "id": kind, "port": "in"}})
        main = {"kind": "node", "id": kind}
    if detector_matrix:
        nodes.append({"id": "detector-width", "kind": "matrix", "channels": width,
                      "inputChannels": 1, "coefficients": [[1], [1]]})
    edges.append({"from": main, "to": {"kind": "output"}})
    return {"id": processor, "name": processor, "role": "effect", "sampleRateHz": rate, "channels": width,
            "arithmetic": "float64-ordered", "initialization": "node-defined-reset",
            "compensationFrames": 0, "tailFrames": 0, "inputs": inputs, "nodes": nodes,
            "connections": edges, "parameters": []}


def canonical_graph(graph, *, source_indices=None):
    """Remove display metadata and local names while keeping port and edge semantics."""
    body = {key: value for key, value in graph.items() if key not in ("id", "name", "description")}
    aliases = {}
    for collection, kind, name in (("inputs", "input", "binding"), ("nodes", "node", "kind")):
        elements = []
        seen = set()
        for item in graph[collection]:
            label = item[name]
            identity = (kind, item["id"])
            if identity in aliases or label in seen:
                raise ValueError(f"The reference path requires one instance of each {kind} role.")
            aliases[identity] = label
            seen.add(label)
            ignored = ("id", "description") if kind == "input" else ("id",)
            elements.append({key: value for key, value in item.items() if key not in ignored})
        indices = sorted(range(len(elements)), key=lambda index: elements[index][name])
        body[collection] = [elements[index] for index in indices]
        if source_indices is not None:
            source_indices[collection] = indices
    edges = []
    for edge in graph["connections"]:
        renamed = dict(edge)
        for side in ("from", "to"):
            endpoint = dict(edge[side])
            if "id" in endpoint:
                endpoint["id"] = aliases[(endpoint["kind"], endpoint["id"])]
            renamed[side] = endpoint
        edges.append(renamed)
    indices = sorted(range(len(edges)), key=lambda index: json.dumps(edges[index], sort_keys=True))
    body["connections"] = [edges[index] for index in indices]
    if source_indices is not None:
        source_indices["connections"] = indices
    return body


def first_difference(actual, expected):
    """Return the first differing JSON location, treating numbers and booleans separately."""
    if type(actual) is not type(expected):
        if type(actual) not in (int, float) or type(expected) not in (int, float):
            return ()
    if isinstance(actual, dict):
        for key in sorted(actual.keys() | expected.keys()):
            if key not in actual or key not in expected:
                return (key,)
            nested = first_difference(actual[key], expected[key])
            if nested is not None:
                return (key, *nested)
        return None
    if isinstance(actual, list):
        for index, (left, right) in enumerate(zip(actual, expected)):
            nested = first_difference(left, right)
            if nested is not None:
                return (index, *nested)
        return () if len(actual) != len(expected) else None
    return () if actual != expected else None


def check_graph(source, limits, graph_id, processor, rate, channels, *, external_assets=None):
    result = {"status": "blocked", "targetId": graph_id, "findings": []}
    pointer = "/graphId"
    try:
        project = inspect_edition_ostfp(source, limits, external_assets=external_assets)
        inventory = inspect_ostfp_host_inventory(project)
        member, = (row for row in inventory["documents"] if row["role"] == "dsp")
        result.update(memberPath=member["path"], documentSha256=member["sha256"], documentVersion=member["version"])
        document = json.loads(project.read_member(member["path"]).copy_bytes())
        selected = [(index, graph) for index, graph in enumerate(document["graphs"]) if graph["id"] == graph_id]
        if len(selected) != 1:
            raise ValueError("The selected graph is absent or ambiguous in the bound DSP document.")
        (index, graph), = selected
        pointer = f"/graphs/{index}"
        if member["version"] not in ("1.0.0", "1.1.0") or document.get("extensions"):
            raise ValueError("The bound DSP document is outside the reference graph contract.")
        source_indices = {}
        actual = canonical_graph(graph, source_indices=source_indices)
        expected = canonical_graph(reference_graph(processor, rate, channels))
        for field in sorted(actual.keys() | expected.keys()):
            difference = (() if field not in actual or field not in expected
                          else first_difference(actual[field], expected[field]))
            if difference is not None:
                if field in source_indices and difference:
                    difference = (source_indices[field][difference[0]], *difference[1:])
                escaped_field = field.replace("~", "~0").replace("/", "~1")
                field_pointer = f"{pointer}/{escaped_field}"
                detail = "".join("/" + str(part).replace("~", "~0").replace("/", "~1") for part in difference)
                result["findings"].append({"code": "prepared-path-graph-mismatch", "targetId": graph_id,
                                           "pointer": field_pointer,
                                           "detailPointer": field_pointer + detail,
                                           "cause": f"The selected graph differs from the prepared path at {field}."})
    except (SdkError, KeyError, ValueError, TypeError) as error:
        result["findings"].append({"code": "prepared-path-graph-unavailable", "targetId": graph_id,
                                  "pointer": pointer, "cause": str(error)})
    if not result["findings"]:
        result.update(status="matched-configuration", graphArithmetic="float64-ordered", nativeSampleFormat="float32")
    return result
