import subprocess
head = open("AUDIT_head.md").read().rstrip("\n") + "\n\n"
tail = open("tail_audit.md").read()
table = subprocess.run(["python3", "make_table.py"], capture_output=True, text=True).stdout.rstrip("\n")
assert "@@TABLE@@" in tail
open("AUDIT.md", "w").write(head + tail.replace("@@TABLE@@", table))
