# Playbook · Antes do AL5

O Antes do AL5 é um kit de auditoria para quem quer decidir o que eliminar, simplificar ou automatizar em um projeto ou uma rotina. Você informa o que quer revisar. No Claude Code, o agente `@agent-antes-do-al5` conduz a auditoria. No Codex, a skill `$antes-do-al5` aplica o mesmo roteiro. Você registra o nível proposto e as evidências dos testes na ficha. Para AL5, quando o agente opera com autonomia e dentro de limites definidos, o script `kit/verificar.py` aponta campos de evidência pendentes. Se você informar na ficha que uma ação exige aprovação prévia, o script avisa quando o nível proposto é alto demais. A pessoa responsável confere as evidências e decide o que pode ser delegado.

```mermaid
flowchart LR
  A[Rotina e propósito] --> B[Questionar]
  B --> C[Eliminar em cópia]
  C --> D[Simplificar]
  D --> E[Medir tempo e qualidade]
  E --> F[Escolher nível]
  F --> G[Ficha e avaliação do responsável]
```

## Antes de começar

Use um chat ao qual já tem acesso. Para usar a ficha verificável, tenha Git e Python 3.10+. O kit usa apenas a biblioteca padrão do Python e tem custo zero em dezembro de 2026. Os exemplos foram testados no Linux.

## Estrutura

- `agente/AGENTE.md` contém a instrução portátil para chat.
- `.claude/agents/antes-do-al5.md` e `.agents/skills/antes-do-al5/SKILL.md` são as entradas do projeto para Claude Code e Codex.
- `kit/ficha.json` registra as cinco etapas e os sete controles.
- `kit/verificar.py` aponta lacunas da ficha.
- `kit/casos/` contém o exercício completo e sua versão sem reversão.
- `testes/` cobre encaminhamento, aprovação prévia, evidências vazias e tipos inválidos.

## 1. Prepare a pasta · você

A partir de uma pasta vazia, execute:

```sh
git clone https://github.com/inematds/oalgoritmo-esli.git .
python3 -m unittest discover -s testes
```

A conferência deve exibir seis testes com `OK`. Use os arquivos do kit como base de uma implementação sua.

## 2. Converse com o agente · você e a IA

Cole o conteúdo de `agente/AGENTE.md` e, na sequência, o pedido:

> Revise meu relatório semanal. Uma pessoa recebe os totais e outra planilha repete exatamente os mesmos dados. Faça as perguntas que mudam a decisão, aplique as cinco etapas em ordem e proponha um único teste reversível para a próxima semana. Marque como “a medir” tudo que eu ainda não medi.

Confira se a saída identifica a finalidade, o destinatário, o tempo e as consequências do erro. Valide com o destinatário antes de retirar a planilha e preserve o modelo antigo durante o piloto.

## 3. Faça a ficha · você e a IA

```sh
cp kit/ficha.json minha-ficha.local.json
```

Peça à IA: “Use a ficha como estrutura. Preencha com as evidências que forneci. Deixe vazias as que faltarem e diga como posso obtê-las.” Edite a cópia, vinculando cada evidência a um teste ou observação. Se ainda estiver avaliando outra forma de assistência, use AL1–AL4 no campo de nível.

## 4. Verifique a proposta · script e responsável

```sh
python3 kit/verificar.py kit/casos/relatorio-completo.json
python3 kit/verificar.py kit/casos/relatorio-pendente.json
python3 kit/verificar.py minha-ficha.local.json
```

O primeiro caso encaminha ao responsável. O segundo mostra `controles.reversao`. Na ficha própria, use os itens reportados como lista para o próximo piloto. O responsável deve conferir os registros citados, validar as permissões e formalizar sua decisão.

## 5. Coloque a revisão no calendário · você

Comece com a próxima execução real e marque outra revisão após o número de ciclos combinado. Registre tempo, erros, incidentes, acionamentos humanos e se alguém ainda usa o resultado. Mantenha esse histórico no local de trabalho autorizado. O kit é executado sob demanda. Para pausar o piloto, desligue o agente que opera a rotina e restaure a versão manual testada.

## Quando der errado

- **Ficha inválida:** confira se os campos são textos ou booleanos conforme o exemplo e valide a sintaxe com `python3 -m json.tool minha-ficha.local.json`.
- **Faltou reversão:** ensaie a volta ao processo anterior em ambiente separado e registre o resultado.
- **A rotina mudou ou perdeu utilidade:** volte ao primeiro passo e valide a finalidade antes de alterar permissões.
