import os
import shutil
from pathlib import Path

# Night Shift Operator mission patch, emblem mechanism. One
# robot operator with headset and amber eye, crescent moon,
# coffee steam as orbit ring, crisp NIGHT SHIFT OPERATOR
# lettering on a cream border. High contrast navy and cream
# so the emblem reads at sleeve patch size, unlike a busy
# scene illustration that only works at poster size.
SRC = Path(__file__).with_name("cartoon.jpg")


def main() -> None:
    if not SRC.exists() or SRC.stat().st_size >= 1024 * 1024:
        raise ValueError("cartoon.jpg must exist under 1 MiB")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out)


if __name__ == "__main__":
    main()
