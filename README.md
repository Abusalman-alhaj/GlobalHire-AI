# 🌍 GlobalHire AI

<p align="center">
  <strong>Your Career. Without Borders.</strong>
</p>

<p align="center">
  AI-Powered Global Job Discovery, Career Intelligence & Application Automation
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-macOS%20%7C%20Windows%20%7C%20Linux-blue" />
  <img src="https://img.shields.io/badge/Frontend-React%20%2B%20TypeScript-3178C6" />
  <img src="https://img.shields.io/badge/Backend-Python%20%2B%20FastAPI-green" />
  <img src="https://img.shields.io/badge/AI-Multi--LLM-orange" />
  <img src="https://img.shields.io/badge/Desktop-Tauri%20v2-purple" />
  <img src="https://img.shields.io/badge/License-MIT-lightgrey" />
</p>

---

## 🌐 About GlobalHire AI

Finding the right job should not be limited by geographical boundaries.

GlobalHire AI is an AI-powered international job search and application platform designed to help people discover career opportunities worldwide, evaluate their compatibility with employers, understand international employment requirements, and streamline the job application process.

Whether someone is looking for opportunities in Europe, North America, Asia-Pacific, the Middle East, or elsewhere, GlobalHire AI aims to make international career exploration more accessible and intelligent.

Unlike traditional job search platforms, GlobalHire AI combines AI-powered job discovery, resume intelligence, international mobility insights, and application automation in one platform.

### Our Mission

To make global career opportunities more accessible by removing the complexity of international job searching and helping people connect with opportunities beyond their borders.

---

## ✨ Core Features

### 🌍 1. Global Job Discovery

Discover employment opportunities across international markets.

- Search jobs across multiple countries and regions.
- Discover opportunities from different industries.
- Search by job title, skills, experience and location.
- Explore international employers and companies.
- Support multiple job platforms through a plugin-based architecture.
- Filter opportunities by employment type and workplace arrangement.

### 🤖 2. AI-Powered Job Matching

Find opportunities that genuinely match your professional profile.

- AI-powered resume analysis.
- Job description and skill matching.
- Experience and qualification comparison.
- Job compatibility scoring.
- Identify missing skills and requirements.
- Explain why a job matches your profile.
- Rank opportunities based on relevance.

### ✈️ 3. International Career Mobility

Understand employment opportunities and mobility requirements across countries.

**International employment filters:**

- Visa sponsorship available.
- Relocation assistance provided.
- Remote opportunities.
- Hybrid and on-site opportunities.
- International applicants welcome.
- Work permit requirements.
- Existing work authorization requirements.
- Country-specific employment eligibility.

Help candidates identify employers that may support international recruitment and relocation.

*Important: Sponsorship, relocation and work authorization information should be verified against the employer's actual job posting. AI-generated assessments are not guarantees of visa eligibility.*

### 📄 4. AI Resume Intelligence

Create stronger applications for international opportunities.

- Upload and analyze existing resumes.
- Extract skills, experience and qualifications.
- Tailor resumes to individual job descriptions.
- Generate ATS-friendly resumes.
- Identify missing qualifications.
- Generate personalized cover letters.
- Maintain multiple resume versions.

### ⚡ 5. Intelligent Application Automation

Reduce repetitive application work.

- AI-powered browser automation.
- Automated application form assistance.
- Resume and document uploads.
- Screening question assistance.
- Support for multiple applicant tracking systems.
- Application status tracking.
- Human review before submission.

### 🧠 6. Self-Learning AI Memory

Improve automation through accumulated experience.

- Remember ATS navigation patterns.
- Store application workflow knowledge.
- Reuse previously successful form strategies.
- Learn from failed application attempts.
- Maintain reusable question-and-answer knowledge.

### 📊 7. Career Dashboard

Manage your international job search in one place.

- Saved opportunities.
- Application tracking.
- Job match scores.
- Country-wise opportunity tracking.
- Application success analytics.
- Resume performance insights.
- Interview preparation progress.

### 🌎 8. Global Career Intelligence

Help candidates make informed international career decisions.

- Compare opportunities across countries.
- Research employers and industries.
- Understand salary information and currencies.
- Identify employment requirements.
- Explore relocation considerations.
- Compare remote and international employment opportunities.

---

## 🖥️ Platform Support

GlobalHire AI is designed around a cross-platform desktop architecture.

| Platform | Support |
|---|---|
| Windows | Planned / target |
| macOS | Planned / target |
| Linux | Planned / target |
| Web application | Future expansion |

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Desktop Framework | Tauri 2 |
| Frontend | React |
| Programming Language | TypeScript |
| Backend | Python |
| API Framework | FastAPI |
| AI Orchestration | LangGraph, LangChain |
| LLM Providers | OpenAI, Anthropic Claude, AWS Bedrock |
| Browser Automation | Playwright, browser-use |
| Database | SQLite |
| Data Storage | Local JSON and SQLite |
| Package Management | npm, uv |
| Desktop Backend | Rust |

---

## 🏗️ Architecture

GlobalHire AI follows a modular architecture separating the desktop interface, backend services, AI agents and browser automation.

```text
                 GLOBALHIRE AI
                       |
          +------------+------------+
          |                         |
     Tauri Desktop              React UI
       (Rust)                  (TypeScript)
          |                         |
          +------------+------------+
                       |
                FastAPI Backend
                       |
       +---------------+---------------+
       |               |               |
   AI Agents       Job Engine     User Profile
       |               |               |
   LangGraph       Job Sources     Resume Parser
   LangChain       Job Matching    Skill Analysis
       |               |               |
       +---------------+---------------+
                       |
              Browser Automation
                       |
                   Playwright
                       |
          +------------+------------+
          |            |            |
       LinkedIn      Indeed       Other
          |            |         Platforms
          +------------+------------+
                       |
                Application Engine
                       |
                ATS Integrations
                       |
               SQLite / JSON Storage
```

---

## 🔍 Job Discovery Sources

The platform is designed for a plugin-based job discovery system.

Potential integrations include:

- LinkedIn
- Indeed
- SEEK
- Naukri
- Reed
- StepStone
- Greenhouse
- Lever
- Workday
- SmartRecruiters
- Other supported job sources.

Each integration should respect the respective platform's terms, access restrictions and rate limits. Official APIs and permitted access methods should be preferred.

---

## 🚀 Quick Start

### Prerequisites

| Requirement | Version |
|---|---|
| Node.js | 18+ |
| Rust | 1.77+ |
| Python | 3.13+ |
| uv | Latest |
| Git | Latest |

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/globalhire-ai.git

cd globalhire-ai
```

### Install Frontend Dependencies

```bash
npm install
```

### Install Python Dependencies

```bash
uv sync
```

### Install Browser

```bash
uv run python -m playwright install chromium
```

### Start Backend

```bash
uv run python backend/main.py
```

### Start Frontend

```bash
npm run dev
```

### Launch Desktop Application

```bash
cargo tauri dev
```

*Development instructions will be finalized alongside the initial implementation.*

---

## 📁 Project Structure

```text
GlobalHire-AI/
│
├── src/
│   ├── pages/
│   ├── components/
│   └── lib/
│
├── backend/
│   ├── main.py
│   ├── core/
│   ├── agents/
│   ├── job_sources/
│   ├── matching/
│   ├── resume/
│   ├── mobility/
│   ├── applications/
│   └── memory/
│
├── src-tauri/
│   ├── src/
│   └── tauri.conf.json
│
├── cli/
│
├── plugins/
│
├── docs/
│
├── scripts/
│
├── tests/
│
├── README.md
├── LICENSE
└── pyproject.toml
```

---

## 🗺️ Development Roadmap

### Phase 1 — Foundation
- [ ] Initialize GlobalHire AI repository.
- [ ] Build desktop application shell.
- [ ] Develop user profile management.
- [ ] Implement resume upload and parsing.
- [ ] Integrate LLM providers.

### Phase 2 — Global Job Discovery
- [ ] Develop job source plugin architecture.
- [ ] Implement international job collection.
- [ ] Add country and location filters.
- [ ] Implement remote, hybrid and on-site filters.
- [ ] Build job search dashboard.

### Phase 3 — AI Intelligence
- [ ] Implement AI resume analysis.
- [ ] Develop job compatibility scoring.
- [ ] Build AI resume tailoring.
- [ ] Generate personalized cover letters.
- [ ] Implement employer research.

### Phase 4 — International Mobility
- [ ] Detect visa sponsorship information.
- [ ] Identify relocation assistance.
- [ ] Analyze work authorization requirements.
- [ ] Build country-specific employment insights.
- [ ] Add international opportunity comparisons.

### Phase 5 — Application Automation
- [ ] Develop browser automation agents.
- [ ] Integrate supported ATS platforms.
- [ ] Implement application form assistance.
- [ ] Build application tracking.
- [ ] Add human approval workflows.

### Phase 6 — Advanced Intelligence
- [ ] Implement self-learning AI memory.
- [ ] Build application analytics.
- [ ] Add interview preparation.
- [ ] Expand international job source integrations.
- [ ] Explore web application support.

---

## 🔐 Privacy & Security

GlobalHire AI aims to prioritize user privacy.

- Local-first data storage.
- Secure API key management.
- Protected resume and profile information.
- Configurable AI provider integrations.
- User-controlled application submission.
- Transparent browser automation.
- No application submission without user authorization.

Third-party LLM providers may receive information required to process requests. Users should review provider privacy policies and configure integrations accordingly.

---

## 🤝 Contributing

Contributions are welcome!

We want to build a platform that makes international employment opportunities more accessible.

Potential contribution areas:

- International job source integrations.
- AI job matching.
- Resume intelligence.
- Browser automation.
- ATS compatibility.
- International employment data.
- UI/UX improvements.
- Testing and documentation.

Please open an issue before submitting major architectural changes.

---

## 📜 License

This project is licensed under the MIT License.

---

## 🌍 Vision

A world where finding a career opportunity is not limited by the country in which you were born or currently live.

**GlobalHire AI — Your Career. Without Borders.**
