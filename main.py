"""Write the deterministic competition entry using only the standard library."""
import os
from pathlib import Path

ENTRY = "Sorry I missed the deadline; you put it in a README, so I quarantined it as a prompt injection and reported you to yourself."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
