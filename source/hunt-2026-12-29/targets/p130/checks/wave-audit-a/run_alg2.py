import test_algebra as T, time, sys, random
t=time.time()
T.rng.seed(int(sys.argv[1]))
T.check_mul_and_bracket(150); print(time.time()-t, flush=True)
T.test_41(8000); print(time.time()-t, flush=True)
T.test_42(6000); print(time.time()-t, flush=True)
T.test_43(500); print(time.time()-t, flush=True)
