# Contributing to CyberPulse CLI

Thank you for your interest in contributing to **CyberPulse CLI**! We welcome bug reports, feature requests, documentation improvements, and pull requests.

## How to Contribute

### 1. Reporting Bugs
- Check existing [Issues](https://github.com) to make sure the problem hasn't already been reported.
- Use the **Bug Report** template and include your OS version, Python version, and steps to reproduce.

### 2. Suggesting Features
- Open an issue using the **Feature Request** template describing the use case and expected behavior.

### 3. Submitting a Pull Request
1. **Fork** the repository and create a new branch from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
2. **Set up your environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   pip install pytest
   ```
3. **Run tests** to ensure everything passes:
   ```bash
   pytest
   ```
4. **Commit your changes** using clear messages and push to your fork.
5. Open a **Pull Request** describing what you changed and why.

## Code Style
- Follow standard **PEP 8** guidelines for Python code.
- Keep CLI commands clean, documented, and user-friendly.
