# Elon Musk’s Algorithm · Before AL5 Kit

![Why are you automating this?](guia/assets/banner-en.jpg)

[Guide](https://inematds.github.io/oalgoritmo-esli/guia/en/) · [English](README.en.md) · [Español](README.es.md) · [Playbook](PLAYBOOK.en.md) · [Agent](agente/AGENTE.md)

🎬 A video for the INEMA TDS channel is in production.

Antes do AL5 is an audit kit for anyone who wants to decide what to eliminate, simplify, or automate in a project or routine. You specify what you want to review. In Claude Code, the `@agent-antes-do-al5` agent guides you through the audit. In Codex, the `$antes-do-al5` skill follows the same steps. You record the proposed level and the test evidence in the worksheet. For AL5, where the agent operates autonomously within defined limits, the `kit/verificar.py` script flags incomplete evidence fields. If you record that an action requires prior approval, the script warns you when the proposed level is too high. The person responsible reviews the evidence and decides what can be delegated.

Walter Isaacson describes the five-step method in his biography *Elon Musk*. In this kit, INEMA’s AL1–AL5 scale helps you choose the level of autonomy. The walkthrough and readiness checklist show how we apply the method in practice.

🎬 Project videos (in Portuguese)

- Can you copy Elon Musk’s method? · [Watch the Short](https://www.youtube.com/shorts/8Cb0Nq9mjC0)

## The process from start to finish

1. **You** choose a workflow and describe its purpose, current steps, how long it takes and what happens when it fails.
2. **You and the AI** open [the agent](agente/AGENTE.md), paste its text into the chat and work through the five steps. In Claude Code, ask it to call `@agent-antes-do-al5`. In Codex, open the project and use `$antes-do-al5` after starting a session that loads the repository’s skills.
3. **You** test a change on a copy, measure the time taken and the errors that occur, and record the results in the [checklist](kit/ficha.json). Keep all mandatory requirements in place and make sure you can restore the previous workflow.
4. **The script** runs `python3 kit/verificar.py minha-ficha.local.json` and lists any outstanding issues in the proposal.
5. **The person responsible** validates the evidence, sets permissions and authorises the level. If the risk requires approval before the action takes effect, cap it at AL3.

## Technical setup

The checker uses Python 3.10+ and the standard library. The commands were tested on Linux with Python 3.12. The local kit is free to use. For the conversation, use a chat tool or assistant you already have access to.

```sh
git clone https://github.com/inematds/oalgoritmo-esli.git
cd oalgoritmo-esli
python3 -m unittest discover -s testes
python3 kit/verificar.py kit/casos/relatorio-completo.json
python3 kit/verificar.py kit/casos/relatorio-pendente.json
cp kit/ficha.json minha-ficha.local.json
```

The checker verifies that the required fields are filled in and honours the declared requirement for prior approval. The person responsible validates the quality of the evidence, the order of the steps and any external authorisation. Exit code `0` means the checklist is ready to submit or AL5 is outside the scope. Code `1` means an issue is outstanding or prior approval is required. Code `2` means the input is invalid. The sample reports use fictional cases.

## Lessons learned

- If the outcome is no longer useful, you may decide to retire the workflow. Record who approved the decision and what would prompt you to restore it.
- The 10% heuristic concerns the possibility that removed steps may need to be restored. Keep mandatory controls in place and test assumptions in a controlled environment.
- AL5 review continues after delivery. Document the alert, the recovery procedure, the independent check, proof that rollback works and the date when you’ll reassess whether the workflow is still useful.

The [playbook](PLAYBOOK.en.md) explains how to recreate and adapt the protocol.