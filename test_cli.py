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
    run(".", "--max-files", "0", code=2)
    assert "bulk0" in run(".", "--max-files", "101")
    assert "bulk0" not in run(".", "--max-files", "100")
    assert (
        len(
            [
                s
                for s in run(".", "--file", "a", "--commits").splitlines()
                if len(s.strip()) == 40
            ]
        )
        == 3
    )
    head = sp.check_output(["git", "branch", "--show-current"], text=True).strip()
    git("checkout", "-qb", "topic")
    Path("side").touch()
    git("add", "side")
    git(
        "-c",
        "user.name=test",
        "-c",
        "user.email=test@example.org",
        "commit",
        "-qm",
        "side",
    )
    git("checkout", "-q", head)
    git(
        "-c",
        "user.name=test",
        "-c",
        "user.email=test@example.org",
        "merge",
        "--no-ff",
        "-qm",
        "merge",
        "topic",
    )
    assert "side 1" in run(".")
    assert "side 2" in run(".", "--include-merges")
print("CLI checks passed")

with tempfile.TemporaryDirectory() as d:
    os.chdir(d)
    import datetime

    git("init", "-q")
    for f in ("session.ts", "auth.ts", "user.ts"):
        Path(f).touch()
    git("add", ".")
    git(
        "-c",
        "user.name=test",
        "-c",
        "user.email=test@example.org",
        "commit",
        "-qm",
        "seed",
    )
    today = str(datetime.date.today())
    s = run(
        ".",
        "--from",
        today,
        "--to",
        today,
        "--commits",
        "--compact",
        "--top",
        "1",
        "--file",
        "user.ts",
    )
    assert "Showing 1 of 3" in s and "Changed with user.ts" in s and today in s
    assert "session.ts" in run(".", "--file", "sesion.ts")
    assert "Filtered 2" in run(".", "--min-together", "2")
    run(".", "--since", "1d", "--from", today, "--to", today, code=2)
