"""Time-aligned stereo monitoring of two phase-selected mono voices."""
import math
import struct
import wave


def channels(lead, lower, width):
    """Return interleaved PCM16 with an exact integer mid channel."""
    if not 0 <= width <= 1:
        raise ValueError("stereo width must be between zero and one")
    pcm = []
    for a, b in zip(lead, lower, strict=True):
        mid = (a+b)//2
        # Round the difference toward zero, keeping both channels between
        # the input samples even for odd sums and full-scale opposites.
        side = int((a-b)*width/2)
        pcm.extend((mid+side, mid-side))
    return pcm


def write_pair(path, pcm):
    with wave.open(str(path), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "NONE"))
        stream.writeframes(struct.pack(f"<{len(pcm)}h", *pcm))


def save_stereo(output, lead, lower, width, mono_file, start_frame):
    wide = channels(lead, lower, width)
    center = channels(lead, lower, 0)
    write_pair(output/"stereo.wav", wide)
    # The side signal only adds energy. Match the audition copy down to
    # dual mono, leaving the actual stereo export at its original level.
    power = sum(v*v for v in wide)
    gain = math.sqrt(sum(v*v for v in center)/power) if power else 1.
    if gain:
        write_pair(output/"stereo-compare.wav", center+[0]*48000+[round(v*gain) for v in wide])
    return dict(file="stereo.wav", mono=mono_file, startFrame=start_frame, frameCount=len(lead),
                rateHz=48000, channels=2, format="s16le", width=width,
                comparisonGain=gain, comparison="stereo-compare.wav" if gain else None)
