# PassGuard — Password Strength & Breach Checker

A Python-based password security tool that evaluates password strength, checks known data breaches, and generates secure passphrases through a local web dashboard.

## Features

- Password strength analysis (Weak, Medium, Strong).
- Checks length, uppercase, lowercase, numbers, and symbols.
- Common password detection.
- Educational entropy estimation.
- Optional breach checking using the HIBP API.
- Secure passphrase generation.
- Local Flask web dashboard and CLI.
- Automated tests using pytest.

## Tech Stack

Python · Flask · HTML · CSS · JavaScript · Pytest

## Installation

```bash
git clone <https://github.com/mazinmattar184/PassGuard.git>
cd PassGuard
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Start the web dashboard:

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

Run the CLI:

```bash
python cli.py
```

Run tests:

```bash
pytest -v
```

## Privacy & Security

- Passwords are not stored or logged.
- HIBP checks use the k-anonymity range API.
- The dashboard runs locally on `127.0.0.1`.
- Use only passwords you own or are authorized to test.

**Note:** Entropy estimates are educational and do not guarantee real-world security.

## Project Structure

```text
PassGuard/
├── app.py
├── passguard.py
├── breach_checker.py
├── cli.py
├── requirements.txt
├── templates/
├── static/
└── tests/
```

## Testing

Automated tests cover password analysis and breach-checking logic. Network requests are mocked during testing.

---

**SkillMe Internship — Week 1: Python Password Rules**
