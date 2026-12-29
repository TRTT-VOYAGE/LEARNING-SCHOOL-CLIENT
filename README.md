# TRTT DIAMOND KING AI PLATFORM

Bangla-first AI education platform by Abu Taher, Founder of TRTT VOYAGE.

## What it does

A Bangla-first learning and exam-practice experience with a searchable question bank and timed MCQ exams.

## Who it is for

Students, schools and coaching centres.

## Available features

- Browse preparation categories, subjects and chapters.
- Search categories, subjects and chapters.
- Practise sample MCQ questions by subject or chapter.
- Take timed sample exams and review answers, scores and explanations.
- View sample exam history and learning progress.
- Use the demo admin panel to manage sample questions, exams, subjects, categories and packages.

**Current limits:** This is a browser-based demo. Demo records are fictional and stored in the current browser. Login screens are navigation prototypes, not real authentication. Book Store and Bangla AI Tutor are not available in this build. No live school accounts, cloud sync, payment service or production backend is connected.

## How to run

Requires Python 3.12+ and Node.js 22+ for the repository validation/build checks.

From the repository root, start the web demo:

```bash
python -m http.server 8000
```

Open http://localhost:8000 in your browser.

Validate and build the static site:

```bash
node --check assets/app.js
python scripts/build_site.py
```

No APK or verified public web-release link is published yet.

## Status

In development — preparing for launch.

Guided by TRTT LOOP BOSS governance. Human leads. AI assists. GitHub proves.
