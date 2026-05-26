# 2026 Census Non-Response Follow-Up (NRFU) Assistant 🇨🇦

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://census-ag4xsyc3xuomjavcngafpd.streamlit.app/)

An interactive web application designed for field interviewers conducting the 2026 Census of Population. This tool helps enumerators quickly navigate complex field workflows, reference official scripts, evaluate household eligibility, and determine accurate outcome logging codes while on the go.

The core logic, interview scripts, definitions, and outcome codes in this application are strictly based on the official reference sheet: **2026-55R-ENG.pdf**.

---

## 🚀 Live Application
👉 **[Access the Enumerator Helper App Here](https://census-ag4xsyc3xuomjavcngafpd.streamlit.app/)**
---

## ⚙️ Features

### 1. Pre-Visit Checklist & Strategy Reminders
* Checklist verification for printing Assignment Lists (Form 1B/1U) and cross-referencing Central Management Platform (CMP) updates.
* Quick operational reminders regarding routing logic, cluster finalization, and shift timing adjustments (evenings, weekends, holidays)[cite: 1].

### 2. Live In-Person Interview Script
* Verbatim multi-language introduction script directly mirroring **2026-55R-ENG.pdf**[cite: 1].
* Covers critical legal disclosure statements, the Statistics Act authority framework, and confidentiality assurances[cite: 1].

### 3. Enumeration Decision Engine
* **Lifecycle Constraints:** Automatic exclusion handling for specific vital dates (e.g., babies born on/after May 12, 2026, or deaths prior to May 12, 2026)[cite: 1].
* **Demographic Filters:** Instantly filters target populations (Citizens, Permanent Residents, Refugee Claimants, Permit Holders) from non-target foreign residents[cite: 1].
* **Residency Status Matrix:** Evaluates complex edge cases such as joint custody scheduling, students/temporary summer workers, periodic commuting spouses, and institutionalized stay durations[cite: 1].

### 4. NRFU Outcome Code Directory
* Instant lookup database for primary field resolution codes (e.g., Code 312 for Unoccupied Dwellings, Code 500 for Total Refusals, Code 703 for Moved Occupants)[cite: 1].
* Built-in field helpline references for quick access to identity verification and TTY services[cite: 1].

---

## 💻 Local Setup & Installation

If a coworker wants to run this application locally on their own Mac or Windows computer instead of using the web link, they can follow these steps:

1. **Download the project files:**
   * Click the green **`Code`** button at the top of this GitHub page.
   * Select **`Download ZIP`** and extract the files to your computer.

2. **Open your Terminal (Mac) or Command Prompt (Windows)** and navigate to the folder where you extracted the files:
```bash
   cd /path/to/extracted/census-main
