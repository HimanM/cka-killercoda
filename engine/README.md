# Release checklist

Work from the root of the repository. The course folders are generated. Edit the source in this directory.

1. Update the exercises in `questions.json`, any live overrides in `practice.py` and the affected graders. Update tips and worked answers in `answers/help.json`, including the written variant when it differs.
2. Check the documentation search and Ctrl+F term in `answers/navigation.json` against the current official page and Linux Foundation rules. Keep the supplemental inspection examples in `answers/examples.json` aligned with the applicable IDs.
3. Run `python3 engine/build_scenarios.py`. Review the prompts, tips and answers in the regenerated scenarios. Use a new disposable session for runtime checks.
4. Publish the matching PDF under `docs/` and update the links and page references in the root README. Keep the edition number in the file name and the lesson IDs in the level-two bookmarks. The indexer reads an already typeset PDF. It requires PyMuPDF on the editor’s machine. It checks the question IDs at the bookmarked pages and records source and PDF fingerprints.

```sh
python3 engine/test_guide.py --index docs/CKA-Field-Guide-v18.pdf
python3 engine/test_course.py
python3 engine/test_startup.py
python3 engine/test_advanced.py
python3 engine/test_recovery.py
python3 engine/test_guide.py
python3 web/build.py --output /tmp/cka-site
```

Use the actual edition file name and a fresh output directory. Inspect the regenerated site, PDF and course diff before committing. Push to `main` to run the Pages workflow. After validation, its publish-course job exports only the folders listed in `structure.json`. The job skips unchanged exports and appends a commit to `killercoda` when the course changes. The himan-cka creator profile watches that branch. Compare its Git Commit with the tip of `killercoda`, then open a fresh session and test Check. Keep all source edits on `main`. The published website uses the same task text, worked answers, examples, documentation links and PDF index. Keep the website output outside the repository.

For hosted labs, `python3 exam.py install` continues to work from the root. It installs launchers referring to the implementation here. Keep the clone in place for the session.
