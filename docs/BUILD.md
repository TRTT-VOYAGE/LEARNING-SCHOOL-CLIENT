# Static Site Build

The Learning School first milestone is a static HTML/CSS Home Screen sample.

## Build locally

Requires Python 3.12 or newer; no third-party packages are needed.

```bash
python scripts/build_site.py
```

The command validates the root `index.html` and creates `dist/index.html`.

## Continuous integration

GitHub Actions runs the same build on pull requests targeting `main`, pushes to `main`, and manual workflow dispatch. A successful run uploads the static output as the `learning-school-static-site` artifact for seven days.

This workflow validates and packages the static sample only. It does not deploy, change GitHub Pages settings, call an API, access WordPress, or connect to a production database. The existing Pages publishing configuration remains unchanged.

## Quality boundary

The validator checks document language, title, main heading, main landmark, responsive viewport metadata, and duplicate IDs. It is a lightweight structural check, not a full WCAG audit or browser compatibility test.
