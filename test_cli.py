import os
import subprocess as sp
import tempfile
from pathlib import Path

exe = Path(__file__).resolve().with_name("gitscope")


def run(*args, code=0, **opts):
    p = sp.run([exe, *args], capture_output=True, text=True, timeout=10, **opts)
    assert p.returncode == code, (p.returncode, p.stdout, p.stderr)
    return p.stdout + p.stderr


with tempfile.TemporaryDirectory() as d:
    os.chdir(d)
    run(".", code=2)

    def git(*args):
        sp.check_call(["git", *args])

    git("init", "-q")
    run(".", "--since", "0d", code=2)
    run(".")
    for i in range(4):
        Path("a").write_text(str(i))
        if i < 3:
            Path("b c\nx").write_text(str(i))
        git("add", ".")
        git(
            "-c",
            "user.name=Test",
            "-c",
            "user.email=test@example.org",
            "commit",
            "-qm",
            "sample",
        )
    assert "3/4 75%" in run(".", "--file", "a")
    assert "3/3 100%" in run(".", "--file", "b c\nx")
    assert "Changed with" not in run(".", "--file", "z")
    for i in range(101):
        Path("bulk" + str(i)).touch()
    git("add", ".")
    git(
        "-c",
        "user.name=Test",
        "-c",
        "user.email=test@example.org",
        "commit",
        "-qm",
        "bulk",
    )
    assert "Excluded 1" in run(".")
    assert "bulk0" not in run(".")
print("CLI checks passed")
