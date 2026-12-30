# negative tests for d = 2: a shifted interval must be rejected by both programs, for every k
import json, sys
sys.path.insert(0, '..')
import verify_int as I, verify_arb as A
for st in json.load(open('../certificate.json'))["states"]:
    k, m, radii = st["zeros"], int(st["m"]), (st["r1"], st["r_minus"], st["r_plus"])
    for shift in (1, -1):
        for name, f in (("int", lambda: I.verify_state(k, m+shift, *radii, st["mass"])),
                        ("arb", lambda: A.verify_state(k, m+shift, *radii))):
            try:
                f()
                print(name, k, shift, "ACCEPTED (bad)", flush=True)
            except AssertionError as e:
                tb = e.__traceback__
                while tb.tb_next:
                    tb = tb.tb_next
                line = open(tb.tb_frame.f_code.co_filename).read().split("\n")[tb.tb_lineno-1].strip()
                print(name, k, shift, "rejected:", line, flush=True)
