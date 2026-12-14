import tempfile, subprocess, sys
from pathlib import Path
script = Path.cwd() / "scan-patch.py"
with tempfile.TemporaryDirectory() as directory:
    repo=Path(directory)
    def git(*args):
        return subprocess.check_output(["git","-C",directory,*args])
    git("init","-q")
    target=repo/"example.ts"
    target.write_text("const value: number = 1;\n",encoding="utf-8")
    git("add","example.ts")
    git("-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","-qm","baseline")
    patch=repo/"changes.patch"
    def run(code):
        target.write_text(code,encoding="utf-8")
        patch.write_bytes(git("diff","--no-color","-U0"))
        return subprocess.run([sys.executable,str(script),str(patch)],capture_output=True,text=True)
    bad=run("// @ts-ignore\nconst value: number = 'one';\n")
    assert bad.returncode == 1 and "b/example.ts:1" in bad.stdout, bad
    clean=run("const value: number = 2;\n")
    assert clean.returncode == 0 and not clean.stdout, clean
print("PASS: real Git patch reports the new directive on line 1; ordinary type-safe edit yields no candidates.")
