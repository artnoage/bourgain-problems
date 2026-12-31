# BOURGAIN72

A 72-hour hunt (Sat Dec 5 2026, 10:35 PT to Tue Dec 8 2026, 10:35 PT) for still-open problems stated in Jean
Bourgain's papers, followed by attacks on the most promising ones.

## Layout
- `PROTOCOL.md`: rules and formats shared by every worker (read first).
- `CATALOG.md`: Bourgain's papers and the open problems stated in them (exact quotes, locations).
- `OPEN_STATUS.md`: verification that each candidate is still open (searches done, latest evidence).
- `PROGRESS.md`: timestamped log (PT).
- `STATE.md`: resume state (what is running, what to do next).
- `catalog/`: raw per-source catalogs produced by literature workers, merged into `CATALOG.md`.
- `targets/<slug>/`: `NOTE.md` (locked note), `AUDIT.md` (hostile audit + blind reconstruction), work files.
- `REPORT.md`, `paper/` (`paper.pdf`): final deliverables.
- `scripts/`: helper scripts (`sync.sh` mirrors the repo to the persistent store).

This folder is the archive of the first round. `STATE.md`, `PROGRESS.md` and `PROTOCOL.md` are working records of 5 to 8 December 2026; they name paths and tools of the working machine, and their
statements about what is open are those of that time. Later rounds: [hunt-2026-12-20](hunt-2026-12-20/README.md) and [hunt-2026-12-29](hunt-2026-12-29/README.md). The current status is in the [main README](../README.md).
