import sys
from playwright.sync_api import sync_playwright

OUT = sys.argv[1]

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:'Montserrat',sans-serif;overflow:hidden}
.s{width:1080px;height:1350px;position:relative;padding:110px 96px;display:flex;flex-direction:column;justify-content:center}
.dark{background:radial-gradient(circle at 85% 10%,#1f4fd6 0%,#0a1f5c 45%,#050f2e 100%);color:#fff}
.light{background:#fff;color:#0a1f5c}
.blue{background:#1446d8;color:#fff}
.tag{position:absolute;top:70px;left:96px;font-weight:800;font-size:26px;letter-spacing:4px;text-transform:uppercase;opacity:.85}
.num{position:absolute;top:70px;right:96px;font-weight:700;font-size:26px;opacity:.6}
.foot{position:absolute;bottom:64px;left:96px;right:96px;display:flex;justify-content:space-between;font-weight:700;font-size:26px;opacity:.75}
h1{font-weight:900;font-size:104px;line-height:1.02;letter-spacing:-2px}
h2{font-weight:900;font-size:84px;line-height:1.05;letter-spacing:-1.5px}
p{font-weight:500;font-size:42px;line-height:1.35;margin-top:44px}
.hl{color:#4f8bff}
.light .hl{color:#1446d8}
.blue .hl{color:#9fd0ff}
.bar{width:120px;height:12px;background:#4f8bff;margin-bottom:48px;border-radius:6px}
.light .bar{background:#1446d8}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:36px;margin-top:56px}
.card{background:#f1f5ff;border-radius:28px;padding:44px 40px}
.card b{display:block;font-weight:900;font-size:86px;color:#1446d8;letter-spacing:-2px}
.card span{font-weight:600;font-size:32px;color:#0a1f5c}
.cta{margin-top:56px;background:#fff;color:#0a1f5c;border-radius:30px;padding:48px 52px;font-weight:900;font-size:50px;line-height:1.15}
.cta small{display:block;font-weight:600;font-size:32px;margin-top:16px;color:#1446d8}
.swipe{margin-top:60px;font-weight:800;font-size:36px;color:#9fd0ff}
"""

def frame(cls, i, body, total=7):
    return f"""<div class='s {cls}'><div class='tag'>@fillipefelixf</div><div class='num'>{i}/{total}</div>{body}
<div class='foot'><span>LocAgora Franquias</span><span>Faro · Foco · Fome</span></div></div>"""

slides = [
 frame('dark',1,"""<div class='bar'></div><h1>Comecei com<br><span class='hl'>1&nbsp;moto.</span><br>Hoje são mais de <span class='hl'>20 mil.</span></h1>
 <p>E a decisão que mudou tudo não foi comprar mais motos.</p><div class='swipe'>Arrasta pro lado →</div>"""),
 frame('light',2,"""<div class='bar'></div><h2>2019.<br>Uma moto alugada.</h2>
 <p>Vi que o motoboy precisava de moto <b>todo santo dia</b> — e que quase ninguém atendia ele direito.</p>
 <p>Vendi o que eu tinha e comprei <b>20 motos.</b></p>"""),
 frame('dark',3,"""<div class='bar'></div><h2>Depois vieram os investidores.<br><span class='hl'>50 motos.</span></h2>
 <p>Mas eu bati num limite:<br>sozinho, eu nunca ia chegar onde queria.</p>"""),
 frame('blue',4,"""<h1>A virada foi a <span class='hl'>franquia.</span></h1>
 <p>Quando outras pessoas passaram a crescer junto comigo, a LocAgora deixou de ser um negócio e virou uma rede.</p>"""),
 frame('light',5,"""<h2>Hoje, a rede LocAgora:</h2>
 <div class='grid'>
 <div class='card'><b>1.700+</b><span>franqueados</span></div>
 <div class='card'><b>20 mil+</b><span>motos na frota</span></div>
 <div class='card'><b>95</b><span>cidades atendidas</span></div>
 <div class='card'><b>3</b><span>países</span></div></div>"""),
 frame('dark',6,"""<div class='bar'></div><h2>Por que esse modelo <span class='hl'>funciona?</span></h2>
 <p>✔ Demanda que não para: entrega não tira férias<br>✔ Modelo já validado em todo o Brasil<br>✔ Estrutura, sistema e suporte da LocAgora<br>✔ Você não começa do zero</p>"""),
 frame('blue',7,"""<h2>Quer ser o próximo <span class='hl'>franqueado</span> LocAgora?</h2>
 <div class='cta'>Comenta “FRANQUIA” 👇<small>que o meu time te chama no direct com todos os detalhes.</small></div>
 <div class='swipe' style='color:#fff'>É marcha. 🐺</div>"""),
]

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={'width':1080,'height':1350})
    for n, s in enumerate(slides, 1):
        pg.set_content(f"<html><head><style>{CSS}</style></head><body>{s}</body></html>")
        pg.wait_for_timeout(200)
        pg.screenshot(path=f"{OUT}/slide-{n:02d}.jpg", type='jpeg', quality=92)
    b.close()
