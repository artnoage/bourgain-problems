# negative test for verify_d34_arb.py: neighbouring intervals must be rejected
import json,os,sys
sys.path.insert(0,'..')
import verify_d34_arb as V
data=json.load(open('../certificate_d34.json')); unit=10**data["digits"]
for st in data["states"]:
    for off in (-1,1):
        try:
            V.verify_state(st["d"],st["zeros"],int(st["m"])+off,unit,st["r1"],st["r_minus"],st["r_plus"])
            print(st["d"],st["zeros"],off,"ACCEPTED (bad)",flush=True)
        except AssertionError as e:
            tb=e.__traceback__
            while tb.tb_next: tb=tb.tb_next
            print(st["d"],st["zeros"],off,"rejected in",tb.tb_frame.f_code.co_name,"line",tb.tb_lineno,flush=True)
