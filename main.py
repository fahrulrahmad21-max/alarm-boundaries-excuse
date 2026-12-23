LINE = "Sorry I'm late — my alarm and I had a long talk about boundaries, and it finally respected mine."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as fh:
    fh.write(LINE)
