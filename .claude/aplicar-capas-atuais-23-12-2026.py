"""
Alinha 8 capas do site com a que esta publicada na Amazon (conferido em 23/12/2026).

- 6 obras: so o card (covers/{slug}) estava com a capa de julho; a PDP ja estava certa.
- Joana e omnibus Destinos Cruzados: card e PDP errados. Aqui tambem se corrige a
  fonte canonica (.claude/epub/capas), de onde gerar_capas.py tira a PDP.
  O omnibus tinha perdido titulo e autor porque o recorte de 05/09 leu o arquivo
  sem texto; aqui o mesmo recorte e refeito sobre a "v1 topo".

O mapa de arquivos vem de .claude/report/mosaico_capas.py (raiz do projeto).
Uso: python .claude/aplicar-capas-atuais-23-12-2026.py
     python ../../.claude/pdp/gerar_capas.py joana destinos-cruzados-fios-do-destino
"""
import sys
from pathlib import Path
from PIL import Image

SITE = Path(__file__).resolve().parent.parent
RAIZ = SITE.parent.parent
sys.path.insert(0, str(RAIZ / ".claude" / "report"))
from mosaico_capas import achar

CANON = RAIZ / ".claude" / "epub" / "capas"
OMNI = "destinos-cruzados-fios-do-destino"
SLUGS = ["a-vila", "amor-e-odio", "os-dois-irmaos", "os-refugiados",
         "o-siciliano", "a-viagem", "joana", OMNI]
CANONICAS = {"joana": "joana", OMNI: "destinos-cruzados-omnibus"}


def recorte_omnibus(im):
    """Mesmas medidas de recorte-capa-destinos-cruzados-omnibus-05-09-2026.py."""
    assert im.size == (1696, 2528), im.size
    topo, fundo = im.crop((0, 0, 1696, 2280)), im.crop((0, 2340, 1696, 2488))
    out = Image.new("RGB", (1696, topo.height + fundo.height))
    out.paste(topo, (0, 0)); out.paste(fundo, (0, topo.height))
    return out


for s in SLUGS:
    im = Image.open(achar(s)).convert("RGB")
    if s == OMNI:
        im = recorte_omnibus(im)
    if s in CANONICAS:
        im.save(CANON / f"{CANONICAS[s]}.jpg", "JPEG", quality=92, optimize=True, progressive=True)
    card = im.resize((400, round(im.height * 400 / im.width)), Image.LANCZOS)
    card.save(SITE / f"covers/{s}.jpg", "JPEG", quality=85, optimize=True)
    card.save(SITE / f"covers/{s}.webp", "WEBP", quality=68, method=6)
    print(f"{s:36s} {im.size} -> {card.size}  webp {(SITE/f'covers/{s}.webp').stat().st_size/1024:.0f} KB")
