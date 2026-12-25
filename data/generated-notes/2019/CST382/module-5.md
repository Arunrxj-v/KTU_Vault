# Introduction To Software Testing (CST382) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers test automation and the tool landscape: when automation pays off, which categories of tools exist, how frameworks such as Selenium and JUnit are used, and how automation fits into continuous integration. It ends with practical guidance on tool selection and the pitfalls that make automated suites unmaintainable.

## Why Automate
Automation executes predefined checks without human intervention. Benefits:
- repeatability and speed, especially for regression suites;
- 24x7 execution and parallel/distributed runs;
- precise, unbiased comparison of results and better reports;
- frees testers for exploratory and usability work.
Limitations: tools cannot "understand" requirements, automate only what is checkable, and require programming skill plus maintenance. Tests should be automated when they are stable, repeated often, high-risk, and objectively verifiable. Manual testing remains better for exploratory, usability and ad-hoc testing.

## Tool Categories
- **Test management:** requirements, test cases, execution and defect tracking (e.g. TestLink, Jira).
- **Static analysis:** checkstyle, SonarQube, linters.
- **Unit test frameworks:** JUnit, TestNG, pytest, NUnit, xUnit.
- **Functional/GUI automation:** Selenium, Playwright, Cypress, Appium (mobile).
- **API testing:** Postman, REST Assured, SoapUI.
- **Performance/load:** Apache JMeter, LoadRunner, Gatling.
- **Security:** OWASP ZAP, Burp Suite.
- **Coverage:** JaCoCo, Cobertura, Istanbul.
- **Continuous integration:** Jenkins, GitHub Actions, GitLab CI.
**Exam tip:** Classify a tool by its purpose (functional, performance, unit, static, management) - an easy short-answer question.

## Selenium
Selenium is a browser-automation suite:
- **WebDriver:** language bindings (Java, Python, C#, ...) driving a real browser through its driver (ChromeDriver, GeckoDriver).
- **IDE:** record/playback extension for quick prototypes (not for production suites).
- **Grid:** distributes tests across browsers and machines in parallel.
- Locators: id, name, CSS selector, XPath. Common patterns are Page Object Model, explicit waits (better than fixed sleeps), and data-driven tests. Selenium tests are black-box system tests of the web UI.

## Unit Frameworks - JUnit/TestNG
JUnit provides annotations (`@Test`, `@BeforeEach`, `@AfterEach`, `@BeforeAll`), assertions (`assertEquals`, `assertTrue`, `assertThrows`), test runners and reports. TestNG adds dependencies, groups, parameters and parallel execution. Good unit tests are fast, isolated, deterministic and follow Arrange-Act-Assert. Other ecosystems: pytest (fixtures, parametrization), NUnit/xUnit for .NET.

## Test Doubles
When a unit depends on a database, network or time, replace it: **dummy** (just fills a parameter), **stub** (canned response), **spy** (records calls), **mock** (expects specific interactions), **fake** (working but simplified implementation, e.g. an in-memory repository). Mocking frameworks: Mockito, unittest.mock.

## Automation in CI
A typical pipeline: commit -> build -> unit tests -> integration tests -> deploy to test environment -> functional/regression tests -> report. Failures block promotion. Benefits are fast feedback and a living regression suite. Tests must be deterministic; flaky tests (timing, ordering, shared state) erode trust and should be fixed or quarantined.

## Tool Selection and Best Practices
Selection criteria: requirements and environment, supported technologies, ease of use, cost/licensing, reporting, integration with CI and version control, community support and vendor stability.
Best practices: pyramid of tests (many unit, fewer integration, few UI), independent test data, meaningful assertions, version control for test code, review like production code, measure coverage but do not chase 100%, and keep manual exploratory testing alongside automation.

## Quick self-check
1. *When is a test a poor candidate for automation?* - When it is exploratory, usability-oriented, run rarely, or expected to change constantly.
2. *What is the difference between a stub and a mock?* - A stub returns canned data; a mock verifies that expected interactions occurred.
3. *What is a flaky test?* - A test that passes and fails non-deterministically on unchanged code, usually due to timing or shared state.
