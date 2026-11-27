import os
from pathlib import Path

EXCUSE = "The other agent was funnier. I checked twice, hoping I'd made a mistake."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
print(EXCUSE)
