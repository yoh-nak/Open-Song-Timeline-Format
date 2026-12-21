"""CPython adapter for a trusted offline embedding host, outside the audio thread."""
from negotiate import exchange, _wire
from singing_bridge import project, PROTOCOL


def invoke(source, routes, plan_id):
    def dispatch(voice, message):
        command = routes.get(voice)
        if not command:
            raise ValueError("missing route: "+voice)
        return exchange(command, message)

    result = project(source, dispatch, plan_id, inspect_only=plan_id is None)
    if result["kind"] == "error":
        raise ValueError(result["code"])
    if plan_id is None:
        return result["planId"], result["ready"], _wire(dict(protocol=PROTOCOL, **result))

    def buffer(item):
        shape = item["pcm"]
        if (shape["rateHz"],shape["channels"],shape["format"]) != (48000,1,"s16le"):
            raise ValueError("unsupported PCM")
        return shape["startFrame"], shape["frameCount"], bytes(item["audio"])

    return buffer(result), [(s["voiceId"],buffer(s)) for s in result["stems"]]
