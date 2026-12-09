# Playbook · Before AL5

Antes do AL5 is an audit kit for anyone who wants to decide what to eliminate, simplify, or automate in a project or routine. You specify what you want to review. In Claude Code, the `@agent-antes-do-al5` agent guides you through the audit. In Codex, the `$antes-do-al5` skill follows the same steps. You record the proposed level and the test evidence in the worksheet. For AL5, where the agent operates autonomously within defined limits, the `kit/verificar.py` script flags incomplete evidence fields. If you record that an action requires prior approval, the script warns you when the proposed level is too high. The person responsible reviews the evidence and decides what can be delegated.

```mermaid
flowchart LR
  A[Routine and purpose] --> B[Question the routine]
  B --> C[Test removal in a copy]
  C --> D[Simplify]
  D --> E[Measure time and quality]
  E --> F[Choose a level]
  F --> G[Complete the form and have the owner review it]
```

## Before you start

Use a chat tool you already have access to. To use the form and run its checks, you’ll need Git and Python 3.10 or later. The kit uses only the Python standard library and is free to use as of December 2026. The examples were tested on Linux.

## Structure

- `agente/AGENTE.md` contains the portable instructions for use in chat.
- `.claude/agents/antes-do-al5.md` and `.agents/skills/antes-do-al5/SKILL.md` are the project entry points for Claude Code and Codex.
- `kit/ficha.json` records the five steps and seven controls.
- `kit/verificar.py` flags gaps in the form.
- `kit/casos/` contains the complete exercise and a version without a rollback plan.
- `testes/` covers referral to the owner, prior approval, empty evidence fields, and invalid types.

## 1. Set up the folder · You

From an empty folder, run the following commands.

```sh
git clone https://github.com/inematds/oalgoritmo-esli.git .
python3 -m unittest discover -s testes
```

The output should show that six tests ran and end with `OK`. Use the kit files as the starting point for your own implementation.

## 2. Talk to the agent · You and the AI

Paste the contents of `agente/AGENTE.md`, followed by this request.

> Review my weekly report. One person receives the totals, and another spreadsheet duplicates the same data. Ask the questions that could change the decision, follow the five steps in order, and propose one reversible test for next week. Mark anything I haven’t measured yet as “to be measured”.

Check that the response identifies the purpose, the recipient, the time the routine takes, and the consequences of an error. Check with the recipient before removing the spreadsheet and keep the old template during the pilot.

## 3. Complete the form · You and the AI

```sh
cp kit/ficha.json minha-ficha.local.json
```

Ask the AI to use the form as a template. “Fill it in with the evidence I’ve provided. Leave any fields without evidence blank and tell me how I can collect what’s missing.” Edit the copy and link each piece of evidence to a test or observation. If you’re still assessing another form of assistance, use AL1–AL4 in the level field.

## 4. Check the proposal · Script and owner

```sh
python3 kit/verificar.py kit/casos/relatorio-completo.json
python3 kit/verificar.py kit/casos/relatorio-pendente.json
python3 kit/verificar.py minha-ficha.local.json
```

The first case indicates that the proposal is ready for the owner’s review. The second shows `controles.reversao`. Use the items flagged in your own form as a checklist for the next pilot. The owner should check the cited records, verify permissions, and formally record their decision.

## 5. Schedule the review · You

Start with the next live run and schedule a follow-up review after the agreed number of cycles. Record the time taken, errors, incidents, when people had to intervene, and whether anyone still uses the output. Keep this history in the authorised workspace. Run the kit on demand. To pause the pilot, turn off the agent that runs the routine and restore the tested manual process.

## Troubleshooting

- **Invalid form.** Check that the fields use strings or booleans as shown in the example, and validate the syntax with `python3 -m json.tool minha-ficha.local.json`.
- **Missing rollback plan.** Practise restoring the previous process in a separate environment and record the result.
- **The routine has changed or is no longer useful.** Return to the first step and confirm its purpose before changing permissions.