# negative test: neighbouring intervals must be rejected by both programs
import json,sys
sys.path.insert(0,'..')
import verify_vortex_arb as A
import verify_vortex_int as I
data=json.load(open('../certificate_vortex.json'))
def where(e):
    tb=e.__traceback__
    while tb.tb_next: tb=tb.tb_next
    return f"{tb.tb_frame.f_code.co_name} line {tb.tb_lineno}"
for st in data["states"]:
    for off in (-1,1):
        for name,f in (("arb",lambda: A.verify_state(st["m"],int(st["n"])+off,st["r1"])),
                       ("int",lambda: I.verify_state(st["m"],int(st["n"])+off,st["r1"],st["mass"]))):
            try:
                f(); print(st["m"],off,name,"ACCEPTED (bad)",flush=True)
            except AssertionError as e:
                print(st["m"],off,name,"rejected in",where(e),flush=True)
