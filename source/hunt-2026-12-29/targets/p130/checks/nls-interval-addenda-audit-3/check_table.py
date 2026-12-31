"""Coverage check for Table 4.1 of AUDIT-NLS-INTERVAL-ADDENDA-3.md: every line of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md that contains one of the
patterns below must lie in one of the line ranges of the table (or in the remarks which are not
used in the proofs).  Usage: python3 check_table.py path/to/NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md"""
import re, sys
path = sys.argv[1]
lines = open(path, encoding="utf-8").read().split("\n")
pats = [r"\bodd\b", r"Dirichlet", r"u_0", r"mode \\\(0\\\)", r"j\\ge1", r"1\\le", r"\\mathbb N", r"\\frac12I", r"\\tfrac12I",
        r"2J", r"2\\mathfrak u", r"\\sin", r"\\sqrt2", r"\\frac\\pi2", r"\\tfrac\\pi2", r"mirrored", r"n=0", r"h\\ge1", r"l\\ge1", r"i\\ge1",
        r"j\\geq1", r"\\setminus\\\{0\\\}", r"\\mathsf S"]
rx = re.compile("|".join(pats))
rows = {1:(52,58),101:(60,76),102:(78,80),2:(54,54),201:(86,86),3:(114,116),4:(118,118),5:(120,140),6:(128,132),7:(146,146),8:(148,152),81:(844,844),
 9:(154,156),10:(158,178),11:(180,462),12:(475,499),121:(501,501),13:(503,515),14:(517,519),15:(521,525),16:(531,533),17:(533,533),18:(535,539),19:(541,545),
 20:(551,569),21:(570,637),22:(639,651),211:(653,681),23:(683,691),212:(693,729),24:(753,777),25:(781,791),26:(793,797),27:(799,803),28:(805,838),29:(840,842),
 30:(846,846),31:(848,850),32:(852,854),33:(854,854),38:(856,860),34:(862,872),35:(868,874),36:(876,882),37:(884,890),39:(892,930),40:(932,938),41:(940,948),
 42:(950,984),43:(986,1004),44:(1006,1030),45:(1032,1060),46:(1062,1088),47:(1090,1096),48:(1100,1128),49:(1130,1158),50:(1160,1164),51:(1166,1174),
 52:(1176,1210),53:(1212,1228),54:(1230,1272),55:(1274,1310),56:(1312,1316),57:(1332,1346),571:(1318,1330),58:(1348,1390),59:(1392,1450),591:(1452,1454),
 60:(1456,1466),61:(1468,1494),62:(1496,1510),63:(1512,1546)}
remarks = [(1,48),(82,112),(1548,1700),(464,473),(731,751),(527,529)]
hit = out = 0
for n, s in enumerate(lines, 1):
    if rx.search(s):
        hit += 1
        inrow = [k for k,(a,b) in rows.items() if a <= n <= b]
        inrem = any(a <= n <= b for a,b in remarks)
        if not inrow:
            out += 1
            print(n, "remark/number section" if inrem else "NOT COVERED", "|", s[:150])
print("lines with a hit:", hit, " outside the rows:", out)
