"""Stories "respondendo perguntas" (9:16, 1080x1920) para @fillipefelixf.
Uso: python3 stories_render.py <pasta_saida>
Edite a lista PERGUNTAS: (pergunta, resposta, origem). origem: 'comentário', 'direct' ou 'frequente'.
"""
import sys, os, base64
from playwright.sync_api import sync_playwright

OUT = sys.argv[1] if len(sys.argv) > 1 else "stories"
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
AV = base64.b64encode(open(os.path.join(HERE, "avatar.jpg"), "rb").read()).decode()

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:'Inter','Helvetica Neue',Arial,sans-serif;overflow:hidden}
.s{width:1080px;height:1920px;background:radial-gradient(circle at 80% 0%,#1f4fd6 0%,#0a1f5c 45%,#050f2e 100%);color:#fff;padding:250px 80px 200px;display:flex;flex-direction:column}
.q{background:#fff;color:#0f1419;border-radius:44px;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.35)}
.qh{background:linear-gradient(90deg,#1446d8,#4f8bff);color:#fff;padding:30px 40px;display:flex;align-items:center;gap:20px;font-weight:700;font-size:34px}
.qh img{width:72px;height:72px;border-radius:50%;border:3px solid #fff;object-fit:cover}
.qt{padding:44px 48px 50px;font-size:46px;font-weight:600;line-height:1.3;text-align:center}
.org{font-size:24px;color:#9fd0ff;text-transform:uppercase;letter-spacing:3px;margin-top:22px;text-align:center}
.a{margin-top:70px;font-size:50px;line-height:1.38;font-weight:500}
.a b{font-weight:900;color:#9fd0ff}
.ft{margin-top:auto;display:flex;justify-content:space-between;font-weight:700;font-size:28px;opacity:.75}
.n{position:absolute;top:150px;right:80px;font-weight:700;font-size:28px;opacity:.7}
"""

ORIG={"comentário":"pergunta de seguidor · comentários","direct":"pergunta recebida no direct","frequente":"uma das perguntas que mais recebo"}

def story(i, total, perg, resp, origem):
    return f"""<div class='s'><div class='n'>{i}/{total}</div>
<div class='q'><div class='qh'><img src='data:image/jpeg;base64,{AV}'>Pergunta pro Fillipe</div><div class='qt'>{perg}</div></div>
<div class='org'>{ORIG.get(origem, origem)}</div>
<div class='a'>{resp}</div>
<div class='ft'><span>@fillipefelixf</span><span>Faro · Foco · Fome 🐺</span></div></div>"""

PERGUNTAS = [
 ("Preciso de muito dinheiro pra começar a empreender?",
  "Não. Precisa de <b>coragem</b> e de um problema real pra resolver.<br><br>Eu comecei com 1 moto. Dinheiro aparece quando o negócio prova que funciona. Quem espera ter dinheiro pra começar, nunca começa.",
  "frequente"),
]

if __name__ == "__main__":
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1920})
        for n,(p,r,o) in enumerate(PERGUNTAS,1):
            pg.set_content(f"<html><head><style>{CSS}</style></head><body>{story(n,len(PERGUNTAS),p,r,o)}</body></html>")
            pg.wait_for_timeout(150)
            pg.screenshot(path=f"{OUT}/story-{n:02d}.jpg", type="jpeg", quality=90)
        b.close()
