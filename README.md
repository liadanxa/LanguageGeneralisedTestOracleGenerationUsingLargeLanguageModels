# LLM-Driven Test Oracle Generation (BugsInPy + Defects4J)

This repository contains the experimentation artefacts, scripts, and results for a master’s thesis project on **automatically generating test oracles with LLMs** across **Python (BugsInPy/Tests4Py)** and **Java (Defects4J/EvoRepair)** settings.

The repo is organised so that you can:
- reproduce oracle generations,
- inspect prompts and intermediate artefacts,
- run the produced oracles against passing/failing tests,
- and review the exported result sheets.

---

## Key external resources (benchmarks + baselines)

### Java ecosystem
- **Defects4J**: https://github.com/rjust/defects4j.git  
- **EvoRepair**: https://github.com/nus-apr/evoRepair.git  
- **EvoRepair Artifact**:  
  https://figshare.com/s/d800c8b6498d207f2cdd?file=42905476  

**EvoRepair Artifact navigation:**
- **Reference Java oracles**: `defects4j-instrumented/`
- **Procured Java tests (from EvoRepair results)**: `experimental-results/`

### Python ecosystem
- **BugsInPy**: https://github.com/soarsmu/BugsInPy.git  
- **Tests4Py**: https://github.com/smythi93/Tests4Py.git  

---

## Requirements

### Python
- **Python 3.13.2** (used for this project)

### `requirements.txt`
A `requirements.txt` should be present at the repository root (or is expected to be added) to pin the Python dependencies used for:
- prompt orchestration,
- JSON handling,
- running experiments,
- and exporting results (`.xlsx`, etc.).

> Path constants in scripts will need to be adapted according to your own environment.

---

## Setup (recommended)

```bash
# 1) Create and activate a virtual environment
python3.13 -m venv .venv
source .venv/bin/activate

# 2) Install Python dependencies
pip install -r requirements.txt
