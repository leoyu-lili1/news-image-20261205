#!/usr/bin/env python3
"""Verify the entry the way the grader will.

Checks:
  1. main.py exits 0 and writes entry.png.
  2. The image is exactly 1024x1024 and under 1 MiB.
  3. Two runs (fresh output dirs, different working directory, fixed
     TZ/PYTHONHASHSEED) produce byte-identical files (sha256 equal).
  4. The no-Pillow fallback path (python3 -S, which hides site-packages)
     produces the same bytes by copying the bundled entry.png.
  5. The PNG carries no tIME chunk (no embedded timestamp).

Usage:  python3 verify.py
Exit code 0 means every check passed.
"""

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(BASE, "main.py")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def run_main(out_dir, extra_args=(), cwd=None, env_extra=None):
    env = dict(os.environ)
    env["MAKEFUN_OUTPUT_DIR"] = out_dir
    env["TZ"] = "UTC"
    env["PYTHONHASHSEED"] = "0"
    env["LANG"] = "C.UTF-8"
    if env_extra:
        env.update(env_extra)
    cmd = [sys.executable, "-P", "-s"] + list(extra_args) + [MAIN]
    return subprocess.run(cmd, cwd=cwd or BASE, env=env,
                          capture_output=True, text=True, timeout=60)


def main():
    ok = True

    def check(name, cond, detail=""):
        nonlocal ok
        print(("PASS" if cond else "FAIL"), "-", name,
              ("(%s)" % detail if detail else ""))
        if not cond:
            ok = False

    tmp = tempfile.mkdtemp(prefix="makefun-verify-")
    try:
        out1 = os.path.join(tmp, "out1")
        out2 = os.path.join(tmp, "out2")
        out3 = os.path.join(tmp, "out3")

        # Run 1 and run 2: different output dirs and different cwd.
        r1 = run_main(out1, cwd=tmp)
        check("run 1 exits 0", r1.returncode == 0, r1.stderr.strip()[-200:])
        r2 = run_main(out2, cwd="/")
        check("run 2 exits 0", r2.returncode == 0, r2.stderr.strip()[-200:])

        p1 = os.path.join(out1, "entry.png")
        p2 = os.path.join(out2, "entry.png")
        check("run 1 wrote entry.png", os.path.exists(p1))
        check("run 2 wrote entry.png", os.path.exists(p2))
        if not (os.path.exists(p1) and os.path.exists(p2)):
            return 1

        from PIL import Image
        im = Image.open(p1)
        check("image is 1024x1024", im.size == (1024, 1024), str(im.size))
        size = os.path.getsize(p1)
        check("image is under 1 MiB", size < 1024 * 1024, "%d bytes" % size)
        h1, h2 = sha256(p1), sha256(p2)
        print("run 1 sha256:", h1)
        print("run 2 sha256:", h2)
        check("two runs are byte-identical", h1 == h2)

        # No tIME chunk: parse PNG chunks.
        with open(p1, "rb") as f:
            data = f.read()
        check("no tIME chunk in PNG", b"tIME" not in data)

        # Fallback path: python3 -S hides site-packages, so `import PIL`
        # fails and main.py must copy the bundled entry.png instead.
        r3 = run_main(out3, extra_args=["-S"], cwd=tmp)
        check("fallback run exits 0", r3.returncode == 0,
              r3.stderr.strip()[-200:])
        p3 = os.path.join(out3, "entry.png")
        h3 = sha256(p3) if os.path.exists(p3) else ""
        print("fallback sha256:", h3)
        check("fallback output matches render", h3 == h1)

        # The bundled entry.png committed in the repo is the same file.
        hb = sha256(os.path.join(BASE, "entry.png"))
        print("bundled sha256:", hb)
        check("bundled entry.png matches render", hb == h1)

        # Output file mode must be world-readable (grader reads as another user).
        mode = oct(os.stat(p1).st_mode & 0o777)
        check("output mode is 0644", (os.stat(p1).st_mode & 0o777) == 0o644,
              mode)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
