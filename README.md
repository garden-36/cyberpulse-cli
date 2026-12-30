<div align="center">
  <h1>⚡ CyberPulse CLI</h1>
  <p><b>A cyberpunk-styled command-line utility for fast automation, system diagnostics, and terminal workflows.</b></p>

  <!-- Quick Download Badges -->
  <p>
    <a href="https://github.com/garden-36/cyberpulse-cli/releases/download/v1.0.0/CyberPulse-Setup.msi">
      <img src="https://shields.io" alt="Download MSI" />
    </a>
    <a href="https://github.com/garden-36/cyberpulse-cli/releases/download/v1.0.0/install.ps1">
      <img src="https://shields.io" alt="Download PS1" />
    </a>
  </p>

  <p>
    <img src="https://shields.io" alt="License" />
  </p>
</div>

---

### 📥 Quick Install (Windows)

* **MSI Installer:** Download [`CyberPulse-Setup.msi`](https://github.com/garden-36/cyberpulse-cli/releases/download/v1.0.0/CyberPulse-Setup.msi) and run the setup wizard.
* **PowerShell Script (`.ps1`):** Download [`install.ps1`](https://github.com/garden-36/cyberpulse-cli/releases/download/v1.0.0/install.ps1) directly or run this one-liner in PowerShell:
  ```powershell
  irm https://github.com | iex
  ```

---

### 🚀 Features
- **Fast Execution:** Clean, minimalist CLI interface with neon-styled terminal output.
- **Modular Architecture:** Easily extendable with custom scripts and commands.
- **Cross-Platform:** Ready for Windows (`.msi` / `.ps1`), Linux, and macOS.

---

### 🛠️ Manual Installation (From Source)

If you prefer running the Python source code directly:

```bash
# Clone the repository
git clone https://github.com/garden-36/cyberpulse-cli/releases/
cd cyberpulse-cli

# Install dependencies
pip install -r requirements.txt

# Run the tool
python src/main.py scan
```

---

### 💻 Usage Examples

```bash
# Run system module diagnostics
cyberpulse scan

# Check active signal and latency
cyberpulse pulse
```

---

### 📄 License
Distributed under the MIT License. See `LICENSE` for more information.
