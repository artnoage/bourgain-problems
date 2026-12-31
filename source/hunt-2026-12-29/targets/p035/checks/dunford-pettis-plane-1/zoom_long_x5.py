"""Same as the case 'weak damping, density y^2' of zoom_long.py, but with the grid |x|<=5 used in zoom_runs1.py (alpha is normalised to 1 at the end of the grid)."""
from zoom_long import *
long_run('weak damping, density y^2, X=5', 2.0, (3.0,), 1.0, 24, 25, 0.15, 1, show=[1, 2, 3, 6, 12, 24], X=5.0)
