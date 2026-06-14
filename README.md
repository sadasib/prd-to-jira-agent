# PRD-to-Jira Agent (Workflow Automation)

An AI agent script designed to automate the translation of high-level Product Requirement Documents (PRDs) into granular, engineering-ready Jira Epics and Stories.

## The Problem
Product Managers spend a disproportionate amount of time manually breaking down PRDs into Jira tickets, writing acceptance criteria, and ensuring alignment between the doc and the backlog. This administrative overhead takes time away from strategic product discovery and user research. 

## The Solution
This tool acts as an AI "Scrum Master" or PM Assistant. 
1. It ingests a standard PRD (in Markdown format).
2. It uses an LLM to analyze the product goals, user personas, and feature requirements.
3. It automatically generates a structured JSON or Markdown output containing logical Epics, User Stories, and detailed Acceptance Criteria (BDD format: Given/When/Then).

## Architecture & Tech Stack
* **Language:** Python
* **Orchestration:** LangChain / OpenAI API (for chunking and prompt chaining)
* **Input:** `.md` (Markdown files)
* **Output:** Structured data ready for backlog grooming.

## Future Roadmap
- [ ] Add Jira API integration to automatically create tickets in a specific Jira board.
- [ ] Add support for Confluence PDF exports as an input format.
- [ ] Implement a "feedback loop" where the agent asks the PM clarifying questions if the PRD is missing edge cases.

---
These are personal portfolio projects using synthetic data and public examples only. They are not affiliated with or representative of my employer.
