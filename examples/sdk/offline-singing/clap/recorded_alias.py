"""Control worker. Read one registered Japanese CV alias, never a score path."""
from decimal import Decimal
from hashlib import sha256
from io import BytesIO
import re
import struct
import wave

from recorded_voice import Recording, _decode, _snapshot, _validate


def _row(data, digest, alias, encoding):
    if (not isinstance(data,bytes) or len(data)>2*1024*1024
            or sha256(data).hexdigest()!=digest):
        raise ValueError("oversize or stale alias table")
    if encoding not in ("utf-8-sig","cp932"):
        raise ValueError("unsupported alias encoding")
    match = None
    for line_no,line in enumerate(data.decode(encoding).splitlines(),1):
        if not line.strip():
            continue
        name,sep,values = line.partition("=")
        name = name.strip()
        if not sep or not re.fullmatch(r"[^/\\:=\x00-\x1f]+[.]wav",name,re.I):
            raise ValueError(f"invalid WAV name on line {line_no}")
        fields = [x.strip() for x in values.split(",")]
        if (fields[0] or name[:-4])!=alias:
            continue
        if match is not None:
            raise ValueError("ambiguous recording alias")
        if not 4<=len(fields)<=6:
            raise ValueError(f"invalid alias fields on line {line_no}")
        times = []
        for value in fields[1:]:
            if not re.fullmatch(r"[+-]?(?:[0-9]{1,7}(?:[.][0-9]{0,9})?|[.][0-9]{1,9})",value):
                raise ValueError(f"invalid milliseconds on line {line_no}")
            times.append(Decimal(value))
        offset,consonant,cutoff,*extra = times
        if offset<0 or not 0<=consonant<=3500 or max(offset,abs(cutoff))>3600000:
            raise ValueError("alias timing out of range")
        pre,overlap = (extra+[Decimal(0),Decimal(0)])[:2]
        match = name,offset,consonant,cutoff,pre,overlap
    if match is None:
        raise ValueError("unknown recording alias")
    return match


def prepare_alias(data, digest, alias, ipa, singer, version, files, *, encoding="utf-8-sig"):
    """files is a host-owned mapping of (singer, version, WAV name) to (path, SHA-256, MIDI root).
    Return the resolved Recording and its prepared PCM tuple. Use only for
    host-reviewed samples where the consonant boundary marks a stable vowel.
    """
    entry,pcm,_,_ = _prepare(data,digest,alias,ipa,singer,version,files,encoding,False)
    return entry,pcm


def prepare_timed_alias(data,digest,alias,ipa,singer,version,files,*,encoding="utf-8-sig"):
    """Return entry, PCM tuple, note anchor and overlap end in 48 kHz packet frames."""
    return _prepare(data,digest,alias,ipa,singer,version,files,encoding,True)


def _prepare(data,digest,alias,ipa,singer,version,files,encoding,timed,allow_nasal=False):
    from ostf_sdk._singing import _phones
    if not isinstance(alias,str) or not re.fullmatch("[ぁ-ゖァ-ヶ]",alias):
        raise ValueError("unsupported kana alias")
    symbols,_,issue = _phones(dict(id="alias",text=alias))
    if issue or (symbols==["ɴ"] and allow_nasal is not True) or tuple(symbols)!=ipa:
        raise ValueError("unsupported or mismatched alias pronunciation")
    name,offset,consonant,cutoff,pre,overlap = _row(data,digest,alias,encoding)
    if not timed and (pre or overlap):
        raise ValueError("explicit mapping required for preutterance or overlap")
    if not 0<=overlap<=pre<=consonant:
        raise ValueError("unsupported preutterance or overlap range")
    if not all(isinstance(x,str) and x.strip() for x in (singer,version)):
        raise ValueError("invalid singer identity")
    key = singer,version,name
    if key not in files:
        raise ValueError("unregistered WAV name")
    path,pin,root = files[key]
    raw = _snapshot(path,pin)
    try:
        with wave.open(BytesIO(raw),"rb") as w:
            rate,total = w.getframerate(),w.getnframes()
    except (wave.Error,EOFError,struct.error) as error:
        raise ValueError("invalid WAV") from error
    def frames(ms):
        return int(ms*rate/1000)
    start = frames(offset)
    end = start+frames(-cutoff) if cutoff<0 else total-frames(cutoff)
    if len(symbols)>1 and frames(consonant)==0:
        raise ValueError("missing consonant boundary")
    entry = Recording(singer,version,"ja",ipa,pin,root,start,start+frames(consonant),end)
    _validate(entry)
    pcm = _decode(entry,raw)
    # Keep existing zero-marker CV behavior. Markers share the same
    # source-frame rounding as the consonant boundary and WAV resampling.
    def packet_frame(ms):
        n = frames(ms)
        return (n*160+73)//147 if rate==44100 else n
    anchor = packet_frame(pre) if pre else pcm[2]
    cross = packet_frame(overlap)
    if (pre and not anchor) or (overlap and cross<2):
        raise ValueError("sub-frame alias marker")
    return entry,pcm,anchor,cross

def prepare_bank_note(data,digest,singer,version,files,aliases,unit,target,*,encoding="utf-8-sig",allow_nasal=False):
    """Worker. Resolve host-approved (singer, version, exact IPA) -> kana.
    Return the source identity, retuned PCM tuple, preutterance and overlap.
    Set allow_nasal=True only for a registered stable nasal body after the boundary.
    The host keeps the original request and binds the result to its note ID.
    """
    from ostf_sdk._singing import _phones
    from recorded_voice import retune_vowel
    if (not isinstance(unit,dict) or not isinstance(unit.get("text"),str)
            or not isinstance(unit.get("id"),str) or not unit["id"]
            or unit.get("language") not in (None,"ja","ja-JP")):
        raise ValueError("expected one Japanese lyric unit")
    if not all(isinstance(v,str) and v.strip() for v in (singer,version)):
        raise ValueError("invalid singer identity")
    try:
        symbols,language,warning = _phones(unit)
    except (KeyError,TypeError,AttributeError) as error:
        raise ValueError("invalid recorded phonetics") from error
    if warning or language not in (None,"ja","ja-JP"):
        raise ValueError("unsupported recorded pronunciation")
    ipa = tuple(symbols)
    key = singer,version,ipa
    if key not in aliases:
        raise ValueError("unregistered singer, version or IPA: "+unit["id"])
    entry,prepared,anchor,cross = _prepare(
        data,digest,aliases[key],ipa,singer,version,files,encoding,True,allow_nasal)
    return entry,retune_vowel(prepared,target,track_cycles=True),anchor,cross
