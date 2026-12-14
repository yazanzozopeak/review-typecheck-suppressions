import runpy
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
module = runpy.run_path(str(ROOT / "scan-patch.py"))
scan, main = module["scan"], module["main"]

class ScanTest(unittest.TestCase):
    def test_additions_only(self):
        patch = """diff --git a/lib.ts b/lib.ts
--- a/lib.ts
+++ b/lib.ts
@@ -2,2 +2,3 @@
 // @ts-nocheck
-// @ts-ignore
+const label = "@ts-ignore";
+// @ts-expect-error: intentional
"""
        self.assertEqual(list(scan(patch)), [("b/lib.ts", 4, "ts-expect-error")])

    def test_two_hunks_and_a_rename(self):
        patch = """diff --git a/old.ts b/new.ts
--- a/old.ts
+++ b/new.ts
@@ -0,0 +1 @@
+/* @ts-nocheck */
@@ -41 +42 @@
-const x = 2;
+// @ts-ignore
"""
        self.assertEqual(list(scan(patch)), [("b/new.ts", 1, "ts-nocheck"), ("b/new.ts", 42, "ts-ignore")])

    def test_docs_do_not_trigger(self):
        self.assertEqual(list(scan("--- a/README.md\n+++ b/README.md\n@@ -0,0 +1 @@\n+// @ts-ignore\n")), [])

    def test_combined_diff_rejected(self):
        with self.assertRaises(ValueError):
            list(scan("@@@ -1,1 -1,1 +1,1 @@@\n"))

    def test_invalid_input_is_not_clean(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp, "file")
            p.write_text("not a patch", encoding="utf-8")
            self.assertEqual(main(["scan-patch.py", str(p)]), 2)

if __name__ == "__main__":
    unittest.main()
