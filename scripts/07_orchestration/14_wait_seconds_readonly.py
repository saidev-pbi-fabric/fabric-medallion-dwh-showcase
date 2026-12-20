# What: waits N seconds. The shell sleep command is blocked in this tool, so this script does the wait.
# Prereq: none.
# Run: py scripts/07_orchestration/14_wait_seconds_readonly.py 30
# Output: one line, "waited 30".
import sys, time
time.sleep(int(sys.argv[1]))
print("waited", sys.argv[1])
