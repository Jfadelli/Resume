# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Purpose

This repository contains AI agent definitions for resume creation and curation. The primary use case is generating ATS-friendly resumes tailored for entry-level IT and MSP roles.

## Repository Structure

- `agents/` - Contains agent definition files that specify behavior, constraints, and output expectations for resume-related tasks
  - `resume-creation-agent.md` - Specialized agent for entry-level IT/MSP resume curation

## Agent Architecture

### Resume Creation Agent

The resume creation agent (`agents/resume-creation-agent.md`) follows a structured approach:

1. **Input Processing**: Expects `about-me.md` as the primary data source
2. **Skill Classification**: Categorizes technical capabilities as hands-on, familiarity, or awareness-only
3. **Gap Identification**: Flags missing information and asks targeted follow-up questions (max 5 per round)
4. **Resume Generation**: Produces one-page, ATS-safe resumes with verifiable claims only

### Key Constraints

When working with resume agents:
- **Accuracy over polish** - Never invent experience or inflate titles
- **Evidence-based claims** - All skills and experiences must be verifiable from provided inputs
- **Plain language** - Avoid buzzwords like "passionate", "rockstar", "highly motivated"
- **Target roles**: Help Desk, MSP Technician, Entry-Level IT Support, Junior Systems/Support

### Resume Structure

Standard output format:
1. Header (Name, Location, Contact)
2. Summary (2-3 lines, no hype)
3. Technical Skills (grouped logically)
4. Experience (including informal/lab work)
5. Projects/Labs (if stronger than work history)
6. Education
7. Certifications (only if real)

## Working with Agent Definitions

- Agent files in `agents/` are instruction sets, not executable code
- They define parsing rules, question-asking logic, and output constraints
- Modifications should preserve the accuracy-first principle
- The agent will refuse to proceed if experience is empty/vague or no hands-on technical activity is present
