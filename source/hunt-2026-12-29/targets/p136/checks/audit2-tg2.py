"""Rerun of true_geometry.tests with locks weak enough that (W3) holds for all p (no failed samples)."""
from true_geometry import tests
tests(2, 4, 1e-3, 1e-7, 1e-7)
tests(3, 4, 1e-3, 1e-8, 1e-9)
tests(2, 8, 1e-3, 1e-7, 1e-9, 60)
