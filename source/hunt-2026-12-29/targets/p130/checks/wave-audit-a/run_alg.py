import test_algebra as T, time, sys
t=time.time()
T.check_mul_and_bracket(25); print(time.time()-t, flush=True)
T.test_41(1500); print(time.time()-t, flush=True)
T.test_42(200); print(time.time()-t, flush=True)
T.test_43(int(sys.argv[1]) if len(sys.argv)>1 else 20); print(time.time()-t, flush=True)
