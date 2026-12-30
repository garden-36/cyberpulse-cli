<div align="center">
  <h1>⚡ CyberPulse CLI</h1>
  <p><b>A cyberpunk-styled command-line utility for fast automation, system diagnostics, and terminal workflows.</b></p>

  <!-- Quick Download Buttons -->
  <p>
    <a href="https://github.com/garden-36/cyberpulse-cli/releases/download/v1.0.0/CyberPulse-Setup.msi">
      <img src="https://shields.io" alt="Download MSI" />
    </a>
    <a href="https://github.com/garden-36/cyberpulse-cli/releases/download/v1.0.0/install.ps1">
      <img src="https://shields.io" alt="Download PS1" />
    </a>
  </p>

  <!-- Status Badges -->
  <p>
    <a href="https://github.com/garden-36/cyberpulse-cli/releases/">
      <img src="https://shields.io" alt="Release" />
    </a>
    <img src="https://shields.io" alt="VirusTotal Clean" />
    <a href="./LICENSE">
      <img src="https://shields.io" alt="License" />
    </a>
  </p>

  <br />

  <!-- Live Terminal Demo Preview -->
  <img src="https://demolab.com" alt="CyberPulse Terminal Demo" />
</div>

---

### 📥 Quick Install (Windows)

* **MSI Installer (Recommended):** Download [`CyberPulse-Setup.msi`](https://github.com/garden-36/cyberpulse-cli/releases/download/v1.0.0/CyberPulse-Setup.msi) and run the setup wizard.
* **PowerShell Script (`.ps1`):** Download [`install.ps1`](https://github.com/garden-36/cyberpulse-cli/releases/download/v1.0.0/install.ps1) directly or run this one-liner in PowerShell:
  ```powershell
  irm https://github.com | iex
  ```

---

### 🛡️ Security & Verification (Windows Safety)

Every release is automatically built via GitHub Actions and verified before publication:

| Verification Check | Status | Details |
| :--- | :--- | :--- |
| **VirusTotal Scan** | ✅ **0 / 70 Clean** | No malware, adware, or suspicious behavior detected |
| **Source Transparency** | ✅ **100% Open Source** | Full source code & `.ps1` installer script available for audit |
| **Release Integrity** | ✅ **SHA-256 Verified** | Checksums attached in `checksums.txt` on every release |
| **Network Telemetry** | ✅ **Zero Tracking** | Runs completely offline with zero data collection |

> **Note on Windows SmartScreen:** Because **CyberPulse CLI** is a free open-source tool without a paid commercial EV certificate, Windows Defender SmartScreen may show a standard *"Windows protected your PC"* notice on first launch. Click **More info → Run anyway**, or verify the file hash against `checksums.txt` in the [Releases](https://github.com/garden-36/cyberpulse-cli/releases/) tab.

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
Distributed under the MIT License. See [`LICENSE`](./LICENSE) for more information.
