"""Rising C4 to A4 from Japanese /o/ into Spanish /ni/ after one tick."""
import json
from pathlib import Path
import sys

from check_mi_glide import encode, variant as descending, verify


def ascending(gap, midi=69):
    data = json.loads(descending(gap,midi))
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "かぜのね、はなのこ、ni me mira, ni me nota"
    data["tracks"][0]["clips"][0]["notes"][7]["pitch"] = 60
    for i,text in enumerate("ni me mi ra ni me no ta".split(),8):
        ipa = text.replace("r","ɾ")
        unit = lyrics["units"][i]
        unit.update(text=text,pronunciation=text)
        unit["phonetics"][0]["symbols"] = list(ipa)
        for track in data["tracks"]:
            phones = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
            for phone,symbol in zip(phones[2*i:2*i+2],ipa,strict=True):
                phone["symbol"] = symbol
    return encode(data)


if __name__=="__main__":
    verify(Path(sys.argv[1]),ascending,rising=True)
