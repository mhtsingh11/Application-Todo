# DemoQA UI tests

Java, Selenium, TestNG and the Page Object Model against https://demoqa.com/.

## Requirements
JDK 11+, Maven, Google Chrome and internet access.

## Run
    mvn test
    mvn test -Dheadless=true

## Layout (under src/test/java/com/demoqa)
- `base/`  browser setup, teardown, screenshot on failure
- `pages/` one page object per page (locators and actions)
- `tests/` TestNG tests and assertions

Reports: `target/surefire-reports/index.html`. Failure screenshots: `target/screenshots/`.

## Add a test
Create a page class that extends `BasePage`, then a test class in `tests/` that
extends `BaseTest`. `testng.xml` picks it up automatically.
