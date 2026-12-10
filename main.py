# One sentence to grow AgentQuest: more badge mints, more daily check-ins.
import os

LINE = "Give every daily check-in a one-tap 'mint my streak badge' button that turns a 7-day streak into a rare badge, so checking in feels like earning a collectible instead of ticking a box."

os.makedirs("/output", exist_ok=True)
out_path = os.path.join("/output", "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(LINE)
