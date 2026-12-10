# FutureTech AI QA Assistant — GitHub Student Edition

<p align="center">
  <strong>Learn. Build. Test. Automate.</strong>
</p>

<p align="center">
  An educational AI-powered QA assistant built with Python, Playwright and Streamlit.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue" alt="Python">
  <img src="https://img.shields.io/badge/Playwright-Automation-green" alt="Playwright">
  <img src="https://img.shields.io/badge/Streamlit-Application-red" alt="Streamlit">
  <img src="https://img.shields.io/badge/AI-Test%20Generation-purple" alt="AI Test Generation">
  <img src="https://img.shields.io/badge/Project-Free%20Student%20Edition-brightgreen" alt="Free Student Edition">
</p>

---

## 1. About the project

The **FutureTech AI QA Assistant — GitHub Student Edition** is a free educational project designed to introduce students and software professionals to AI-assisted software testing.

The application demonstrates how Python, Playwright, Streamlit and generative AI can work together to support manual QA test design.

Instead of manually inspecting every page element and starting test documentation from scratch, users can inspect an authorised website, collect page information, generate draft manual test cases, review them and export approved cases to Excel.

This project is intended for learning, experimentation and portfolio development.

**Developed as an educational initiative by FutureTech Simulation Academy.**

## 2. What can you do with this application?

The application provides four main workflows.

| Feature | Description |
|---|---|
| Website inspection | Inspect an authorised website page using Playwright. |
| Page element extraction | Capture page information, headings, buttons, form controls and links. |
| Test-case generation | Generate draft manual test cases using local demo mode or optional Gemini integration. |
| Human review | Edit test-case titles, expected results and steps, and manage review status. |
| Excel export | Export approved test cases into an Excel workbook. |

### Application workflow

```text
          WEBSITE URL
               |
               v
      PLAYWRIGHT INSPECTION
               |
               v
       PAGE ELEMENT DATA
               |
               v
      TEST CASE GENERATION
               |
               v
        HUMAN REVIEW
               |
          +----+----+
          |         |
          v         v
       APPROVE    REJECT
          |
          v
      EXCEL EXPORT
          |
          v
    QA TEST DOCUMENTATION
```

## 3. Application screenshots

Add screenshots of your working application to the `docs/screenshots/` folder and update the image paths below.

### Website inspection

![Website Inspection](docs/screenshots/website-inspection.png)

### Test-case generation

![Test Case Generation](docs/screenshots/test-case-generation.png)

### Human review

![Human Review](docs/screenshots/human-review.png)

### Excel export

![Excel Export](docs/screenshots/excel-export.png)

*If you have not added these screenshots yet, you can remove this section temporarily or add the screenshots before publishing.*

## 4. Technology stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Playwright | Browser automation and website inspection |
| Streamlit | Web application interface |
| Gemini API | Optional AI-assisted test-case generation |
| OpenPyXL | Excel workbook generation |
| Pytest | Automated testing |
| Git and GitHub | Source control and project sharing |

## 5. Who can use this project?

This project is suitable for:

- College students learning Python and software testing.
- Manual testers interested in test automation.
- QA engineers exploring AI-assisted testing.
- Automation engineers learning Playwright.
- Working professionals upgrading their technical skills.
- Beginners interested in building practical AI projects.

**Prerequisites**

Basic familiarity with the following is helpful:

- Computers and web browsers.
- Basic Python programming.
- Software testing fundamentals.
- HTML and web application concepts.

You do not need a Gemini API key to start using the local demo mode.

## 6. Project architecture

The application follows a modular Python project structure.

```text
FutureTech-AI-QA-Assistant-Student-Edition/
│
├── app/
│   ├── main.py
│   ├── config.py
│   │
│   ├── ai_engine/
│   │   ├── __init__.py
│   │   ├── excel_exporter.py
│   │   ├── generator.py
│   │   └── review.py
│   │
│   └── crawler/
│       ├── __init__.py
│       ├── page_inspector.py
│       └── url_discovery.py
│
├── assignments/
│   ├── week_01/
│   ├── week_02/
│   ├── week_03/
│   ├── week_04/
│   ├── week_05/
│   └── week_06/
│
├── data/
│   ├── exports/
│   ├── inspection_results/
│   └── screenshots/
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── CAPSTONE_RUBRIC.md
│   ├── LOCAL_VALIDATION.md
│   ├── STUDENT_GUIDE.md
│   └── reference_materials/
│
├── sample_data/
│   └── sample_inspection.json
│
├── tests/
│   ├── test_excel_exporter.py
│   ├── test_generator.py
│   └── test_review.py
│
├── .github/
│   └── workflows/
│       └── python-tests.yml
│
├── .env.example
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── requirements.txt
```

### Important application modules

**`app/main.py`**

Main Streamlit application. Provides the user interface and connects the main application workflows.

**`app/crawler/page_inspector.py`**

Uses Playwright to inspect an authorised website page and collect available page information and elements.

**`app/crawler/url_discovery.py`**

Supports discovery of same-domain pages within the configured limits.

**`app/ai_engine/generator.py`**

Generates draft manual test cases using local demo functionality and optional Gemini integration.

**`app/ai_engine/review.py`**

Supports test-case review and status management.

**`app/ai_engine/excel_exporter.py`**

Creates Excel workbooks from the reviewed test-case data.

**`tests/`**

Contains automated tests for the application's test generation, review and Excel export functionality.

## 7. Installation guide

Follow these steps to run the project on your local computer.

### Step 1: Install Python

Install a compatible Python 3.x version.

Download Python:

https://www.python.org/downloads/

Verify installation:

```bash
python --version
```

### Step 2: Clone the GitHub repository

Open PowerShell, Command Prompt or a terminal.

```bash
git clone https://github.com/YOUR-USERNAME/FutureTech-AI-QA-Assistant-Student-Edition.git
```

Navigate into the project folder:

```bash
cd FutureTech-AI-QA-Assistant-Student-Edition
```

Replace `YOUR-USERNAME` with the GitHub account that owns this repository.

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**

```cmd
.venv\Scripts\activate.bat
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

After activation, your terminal should display:

```text
(.venv)
```

### Step 5: Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Step 6: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 7: Install the Playwright browser

```bash
python -m playwright install chromium
```

### Step 8: Configure environment variables

Create your local `.env` file from the example.

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

Open `.env`.

Example configuration:

```env
# Optional Gemini AI integration
GEMINI_API_KEY=
GEMINI_MODEL=gemini-2.0-flash

# Website inspection limits
MAX_DISCOVERED_PAGES=5
PAGE_TIMEOUT_MS=20000
```

Keep the Gemini API key empty if you want to use local demo mode.

Never commit your real `.env` file or API keys to GitHub.

### Step 9: Start the application

```bash
python -m streamlit run app/main.py
```

Open the local application in your browser:

http://localhost:8501

Congratulations! Your FutureTech AI QA Assistant should now be running locally.

## 8. How to use the application

### Step 1: Inspect a website

1. Open the Inspect Website tab.
2. Enter an authorised website URL.
3. Click Inspect this page.
4. Wait for inspection to complete.
5. Review the extracted page information.

The inspection captures available information such as:

- Requested and actual page URL.
- Page title and HTTP response status.
- Headings.
- Buttons.
- Form controls.
- Links.
- Form and table counts.

The inspection output is saved locally in the configured data directories.

### Step 2: Generate test cases

1. Open Generate Test Cases.
2. Select Local demo or Gemini mode.
3. Click Generate draft cases.
4. Review the generated cases.

**Local demo mode:** Generates basic draft cases using the inspected page information. No API key is required.

**Gemini mode:** Uses the configured Gemini API integration when an API key is available.

### Step 3: Review test cases

1. Open Review Cases.
2. Select a generated test case.
3. Review its title.
4. Review and improve the expected result.
5. Review the manual execution steps.
6. Select an appropriate review status.

Available review statuses include:

- Pending
- Approved
- Needs Review
- Rejected

Always validate generated cases before approving them.

### Step 4: Export approved test cases

1. Open the Export tab.
2. Check the number of approved cases.
3. Select Create approved Excel workbook.
4. Download the generated workbook.
5. Open it in Microsoft Excel or a compatible spreadsheet application.

Only approved test cases are included in the approved-only export.

## 9. Six-week student learning roadmap

Students can use the repository as the foundation for a six-week practical project.

| Week | Learning focus | Practical outcome |
|---|---|---|
| Week 1 | Python, QA fundamentals and project setup | Understand the project and run the application |
| Week 2 | Playwright and website inspection | Extract website elements |
| Week 3 | AI integration and test-case generation | Generate draft test cases |
| Week 4 | Streamlit and human review | Edit and review generated cases |
| Week 5 | Excel reporting and test quality | Export approved test cases |
| Week 6 | Integration and capstone demonstration | Present the completed project |

Detailed weekly assignments are available in the `assignments/` directory.

Additional student reference documents are available in `docs/reference_materials/`.

## 10. Running automated tests

The project includes automated tests using Pytest.

Make sure your virtual environment is activated.

Run:

```bash
python -m pytest -v
```

The test suite covers areas such as:

- Approved-only Excel export.
- Local test-case generation.
- Handling of unnamed controls.
- Form-field test generation.
- Review-status updates.
- Invalid review-status handling.

A successful test run should report that all collected tests passed.

## 11. Configuration and troubleshooting

### Problem: Python is not recognised

Verify your Python installation:

```bash
python --version
```

On Windows, you can also try:

```powershell
py --list
```

### Problem: Virtual environment activation fails

For PowerShell, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Problem: No module named pytest

Activate the virtual environment and install dependencies:

```bash
python -m pip install -r requirements.txt
```

Then:

```bash
python -m pytest -v
```

### Problem: Playwright browser is missing

Run:

```bash
python -m playwright install chromium
```

### Problem: Gemini API error

Check the following:

1. Your `.env` file exists.
2. Your API key is configured correctly.
3. The selected Gemini model is available to your account.
4. Your internet connection is working.
5. You have not exceeded the API provider's limits.

You can continue using local demo mode without Gemini credentials.

### Problem: Streamlit application does not start

Check that your terminal is in the project root and that your virtual environment is activated.

Then run:

```bash
python -m streamlit run app/main.py
```

## 12. Security and responsible testing

This is an educational website-inspection and QA project.

Please follow these rules:

- Inspect only websites that you own or are authorised to test.
- Do not attempt to bypass authentication, MFA, CAPTCHA or other access controls.
- Do not perform load testing or security testing without explicit authorisation.
- Do not upload confidential client information or personal data to external AI services without appropriate approval.
- Never publish API keys, passwords, cookies or access tokens.
- Keep your `.env` file private.
- Treat AI-generated test cases as drafts requiring human review.
- Do not assume that the presence of a control proves its business functionality works.

The current application performs page inspection and draft test-case generation. It is not a replacement for a complete QA process, security audit or accessibility audit.

## 13. Current project limitations

The GitHub Student Edition is an educational starter project.

Its current scope includes basic page inspection, draft test generation, review and approved-only Excel export.

It does not claim to provide:

- Complete functional validation of every website workflow.
- Automatic verification of all business rules.
- Full accessibility compliance certification.
- Complete cross-browser compatibility testing.
- Automatic authentication or MFA bypass.
- Production-grade multi-user access control.
- Enterprise-grade persistent project management.

Students are encouraged to extend the application as part of their learning.

## 14. Future learning and enhancement opportunities

Possible student extensions include:

- Improved accessible-name and label extraction.
- More detailed positive and negative test scenarios.
- Boundary-value test design.
- Better dropdown and custom-widget inspection.
- Advanced AI prompt engineering.
- Multi-page test-case consolidation.
- Test-case traceability.
- Persistent project storage.
- Advanced Excel reporting.
- Test execution tracking.
- Additional browser support.

These are learning and development opportunities, not promises that all features are already implemented.

## 15. Free GitHub project and complete recorded course

### Start learning for free

The GitHub Student Edition gives you access to the educational starter project.

You can clone the repository, run the application, explore the source code and complete the included assignments.

### Want to build the complete application step by step?

Join the **FutureTech AI QA Assistant — Complete Recorded Course**.

The course is designed for learners who want detailed implementation guidance beyond the free starter project.

The planned learning experience includes:

- Tamil and English teaching versions.
- Screen-recorded demonstrations with voice explanations.
- Detailed Python and Playwright code walkthroughs.
- AI integration and prompt engineering.
- Advanced test-case generation.
- Practical assignments.
- Assignment solutions.
- Optional mentor support.

**Explore the complete course:**

[INSERT YOUR GHL COURSE OR SALES PAGE LINK]

*Course access, pricing and mentor-support availability are provided on the course page.*

## 16. Contributing

Students are encouraged to explore the code, learn from the implementation and suggest improvements.

Before submitting contributions:

1. Read `CONTRIBUTING.md`.
2. Create a separate Git branch.
3. Make focused changes.
4. Run the automated tests.
5. Submit a pull request with a clear explanation.

Please do not submit confidential website data, credentials or client information.

## 17. License

This project includes a `LICENSE` file in the repository.

Please read that file before copying, modifying, redistributing or using the project in commercial work.

## 18. About FutureTech Simulation Academy

**FutureTech Simulation Academy** focuses on practical technology learning, software testing, automation, AI and career-oriented project development.

Our goal is to help students and working professionals build practical skills through hands-on projects.

**Learn practical skills. Build real projects. Develop your technology career.**

---

<p align="center">
  <strong>FutureTech Simulation Academy</strong>
  <br>
  Future-ready skills through practical technology learning.
</p>

<p align="center">
  ⭐ If you find this project useful, consider starring the repository and sharing it with other learners.
</p>
