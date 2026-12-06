# Publishing checklist

Repository: **https://github.com/amonisachicken/easur-qt-theme** (created).

1. Review `README.md`, `docs/scope.md`, `docs/pantheon.md`, `NOTICE`, `AUTHORS`.
2. Confirm the tree contains only GPL-3.0-compatible Kvantum assets and the
   GPL-3.0 `LICENSE`.
3. Regenerate the accent matrix before tagging:
   `python tools/make_palettes.py && python tools/make_accents.py`.
4. Run `easysur-qt doctor` on a Pantheon host and smoke-test:
   `easysur-qt run --x11 gwenview`, `easysur-qt run --qt5 qt5ct`,
   `easysur-qt blur status`.
5. Push the initial commit; tag `v0.7.0` when releasing.
6. AUR is not accepting new registrations; keep the PKGBUILD for later / other
   distribution packaging instead.
