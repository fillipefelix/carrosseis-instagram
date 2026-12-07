"""Modelo de carrossel estilo "post de texto" (referência: @frankcosta).
Uso: python3 modelo_render.py <pasta_saida>
Edite a lista SLIDES. Cada slide: textos (lista de parágrafos; prefixo '**' = frase em negrito)
e um 'visual' opcional: foto (caminho local de imagem enviada pelo Fillipe) OU card gráfico.
"""
import sys, os, base64
from playwright.sync_api import sync_playwright

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
AVATAR = os.path.join(HERE, "avatar.jpg")  # foto de perfil do Fillipe (se existir)

def avatar_html():
    if os.path.exists(AVATAR):
        b64 = base64.b64encode(open(AVATAR, "rb").read()).decode()
        return f"<img class='av' src='data:image/jpeg;base64,{b64}'>"
    return "<div class='av avtxt'>FF</div>"

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#fff;font-family:'Inter','Helvetica Neue',Arial,sans-serif;color:#0f1419;overflow:hidden}
.s{width:1080px;height:1350px;padding:64px 76px 70px;display:flex;flex-direction:column}
.hd{display:flex;align-items:center;gap:22px}
.av{width:92px;height:92px;border-radius:50%;object-fit:cover}
.avtxt{background:linear-gradient(135deg,#1446d8,#0a1f5c);color:#fff;font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center}
.nm{font-weight:700;font-size:34px;line-height:1.1}
.hn{font-size:27px;color:#6b7280;margin-top:4px}
.pill{margin-left:auto;background:#6b6b6b;color:#fff;font-size:27px;font-weight:500;padding:12px 24px;border-radius:40px}
.body{margin-top:56px;display:flex;flex-direction:column;gap:38px}
.body p{font-size:41px;line-height:1.36;font-weight:400}
.body p.b{font-weight:700}
.vis{margin-top:auto;border-radius:28px;overflow:hidden;width:100%;}
.vis img{width:100%;height:100%;object-fit:cover;display:block}
.card{background:linear-gradient(135deg,#050f2e 0%,#0a1f5c 55%,#1446d8 100%);color:#fff;padding:56px 60px;display:flex;flex-direction:column;justify-content:center}
.card .big{font-weight:900;font-size:120px;letter-spacing:-3px;line-height:1}
.card .sub{font-size:36px;margin-top:18px;opacity:.9;line-height:1.3}
.card .tag{font-weight:700;font-size:24px;letter-spacing:4px;text-transform:uppercase;color:#9fd0ff;margin-bottom:18px}
"""

def slide(i, total, textos, visual=None, vis_h=520):
    ps = "".join(f"<p class='b'>{t[2:]}</p>" if t.startswith("**") else f"<p>{t}</p>" for t in textos)
    v = ""
    if visual:
        if visual.get("foto"):
            b64 = base64.b64encode(open(visual["foto"], "rb").read()).decode()
            v = f"<div class='vis' style='height:{vis_h}px'><img src='data:image/jpeg;base64,{b64}'></div>"
        else:
            v = (f"<div class='vis card' style='height:{vis_h}px'><div class='tag'>{visual.get('tag','')}</div>"
                 f"<div class='big'>{visual.get('big','')}</div><div class='sub'>{visual.get('sub','')}</div></div>")
    return f"""<div class='s'><div class='hd'>{avatar_html()}<div><div class='nm'>Fillipe Félix</div>
<div class='hn'>@fillipefelixf</div></div><div class='pill'>{i}/{total}</div></div>
<div class='body'>{ps}</div>{v}</div>"""

# ---- EXEMPLO (substitua a cada carrossel) ----
SLIDES = [
 (["Todo mundo quer ser dono do próprio negócio.", "Quase ninguém aceita o preço de começar com 1 moto.",
   "**Você quer empreender ou só quer o resultado de quem empreendeu?"],
  {"tag":"2019 → hoje","big":"1 → 20 mil","sub":"motos na rede LocAgora"}),
 (["Em 2019 eu tinha uma moto alugada.", "Vendi tudo o que eu tinha e comprei 20.",
   "**Ninguém aplaude a decisão. Aplaudem o resultado, 7 anos depois."],
  {"tag":"A decisão","big":"Vendi tudo","sub":"e comprei 20 motos"}),
 (["Quer saber como funciona a franquia LocAgora?",
   "**Comenta “FRANQUIA” que meu time te chama no direct.", "Faro, Foco e Fome. É marcha. 🐺"],
  {"tag":"Rede LocAgora","big":"1.700+","sub":"franqueados em 95 cidades e 3 países"}),
]

if __name__ == "__main__":
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
        for n,(t,v) in enumerate(SLIDES,1):
            pg.set_content(f"<html><head><style>{CSS}</style></head><body>{slide(n,len(SLIDES),t,v)}</body></html>")
            pg.wait_for_timeout(150)
            pg.screenshot(path=f"{OUT}/slide-{n:02d}.jpg", type="jpeg", quality=92)
        b.close()
