# OMEGA Digital Shredder

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-00D4FF?style=for-the-badge)
![Cybersecurity](https://img.shields.io/badge/Cybersecurity-Forensic%20Erasure-FF2D95?style=for-the-badge)
![License](https://img.shields.io/badge/License-Research%20Use%20Only-5B5B5B?style=for-the-badge)

</div>

> A precision-grade desktop utility for permanent digital destruction.

![Shredder Demo](assets/demo.gif)

## Mission Brief

OMEGA Digital Shredder is a cyberpunk-styled forensic deletion utility engineered for secure file sanitization, data destruction, and metadata scrubbing at the OS level. Built with CustomTkinter, the tool provides a minimal command-free desktop experience while applying destructive overwrite strategies designed to exceed conventional deletion workflows.

## Features & Forensics

- 1-Pass Zero Overwrite: Writes a full binary zero pattern to the target file to perform a fast baseline wipe.
- 3-Pass DoD 5220.22-M Standard: Applies multiple overwrite passes to meet recognized federal-style destruction criteria.
- 7-Pass Cryptographic Wipe: Uses high-entropy noise generation to emulate a cryptographic erase pattern with aggressive data scrubbing.
- Byte-Level Physical Overwrite: Opens files at the raw byte level, rewriting sectors in 4MB chunks to reduce RAM overhead while maximizing wipe coverage.
- Hardware-Write Enforcement: Uses `os.fsync()` to flush buffers and force the operating system to commit writes to disk, hardening the destruction path.
- Metadata Scrambling: Renames the target file to a randomly generated cryptographic string before final deletion to disrupt original file naming in the OS Master File Table (MFT).
- Desktop Forensics Interface: Bundles the destructive workflow in a sleek GUI with focused operational control.
- Secure Destruction Workflow: Ensures the final file lifecycle is designed to remove evidence that would otherwise remain recoverable via standard digital forensic techniques.

## Installation & Execution

1. Clone the repository:

```bash
git clone https://github.com/your-username/omega-digital-shredder.git
cd omega-digital-shredder
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Launch the application:

```bash
python shredder.py
```

## Operational Overview

The utility is designed for professional security testing and forensic research environments. It performs direct overwrite operations against file contents, uses structured wipe cycles, and corrupts the original metadata path before destroying the file entry itself.

## Warning & Disclaimer

WARNING: Files erased using this utility are intentionally overwritten and renamed to prevent standard recovery. In practical terms, once the sanitization process completes, the original file content cannot be recovered using normal forensic recovery methods. This tool is designed for destruction and is not a reversible data management utility.

By using OMEGA Digital Shredder, the user assumes full responsibility for the consequences of erasing any file or dataset. The developer and contributors are not liable for data loss, legal exposure, regulatory violations, or any damages resulting from the use of this software. Use only in authorized, compliant, and legally approved environments.

## License

This project is provided for research, cybersecurity evaluation, and authorized forensic workflow scenarios only. Use in compliance with local laws, corporate policies, and ethical guidelines.

---

Built for controlled destruction. Engineered for secure erase.
