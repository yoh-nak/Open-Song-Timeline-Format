"""Isolate following vowel and register effects at fixed 6.25 ms IPA timing."""
from statistics import mean

from check_brief_nasal_level import measure, engine, OPTIONS, source


def check():
    for phone, pitches in (("m",(58,69,72)), ("n",(61,72,82))):
        for pitch in pitches:
            raw = source(phone,6,0,"linear")
            plan = dict(engine._plan(raw,["lead"],**OPTIONS), independentAttacks=True)
            row = plan["events"][2]
            # Diagnostic plan probes only. Keep the score and its text unchanged.
            row["pitch"] = pitch
            pairs = []
            for vowel in "aiueoəɯɑyɛ":
                row["phones"] = [phone,vowel]
                warm,bright = [measure(plan, {"lead":s}, compare_previous=True)
                               for s in ("warm","bright")]
                before,after = [abs(x-y) for x,y in zip(warm,bright)]
                pairs.append((before,after))
                assert after <= before+.002, (phone,pitch,vowel,before,after)
            if (phone,pitch) in {("m",69),("n",72),("n",82)}:
                assert all(a-b > .60 for a,b in pairs)
            assert max(b for a,b in pairs) < .54
            print(phone,pitch,"mean and max spread dB",
                  [(round(mean(x),3),round(max(x),3)) for x in zip(*pairs)],flush=True)


if __name__=="__main__":
    check()
