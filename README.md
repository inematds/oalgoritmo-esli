# Antes do AL5 · Revise a rotina antes de automatizar

[![Antes do AL5: revise a rotina antes de automatizar](guia/assets/banner.jpg)](https://inematds.github.io/oalgoritmo-esli/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

**Você quer pôr a IA para fazer uma rotina sem levar junto o que ninguém usa mais.** Este kit gratuito traz três coisas:

- **o agente**: um roteiro que você cola no chat de IA e que conduz a revisão da rotina em cinco passos;
- **a ficha**: onde você anota o que testou e o que mediu em cada passo;
- **o verificador**: um pequeno programa que lê a ficha e aponta a prova que ainda falta antes de dar autonomia total ao agente.

Quem decide até onde delegar é a pessoa que responde pela rotina.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/oalgoritmo-esli/guia/** · [Playbook](PLAYBOOK.md) · [Agente](agente/AGENTE.md)

🎬 O vídeo explicativo do kit está em produção. Vídeo curto já publicado:

- Dá para copiar o método de Elon Musk? · [Assistir ao Short](https://www.youtube.com/shorts/8Cb0Nq9mjC0)

## De onde vem o método

O método dos cinco passos é descrito por Walter Isaacson na biografia *Elon Musk*. Neste kit, a escada INEMA AL1–AL5 orienta a escolha da autonomia. O roteiro e a ficha de prontidão são a nossa aplicação prática.

## O processo, do início ao fim

1. **Você** escolhe uma rotina e descreve sua finalidade, as etapas atuais, o tempo e o que acontece quando ela falha.
2. **Você e a IA** abrem [o agente](agente/AGENTE.md), colam o texto no chat e percorrem os cinco passos. No Claude Code, peça para chamar `@agent-antes-do-al5`. No Codex, abra o projeto e use `$antes-do-al5` após iniciar uma sessão que carregue as skills do repositório.
3. **Você** testa uma mudança em cópia, mede o tempo e os erros e preenche a [ficha](kit/ficha.json) com os resultados observados. Preserve exigências obrigatórias e tenha como restaurar a rotina anterior.
4. **O script** roda `python3 kit/verificar.py minha-ficha.local.json` e mostra as pendências da proposta.
5. **A pessoa responsável** valida as evidências, define permissões e autoriza o nível. Com risco que exige aprovação anterior ao efeito, mantenha a ação em até AL3.

## Instalação técnica

O Antes do AL5 é um kit de auditoria para quem quer decidir o que eliminar, simplificar ou automatizar em um projeto ou uma rotina. Você informa o que quer revisar. No Claude Code, o agente `@agent-antes-do-al5` conduz a auditoria. No Codex, a skill `$antes-do-al5` aplica o mesmo roteiro. Você registra o nível proposto e as evidências dos testes na ficha. Para AL5, quando o agente opera com autonomia e dentro de limites definidos, o script `kit/verificar.py` aponta campos de evidência pendentes. Se você informar na ficha que uma ação exige aprovação prévia, o script avisa quando o nível proposto é alto demais. A pessoa responsável confere as evidências e decide o que pode ser delegado.

O verificador usa Python 3.10+ e a biblioteca padrão. Os comandos foram testados no Linux, com Python 3.12. O kit local tem custo zero. Para a conversa, use o chat ou assistente ao qual já tem acesso.

```sh
git clone https://github.com/inematds/oalgoritmo-esli.git
cd oalgoritmo-esli
python3 -m unittest discover -s testes
python3 kit/verificar.py kit/casos/relatorio-completo.json
python3 kit/verificar.py kit/casos/relatorio-pendente.json
cp kit/ficha.json minha-ficha.local.json
```

O verificador confere se os campos obrigatórios estão preenchidos e respeita a declaração de aprovação prévia. A pessoa responsável valida a qualidade da evidência, a ordem das etapas e a autorização externa. Código de saída `0` indica ficha encaminhável ou AL5 fora do escopo, `1` indica pendência ou exigência de aprovação prévia, e `2` indica entrada inválida. Os casos do relatório são fictícios.

Os 6 testes (`testes/test_verificar.py`) cobrem: ficha completa encaminhada, cada evidência faltando bloqueia, limite operacional, ação com aprovação prévia em nível alto, AL3 mantendo aprovação e campo inválido.

## Aprendizado e lições

- Se o resultado deixou de ser útil, a conclusão pode ser aposentar a rotina. Registre quem aprovou e o que faria você restaurá-la.
- A heurística de 10% trata da possibilidade de recuperar etapas removidas. Preserve controles obrigatórios e valide hipóteses em ambiente controlado.
- A revisão de AL5 continua depois da entrega. Guarde o alerta, a forma de recuperação, a checagem independente, a prova da reversão e a data para reavaliar a utilidade.

O [playbook](PLAYBOOK.md) explica como reconstruir e adaptar o protocolo.
