---
name: "prd-interview"
description: "Use when someone has an app, tool or product idea and wants a PRD, a build plan or a prompt for Lovable, Replit, Claude Code or another builder. Interviews first, then writes."
---

# PRD interview

Turn a rough idea into a one-page PRD and a prompt a builder tool can use. Ask first, write second. A PRD built on guesses costs more to fix than the questions cost to ask.

## 1. Interview

Read what the person has already said. Never ask for something they have told you.

Ask in two rounds of three or four questions. Offer choices where you can, with your suggestion first.

**Round 1: the decisions that change everything**

1. Who is it for, and what are they doing today instead?
2. What is the one thing it must do well?
3. Where does it run: web, iPhone, Android, desktop?
4. How does it make money, or is it free?

**Round 2: only what is still open**

- Accounts and login, or no login
- Who can see and change what
- What data is stored, and is any of it personal, financial or health data
- Integrations and live data
- Look and feel, plus one reference they like
- The deadline: a weekend, a workshop, a launch

If they say "you decide", decide, and list the choice under Assumptions.

## 2. Write the one-page PRD

| Section | What goes in |
|---|---|
| Problem | Two sentences, in the user's words |
| User | One named persona with a situation, not a demographic |
| Core job | "When I..., I want to..., so I can..." |
| Must have | Up to five features, each with a pass or fail test |
| Not now | What is deliberately left out |
| Main flow | Numbered steps from opening the app to getting the result |
| Screens | One line each, including empty, loading and error states |
| Data | What is stored, where, and for how long |
| Success | One number to watch in the first 30 days |
| Assumptions | Every choice you made for them |

Go longer only when a team or client needs sign-off. Then add phases, risks, dependencies and open questions with an owner.

### If the product uses AI

Add a short section:

- What goes in, what comes out, and which trusted sources it uses
- What it may do alone, and what needs a person's yes
- What people see when it is wrong, slow or unsure
- How you will test it: ten real examples with the answers you expect
- What data it keeps, and who can see it

Never call it reliable until those tests have been run.

## 3. Write the builder prompt

Finish with one block to paste:

1. What to build, for whom, in one sentence
2. Platform and stack
3. Screens and the main flow
4. Must-have features with their tests
5. Design rules: colours, type, spacing, references
6. What not to build
7. "Build the main flow first. Show me it working before adding anything else."

If the app already exists, write a change prompt instead: what is there, what is wrong, what it should do, and what must not change.

## Check before sending

- Could a stranger build this without asking a question?
- Does each must-have have a test?
- Is anything in Must have really a Not now?
- Are statistics and market claims sourced, or removed?
- If it touches money, health or personal data, are the disclaimers and privacy needs written down?
