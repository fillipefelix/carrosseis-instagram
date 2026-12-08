"""Capa de carrossel com FOTO em tela cheia (referência: Bastidores do Poder / G4).
Uso: python3 capa_render.py <foto> <saida.jpg> [total]
Edite CAPA abaixo. No título, use [palavra] para destacar em dourado.
"""
import sys, os, base64, re
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))

CAPA = {
  "tag": "negócios",
  "titulo": "As 4 [dúvidas] que travam quem quer investir em motos",
  "sub": "1.700+ franqueados, 95 cidades, 3 países. Todos começaram com essas mesmas perguntas.",
}

def b64(p): return base64.b64encode(open(p,"rb").read()).decode()

def html(foto, total, c):
    tit = re.sub(r"\[(.+?)\]", r"<span class='g'>\1</span>", c["titulo"])
    av = os.path.join(HERE,"avatar.jpg")
    avimg = f"<img class='av' src='data:image/jpeg;base64,{b64(av)}'>" if os.path.exists(av) else ""
    return f"""<html><head><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Helvetica Neue',Arial,sans-serif;background:#000}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{b64(foto)}) center/cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 38%,rgba(0,0,0,.78) 62%,rgba(0,0,0,.95) 100%)}}
.top{{position:absolute;top:56px;left:64px;right:64px;display:flex;align-items:center;gap:18px;color:#fff}}
.av{{width:76px;height:76px;border-radius:50%;object-fit:cover;border:3px solid #fff}}
.nm{{font-weight:700;font-size:30px}} .hn{{font-size:24px;opacity:.85}}
.pill{{margin-left:auto;background:rgba(0,0,0,.55);color:#fff;font-size:28px;padding:12px 24px;border-radius:40px}}
.bot{{position:absolute;left:72px;right:72px;bottom:70px;color:#fff}}
.tag{{display:inline-block;background:#b8913a;color:#fff;font-family:Georgia,serif;font-size:34px;padding:2px 12px;margin-bottom:22px}}
.t{{font-weight:800;font-size:84px;line-height:1.04;letter-spacing:-1.5px}}
.g{{color:#d9b45a}}
.bar{{width:70px;height:7px;background:#d9b45a;margin:30px 0 26px}}
.s{{font-size:36px;line-height:1.32;opacity:.92}}
.ft{{margin-top:34px;display:flex;justify-content:space-between;font-size:26px;opacity:.9}}
</style></head><body><div class='bg'></div><div class='sh'></div>
<div class='top'>{avimg}<div><div class='nm'>Fillipe Félix</div><div class='hn'>@fillipefelixf</div></div><div class='pill'>1/{total}</div></div>
<div class='bot'><div class='tag'>{c['tag']}</div><div class='t'>{tit}</div><div class='bar'></div>
<div class='s'>{c['sub']}</div><div class='ft'><span>🐺 Faro, Foco e Fome</span><span>Arrasta para o lado ›</span></div></div>
</body></html>"""

if __name__ == "__main__":
    foto, out = sys.argv[1], sys.argv[2]; total = sys.argv[3] if len(sys.argv)>3 else "8"
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
        pg.set_content(html(foto,total,CAPA)); pg.wait_for_timeout(200)
        pg.screenshot(path=out, type="jpeg", quality=92); b.close()
