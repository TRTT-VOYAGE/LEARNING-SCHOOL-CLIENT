# MCQ Pathshala BD — Android Demo

**Package:** `com.trttvoyage.mcqpathshala`  
**Language:** Kotlin  
**UI:** Jetpack Compose  
**Backend:** None — local demo content only

This Android project is isolated under `06-android-demo/`. The existing browser demo, root `index.html`, and all other repository folders are intentionally left unchanged.

## Current milestone

Steps 1–5 provide:
- Android Gradle project configuration.
- Kotlin/Compose application entry point.
- Home screen with today's free sample MCQ and a large live-search field for the bundled demo question bank; matching questions display their correct answer and explanation.
- Local search suggestions derived only from the bundled Demo question bank; selecting a suggestion fills the Home search field.
- Search history stored locally on the device (up to 8 recent entries), with duplicate suppression and a clear-history action. A query is saved only when submitted or selected.
- Live Exam and Book Store entry buttons.
- Four-item bottom navigation (Home, Question, Exam, Book).
- Working Question Bank with BCS, Bank and Primary category filters.
- Three demo questions per category, with answer reveal and short explanations.
- Timed MCQ Exam with 10 questions, four options per question, a 10-minute countdown and Next navigation.
- Detailed Result screen with score, percentage, correct/wrong/unanswered counts, elapsed time and per-question answer explanations.
- Pure Kotlin exam-scoring helper with JVM unit tests for full score, mixed/correct/incorrect/unanswered answers, empty exams and mismatched input validation.
- Restart action to take the demo exam again.
- Bottom-navigation state preservation so changing tabs does not discard the current screen's saveable selections and progress.
- Deadline-based exam countdown: time continues to elapse while the Exam tab is hidden and is recalculated when the user returns; the deadline is saveable across Activity recreation.
- Book Store with six illustrative demo book cards, categories, descriptions, clearly labelled sample prices, and a “কিনুন” button that only explains demo ordering is inactive.
- Book Store explicitly has no purchase, order, payment or backend functionality.

No network calls, credentials, WordPress endpoints, or WooCommerce integration are included.

## Project structure

```text
06-android-demo/
├── README.md
├── .gitignore
├── settings.gradle.kts
├── build.gradle.kts
├── gradle.properties
├── app/
│   ├── build.gradle.kts
│   ├── proguard-rules.pro
│   └── src/
│       ├── main/
│       │   ├── AndroidManifest.xml
│       │   ├── java/com/trttvoyage/mcqpathshala/
│       │   │   └── MainActivity.kt
│       │   └── res/values/
│       │       └── strings.xml
│       └── test/java/com/trttvoyage/mcqpathshala/
│           └── .gitkeep
└── screenshots/
    └── .gitkeep
```

Future Kotlin packages will be added under the same application namespace:
- `data/model/` — typed demo/API models.
- `data/repository/` — repository interfaces and demo implementations.
- `navigation/` — app navigation.
- `ui/screens/` — Home, Question Bank, Exam, Result and Book Store.
- `ui/theme/` — shared theme and design tokens.

## Open in Android Studio

1. Download or clone this repository.
2. In Android Studio choose **File → Open**.
3. Select the `06-android-demo` folder (not the repository root).
4. Wait for Gradle sync to finish.
5. Select the `app` run configuration and press **Run ▶**.

The project uses Gradle 8.9 and Android Gradle Plugin 8.7.3. If Android Studio asks to install Android SDK Platform 35, approve the SDK installation.

This source milestone does not include the Gradle wrapper binary. The repository-level GitHub Actions workflow `.github/workflows/android-demo-build.yml` installs Gradle 8.9, uses the Ubuntu runner's Android command-line tools to install Android SDK Platform 35, then runs `assembleDebug` and `testDebugUnitTest` for this project. The workflow uploads the debug APK as a 14-day artifact when the build succeeds. In Android Studio, use its configured Gradle installation or install Gradle 8.9.

## Demo boundary and future API seam

UI code does not call a WordPress URL. Later steps will introduce repository interfaces and a demo repository first; a WordPress REST implementation can then be added behind the same interfaces after the Owner supplies a sanitized API specification and approved staging environment.

All current questions and content are illustrative. No live exam, account, payment, backend, or production feature is claimed.
