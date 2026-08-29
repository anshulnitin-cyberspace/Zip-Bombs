# 💣 Zip Bomb Generator

A **cross-platform Python utility** for generating **Zip Bombs (Zip of Death)** — archives that decompress to petabytes of data from kilobytes of disk space. Supports **nested exponential expansion** and **flat many-file** techniques, plus a **zip quine** that extracts to itself.

[![Language](https://img.shields.io/badge/Language-Python%203.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/anshulnitin-cyberspace/Zip-Bombs)
[![License](https://img.shields.io/badge/License-MIT-orange?style=for-the-badge&logo=opensourceinitiative&logoColor=white)](https://github.com/anshulnitin-cyberspace/Zip-Bombs/blob/main/LICENSE)
[![Category](https://img.shields.io/badge/Category-Cyber%20Security%20Education-red?style=for-the-badge&logo=security&logoColor=white)](https://github.com/anshulnitin-cyberspace)

---

**Educational tool demonstrating compression algorithm limits and archive format vulnerabilities.**

---

## ✨ Features

### 🧬 Nested Exponential Bomb
- **Recursive layering** — Each layer multiplies size by ~1,032× using DEFLATE compression
- **Configurable depth** — Automatically calculates layers needed for target petabyte size
- **Zero-content payload** — Uses all-zero bytes for maximum compression ratio

### 📦 Flat Many-File Bomb
- **Overlapping blocks technique** — Based on David Fifield's research
- **Massive file counts** — Creates millions of 10 MB zero-files in a single archive
- **No nesting required** — Achieves extreme ratios in a single DEFLATE pass

### ♾️ Zip Quine
- **Self-reproducing archive** — Extracts to an identical copy of itself
- **Infinite recursion** — Demonstrates zip format self-reference vulnerability

### 🎯 Flexible CLI
- Target size in **petabytes** (default: 6.66 PB)
- Choose **nested** or **flat** generation strategy
- Configurable base layer size for nested bombs

---

## 📁 Project Structure

```
zip-bombs/
├── bombing.py          # Core generator: nested, flat, and quine implementations
├── README.md           # Documentation
├── LICENSE             # MIT License
└── requirements.txt    # (stdlib only — no external deps)
```

---

## 🧩 How It Works

### 1. Nested Exponential Expansion

```
Layer 0: 10 MB of zeros (base payload)
    ↓ ZIP_DEFLATED (1032× compression)
Layer 1: ~10 KB zip containing 1024 copies of Layer 0
    ↓ ZIP_DEFLATED
Layer 2: ~10 bytes zip containing 1024 copies of Layer 1
    ...
Layer N: Final bomb (kilobytes on disk, petabytes when extracted)
```

Each layer packs ~1,024 copies of the previous layer. DEFLATE compresses the repeating zeros to near-zero size. After ~6 layers you exceed 1 PB decompressed.

### 2. Flat Many-File Technique

Creates a single archive with **millions of independent files**, each containing 10 MB of zeros. Since each file compresses independently to ~10 KB, the archive grows linearly while decompressed size grows proportionally to file count.

### 3. Zip Quine (Self-Extracting Archive)

A minimal valid ZIP file whose sole entry is a stored (uncompressed) copy of itself. When extracted, it produces an identical file — enabling infinite extraction loops.

---

## 📋 Prerequisites

| Requirement | Version |
|-------------|---------|
| **Python** | 3.8 or higher |
| **Standard Library** | `zipfile`, `argparse`, `io`, `math`, `zlib`, `struct` |

> **No external dependencies** — uses only Python stdlib.

---

## 🚀 Usage

### Command Syntax

```bash
python bombing.py [options]
```

| Option | Description | Default |
|--------|-------------|---------|
| `--size` | Target decompressed size in **PB** | `6.66` |
| `--output` | Output filename | `zod.zip` |
| `--type` | Bomb type: `nested` or `flat` | `nested` |
| `--base-mb` | Base layer size in MB (nested only) | `10` |

### Generate a Nested Zip Bomb (6.66 PB)

```bash
python bombing.py --size 6.66 --output zod.zip --type nested
```

**Output:**
```
============================================================
  ZIP BOMB GENERATOR (Zip of Death)
  ⚠️  For educational/research purposes only
============================================================

Target: 6.66 PB
Base layer: 10 MB of zeros
Layers needed: 6
Expected expansion: 1.10e+18x

Creating layer 1/6...
  Layer 1 size: 10.24 KB
Creating layer 2/6...
  Layer 2 size: 10.00 KB
Creating layer 3/6...
  Layer 3 size: 10.00 KB
Creating layer 4/6...
  Layer 4 size: 10.00 KB
Creating layer 5/6...
  Layer 5 size: 10.00 KB
Creating layer 6/6...
  Layer 6 size: 10.00 KB

✓ Created: zod.zip
  Bomb size: 10.00 KB
  Decompressed: 6.66 PB
  Compression ratio: 7.20e+11:1

⚠️  WARNING: Extracting this file will consume massive resources!
   Only extract in isolated environments with resource limits.
```

### Generate a Flat Zip Bomb (1 PB)

```bash
python bombing.py --size 1 --output flatbomb.zip --type flat
```

### Generate a Zip Quine

```bash
python bombing.py --output quine.zip
# (quine type doesn't use --size or --type flags)
```

---

## ⚖️ Ethical & Legal Disclaimer

> ⚠️ **Warning:** Zip bombs are **denial-of-service weapons**. Extracting them can exhaust disk space, memory, and CPU, crashing systems and services.
>
> - **Never** deploy against targets you do not own or have explicit written authorization to test.
> - **Only** extract in isolated, resource-limited environments (containers, VMs with quotas, air-gapped lab machines).
> - This tool is provided strictly for **educational research** on compression algorithms, archive format vulnerabilities, and defensive mitigation strategies.
> - Unauthorized use may violate computer misuse laws and acceptable-use policies.

---

## 📄 License

This project is open-source and available under the **MIT License**.

---

## 🔬 References & Further Reading

- **David Fifield** — *"A Better Zip Bomb"* (2019) — Flat overlapping-blocks technique
- **Russ Cox** — *"Zip Files All The Way Down"* — Zip quine construction
- **OWASP** — *Unrestricted File Upload* — Mitigating archive extraction attacks
- **CVE-2021-42013** — Path traversal via archive extraction (real-world impact)

---

**Built for cyber security education • CS & Cyber Security @ SRMIST**

[![GitHub](https://img.shields.io/badge/GitHub-anshulnitin--cyberspace-181717?style=flat&logo=github)](https://github.com/anshulnitin-cyberspace)