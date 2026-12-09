"""Renderiza as três versões estáticas do guia a partir da mesma estrutura."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GUIA = ROOT / "guia"
URL = "https://inematds.github.io/oalgoritmo-esli/guia/"
REPO = "https://github.com/inematds/oalgoritmo-esli"
BIO = "https://www.simonandschuster.com/books/Elon-Musk/Walter-Isaacson/9781982181284"
ENTREVISTA = "https://lexfridman.com/elon-musk-and-neuralink-team-transcript/"
IDIOMAS = {"pt": "pt-BR", "en": "en", "es": "es"}
VIDEO_ID = ""
SCRIPT = """
const theme = document.querySelector('#theme');
try {
  document.body.classList.toggle('light', localStorage.getItem('antes-al5-tema') === 'light');
} catch {}
theme.setAttribute('aria-pressed', String(document.body.classList.contains('light')));
theme.addEventListener('click', () => {
  const light = document.body.classList.toggle('light');
  theme.setAttribute('aria-pressed', String(light));
  try { localStorage.setItem('antes-al5-tema', light ? 'light' : 'dark'); } catch {}
});
async function copyPrompt() {
  const status = document.querySelector('#copy-state');
  try {
    await navigator.clipboard.writeText(document.querySelector('#prompt').textContent);
    status.textContent = status.dataset.copied;
  } catch {
    const selection = window.getSelection();
    const range = document.createRange();
    range.selectNodeContents(document.querySelector('#prompt'));
    selection.removeAllRanges();
    selection.addRange(range);
    status.textContent = status.dataset.fail;
  }
}
document.querySelectorAll('[data-copy]').forEach(control => control.addEventListener('click', copyPrompt));
"""


def render(idioma, dados, css):
    def t(chave):
        return escape(dados[chave])

    base = "" if idioma == "pt" else "../"
    root = f"{base}../"
    sufixo = "" if idioma == "pt" else f".{idioma}"
    banner = "banner.jpg" if idioma == "pt" else f"banner-{idioma}.jpg"
    canonical = URL if idioma == "pt" else f"{URL}{idioma}/"
    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{URL}{"" if key == "pt" else key + "/"}">'
        for key, code in IDIOMAS.items()
    )
    atual = ' aria-current="page"'
    seletor = " ".join(
        f'<a href="{base}{("./" if key == "pt" else key + "/")}" lang="{key}"'
        f'{atual if key == idioma else ""}>{key.upper()}</a>'
        for key in IDIOMAS
    )
    batidas = "".join(f"<span>{escape(frase)}</span>" for frase in dados["beats"])
    fatos = "".join(f"<li>{escape(frase)}</li>" for frase in dados["facts"])
    publico = "".join(f'<article class="card"><h3>{escape(nome)}</h3><p>{escape(texto)}</p></article>'
                      for nome, texto in dados["audiences"])
    etapas = "".join(f'<li><div><h3>{escape(nome)}</h3><span class="who">{escape(quem)}</span>'
                     f'<p>{escape(texto)}</p></div></li>' for nome, quem, texto in dados["steps"])
    niveis = "".join(f"<div><dt>AL{num}</dt><dd>{escape(texto)}</dd></div>"
                     for num, texto in enumerate(dados["levelRows"], 1))
    questoes = "".join(f"<details><summary>{escape(pergunta)}</summary><p>{escape(resposta)}</p></details>"
                       for pergunta, resposta in dados["questions"])
    pratica = "".join(f"<li>{escape(texto)}</li>" for texto in dados["practiceSteps"])
    video = (f'<iframe class="video-frame" src="https://www.youtube-nocookie.com/embed/{escape(VIDEO_ID)}" '
             f'title="{t("watch")}" allowfullscreen loading="lazy"></iframe>' if VIDEO_ID else
             f'<!-- VIDEO: explicativo lives1 -->\n<p>{t("videoPending")}</p>'
             '<a href="https://www.youtube.com/@inematdsx">INEMA TDS</a>')
    return f"""<!doctype html>
<html lang="{IDIOMAS[idioma]}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t('name')} · INEMA</title>
<meta name="description" content="{t('lead')}">
<meta property="og:title" content="{t('name')}">
<meta property="og:image" content="{URL}assets/{banner}">
<link rel="canonical" href="{canonical}">{alternates}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Sora:wght@600;800&display=swap">
<style>{css}</style>
</head>
<body>
<nav class="top"><div class="wrap">
<a class="brand" href="https://inema.club/">INEMA.CLUB</a>
<div class="nav-group"><a href="https://inema.pro/">PRO</a><a class="section-nav" href="#passos">{t('method')}</a><a class="section-nav" href="#video">{t('watch')}</a>{seletor}<button id="theme" class="toggle" aria-label="{t('theme')}" type="button">◐</button></div>
</div></nav>
<main class="wrap">
<header class="hero">
<div><strong class="eyebrow">{t('name')}</strong><h1>{batidas}</h1><p>{t('lead')}</p></div>
<figure class="hero-banner"><img src="{base}assets/{banner}" width="1280" height="720" alt="{t('bannerAlt')}"></figure>
<div class="actions"><div class="cta"><a class="button" href="#comecar" data-copy>{t('start')}</a><a class="button ghost" href="#video">{t('watch')}</a></div><ul class="facts">{fatos}</ul></div>
<figure><img src="{base}assets/hero.jpg" width="1280" height="720" alt="{t('heroAlt')}"></figure>
</header>
<section id="resumo"><h2 class="section-label">{t('summary')}</h2><p>{t('summaryText')}</p></section>
<section id="video"><h2 class="section-label">{t('watch')}</h2>{video}</section>
<section id="quem"><h2 class="section-label">{t('audience')}</h2><div class="grid">{publico}</div></section>
<section id="passos"><span class="section-label">{t('how')}</span><h2>{t('howTitle')}</h2>
<figure class="grade"><img src="{base}assets/banner-grade.jpg" width="1050" height="700" alt="{t('closeAlt')}" loading="lazy"></figure>
<ol class="steps">{etapas}</ol>
<p><a href="{BIO}">{t('sourceLabel')}</a> · <a href="{ENTREVISTA}">{t('source2Label')}</a></p></section>
<section id="jeitos"><span class="section-label">{t('levels')}</span><h2>{t('levelTitle')}</h2><p>{t('levelIntro')}</p><dl class="levels">{niveis}</dl></section>
<section id="importantes"><h2 class="section-label">{t('issues')}</h2>{questoes}</section>
<section id="precisa"><h2 class="section-label">{t('needs')}</h2><p>{t('needsText')}</p><a href="{REPO}/blob/main/README{sufixo}.md">{t('docs')}</a></section>
<section id="comecar"><span class="section-label">{t('practice')}</span><h2>{t('practiceTitle')}</h2><ol>{pratica}</ol>
<div class="prompt"><p id="prompt">{t('prompt')}</p><button class="button" id="copy" data-copy>{t('copy')}</button>
<p id="copy-state" class="copy-state" role="status" data-copied="{t('copied')}" data-fail="{t('copyFail')}"></p></div>
<div class="cta"><a class="button ghost" href="{root}agente/AGENTE.md" download>{t('agent')}</a><a class="button ghost" href="{REPO}/blob/main/README{sufixo}.md">{t('docs')}</a>
<a class="button ghost" href="{REPO}/blob/main/PLAYBOOK{sufixo}.md">{t('playbook')}</a></div></section>
<section id="prova"><h2 class="section-label">{t('proof')}</h2><p>{t('proofText')}</p><a href="{root}kit/casos/relatorio-pendente.json">{t('example')}</a></section>
<section><h2>{t('close')}</h2><p>{t('free')}</p><a class="button" href="#comecar" data-copy>{t('start')}</a></section>
</main>
<footer><div class="wrap"><a href="https://inema.club/">INEMA.CLUB</a> · <a href="{REPO}">GitHub</a></div></footer>
<script>{SCRIPT}</script>
</body></html>
"""


def main():
    texto = GUIA / "textos"
    css = (GUIA / "estilo.css").read_text(encoding="utf-8")
    pt = json.loads((texto / "pt.json").read_text(encoding="utf-8"))
    for idioma in IDIOMAS:
        dados = json.loads((texto / f"{idioma}.json").read_text(encoding="utf-8"))
        if dados.keys() != pt.keys():
            raise ValueError(f"Chaves de tradução diferentes em {idioma}")
        pasta = GUIA if idioma == "pt" else GUIA / idioma
        pasta.mkdir(exist_ok=True)
        (pasta / "index.html").write_text(render(idioma, dados, css), encoding="utf-8")


if __name__ == "__main__":
    main()
