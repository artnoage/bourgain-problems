timeout 2400 python3 test_lacunary.py 4 1e-5 equal one > lac_4_1e-5_equal_one.log 2>&1
timeout 2400 python3 test_lacunary.py 3 1e-8 out alt > lac_3_1e-8_out_alt.log 2>&1
timeout 2400 python3 test_lacunary.py 2 1e-14 equal one > lac_2_1e-14_equal_one.log 2>&1
timeout 2400 python3 test_lacunary.py 2 1e-14 in alt > lac_2_1e-14_in_alt.log 2>&1
timeout 2400 python3 test_prop4_adv.py 3 1e-8 equal one > adv_3_1e-8_equal_one.log 2>&1
timeout 2400 python3 test_prop4_adv.py 2 1e-14 equal one > adv_2_1e-14_equal_one.log 2>&1
