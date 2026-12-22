# Review TypeScript Suppressions

A coding-agent skill for a specific review question: did the patch fix TypeScript, or just hide the diagnostic? See [SKILL.md](SKILL.md).

Run against a saved Git patch with Python 3.8+; no packages or network needed. Use a zero-context Git diff, and review `git diff --cached -U0` separately if necessary. For a release comparison use `git diff -U0 BASE HEAD`. Redirect with a UTF-8 shell (or save as UTF-8 in your editor), then run:

```sh
python scan-patch.py changes.patch
python test-scan.py
python test-git-cli.py
```

0 = no candidates, 1 = review candidates found, 2 = input error. Standalone and trailing comment-shaped text are both flagged. Strings that resemble comments can be false positives; confirm candidates with the actual compiler. A clean scan is not a passing typecheck. For focused review, use Git pathspecs only if you know which files constitute the candidate.

## بالعربي

السكل بتساعدك تفرّق بين إصلاح خطأ TypeScript وإسكاته. السكربت بيعلّم أسطر التعليقات الجديدة اللي بحاجة مراجعة، وما بيعدّل ملفاتك. النتيجة النظيفة ما بتغني عن تشغيل فحص المشروع نفسه.

## Evidence

Motivated by a [developer report about suppression directives](https://www.reddit.com/r/ClaudeAI/comments/1yax7oq/claude_can_ignore_your_claudemd_but_it_cant/), not a measure of frequency. TypeScript documents [expect-error and unused directives](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-9.html#ts-expect-error-comments).

## Related ZoZoPeak projects | مشاريع ZoZoPeak المرتبطة

- [Keep Agent Edits in Scope — scoped Git changes](https://github.com/yazanzozopeak/keep-agent-edits-in-scope)
- [Verify Test Receipts — confirm test execution](https://github.com/yazanzozopeak/verify-test-receipts)
- [Public project directory | دليل جميع المشاريع العامة](https://github.com/yazanzozopeak/zozopeak-tools-showcase/blob/main/PROJECTS.md)

