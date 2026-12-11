#!/usr/bin/env python3
"""Genera las páginas de la web de muestra de Obrador Balbino."""
import os, sys
sys.path.insert(0, '/home/claude/cauce-kit')
B = os.path.dirname(os.path.abspath(__file__))
V = open(os.path.join(B, 'version.txt')).read().strip()

TEL, TELF = '673120771', '673 12 07 71'
DIR = 'C/ Juan Martínez Villergas, 8 (Parquesol)'
CP = '47014 Valladolid'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Obrador+Balbino+Juan+Mart%C3%ADnez+Villergas+8+Valladolid'
EMBED = 'https://www.google.com/maps?q=Obrador+Balbino,+C.+de+Juan+Mart%C3%ADnez+Villergas,+8,+47014+Valladolid&output=embed'
IG = 'https://www.instagram.com/obradorbalbino/'
WA = 'https://wa.me/34' + TEL

I_TEL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h3l2 5-2.5 1.5a11 11 0 0 0 6 6L15 14l5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
I_WA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21l1.7-5A8.5 8.5 0 1 1 8 19.3z"/><path d="M9 9.5c.3 2 2.2 4.1 4.6 4.7l1-1.1 1.7.8"/></svg>'
I_MAP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
I_IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".8" fill="currentColor"/></svg>'

PAGS = [('index.html', 'Inicio'), ('pan.html', 'Pan y dulces'), ('contacto.html', 'Contacto')]

def pagina(fich, titulo, desc, cuerpo):
    menu = ''.join(f'<a href="{f}?v={V}"{" aria-current=page" if f == fich else ""}>{n}</a>' for f, n in PAGS)
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title><meta name="description" content="{desc}">
<link rel="icon" href="favicon.svg"><link rel="stylesheet" href="styles.css?v={V}">
<link rel="preload" href="fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
</head><body>
<header class="cab"><div class="envoltura">
<a class="marca" href="index.html?v={V}"><img src="img/logo.png?v={V}" alt="Balbino · Obrador artesano" width="600" height="203"></a>
<nav class="menu" id="menu" aria-label="Principal">{menu}</nav>
<div class="acciones"><a class="vidrio encargar{" activo" if fich=="encargos.html" else ""}" href="encargos.html?v={V}">Encargar</a></div>
<button class="burger" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
</div></header>
<main>{cuerpo}</main>
<footer class="pie"><div class="envoltura">
<div><a class="marca" href="index.html?v={V}"><img src="img/logo-claro.png?v={V}" alt="Balbino · Obrador artesano" width="600" height="203"></a><p style="margin-top:12px;max-width:26em">Pan de masa madre, empanadas y magdalenas caseras, hechos cada día en nuestro obrador de Parquesol.</p></div>
<div><p><b>Dónde estamos</b></p><p>{DIR}<br>{CP}</p><p><a href="{MAPS}">Cómo llegar</a></p></div>
<div><p><b>Contacto</b></p><p><a href="tel:+34{TEL}">{TELF}</a></p><p><a href="{IG}">Instagram @obradorbalbino</a></p></div>
<p class="final">Obrador Balbino · Valladolid</p>
</div></footer>
<script src="app.js?v={V}"></script>
</body></html>'''

def foto(n, alt, cap=None):
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure><img src="img/{n}-900.webp" alt="{alt}" loading="lazy" width="900" height="1125">{c}</figure>'

HORARIO = '''<table class="horario" data-horario><tbody>
<tr data-d="1"><td>Lunes</td><td>8:00–15:00 · 17:15–21:15</td></tr>
<tr data-d="2"><td>Martes</td><td>8:00–15:00 · 17:15–21:15</td></tr>
<tr data-d="3"><td>Miércoles</td><td>8:00–15:00 · 17:15–21:15</td></tr>
<tr data-d="4"><td>Jueves</td><td>8:00–15:00 · 17:15–21:15</td></tr>
<tr data-d="5"><td>Viernes</td><td>8:00–15:00 · 17:15–21:15</td></tr>
<tr data-d="6"><td>Sábado</td><td>9:00–15:00</td></tr>
<tr data-d="0"><td>Domingo</td><td>9:00–15:00</td></tr>
</tbody></table>'''
ESTADO = '<p class="estado" data-estado><span class="punto"></span><span>Consultando horario…</span></p>'

# ---------- Inicio (estático: sin animaciones al hacer scroll) ----------
oficio = [('hogazas', 'Hogazas de masa madre', 'Pan de masa madre', 'Barras, hogazas y chapata con fermentación lenta.'),
          ('empanada-corte', 'Empanada artesana cortada', 'Empanadas', 'Hechas a mano en el obrador.'),
          ('magdalenas', 'Bandeja de magdalenas caseras', 'Magdalenas', 'Caseras, nuestra especialidad.'),
          ('croissants', 'Croissants recién horneados', 'Bollería y dulces', 'Croissants, napolitanas, pastas y pasteles.')]
inicio = f'''
<section class="portada"><div class="envoltura">
<div>
<h1>Obrador<br>Balbino</h1>
<div class="raya" aria-hidden="true"></div>
<p class="lead">Pan de masa madre y fermentación lenta. Cuarta generación de panaderos, en Parquesol.</p>
<div class="botones"><a class="vidrio lleno" href="pan.html?v={V}">Ver el pan y los dulces</a><a class="vidrio" href="{MAPS}">{I_MAP}Cómo llegar</a></div>
<p class="dato" data-estado><span class="punto"></span><span>Consultando horario…</span></p>
</div>
<figure><img src="img/pan-masa-madre-900.webp" alt="Pan de masa madre cortado, con la miga alveolada" width="900" height="1200" fetchpriority="high"><figcaption>Pan de masa madre del obrador</figcaption></figure>
</div></section>

<section class="seccion avena"><div class="envoltura">
<div class="cabecera-s"><h2>Lo que sale del horno</h2><p>Todo se elabora en nuestro obrador, cada día.</p></div>
<div class="oficio">{''.join(f'<a href="pan.html?v={V}#{n}"><img src="img/{n}-900.webp" alt="{a}" loading="lazy" width="900" height="1200"><h3>{t}</h3><p>{d}</p></a>' for n, a, t, d in oficio)}</div>
</div></section>

<section class="seccion"><div class="envoltura dos">
<img src="img/regalo-900.webp" alt="Bolsa de dulces de Obrador Balbino con lazo rojo" loading="lazy" width="640" height="1138">
<div><h2>Cuatro generaciones haciendo pan</h2>
<p class="cita">Masa madre, fermentación lenta y el oficio de cuatro generaciones de panaderos.</p>
<p class="lead">Estamos en la calle Juan Martínez Villergas, en Parquesol. Pasa a por pan recién hecho, empanadas o una docena de magdalenas.</p>
<a class="vidrio" href="contacto.html?v={V}">Horario y cómo llegar</a></div>
</div></section>

<section class="seccion avena"><div class="envoltura visita">
<div><h2 style="margin-bottom:18px">Horario</h2>{ESTADO}{HORARIO}</div>
<div><h2 style="margin-bottom:18px">Encargos</h2><p class="lead">Roscones, tartas, empanadas o pan para una comida: dinos qué necesitas y para qué día, y te confirmamos por teléfono.</p><a class="vidrio lleno" href="encargos.html?v={V}">Encargar</a></div>
</div></section>
'''

# ---------- Pan y dulces ----------
fam = [('pan', 'Pan', 'Masa madre y fermentación lenta. Barras, hogazas y chapata de masa madre.',
        [('barras', 'Barras de pan recién horneadas', 'Barras'), ('pan-masa-madre', 'Pan de masa madre cortado', 'Pan de masa madre'), ('hogazas', 'Hogazas de masa madre', 'Hogazas')]),
       ('empanadas', 'Empanadas', 'Empanadas artesanas, hechas a mano en el obrador.',
        [('empanada', 'Empanada artesana entera', 'Empanada'), ('empanada-corte', 'Empanada cortada en porciones', 'Por porciones'), ('empanada-gallega', 'Empanada rellena', 'Rellenas')]),
       ('magdalenas', 'Magdalenas', 'Magdalenas caseras: nuestra especialidad.',
        [('magdalenas', 'Bandeja de magdalenas', 'Magdalenas caseras'), ('magdalenas-chocolate', 'Magdalenas de chocolate', 'De chocolate'), ('regalo', 'Bolsa de regalo de Obrador Balbino con lazo rojo', 'Para regalar')]),
       ('bolleria', 'Bollería', 'Para el desayuno o la merienda.',
        [('croissants', 'Croissants', 'Croissants'), ('napolitanas', 'Napolitanas en bandeja', 'Napolitanas'), ('trenza', 'Trenza de hojaldre glaseada', 'Trenzas')]),
       ('pasteleria', 'Pastelería', 'Pastas, buñuelos, bizcochos y pasteles.',
        [('pastas', 'Pastas con guinda', 'Pastas'), ('bunuelos', 'Buñuelos', 'Buñuelos'), ('bizcochos', 'Bizcochos', 'Bizcochos'), ('pasteles', 'Pasteles rellenos', 'Pasteles'), ('pastel', 'Pastel de capas con chocolate', 'Pasteles de capas'), ('chicharron', 'Torta de hojaldre', 'Tortas')])]
anclas = {'pan': ['hogazas', 'pan-masa-madre'], 'empanadas': ['empanada-corte'], 'magdalenas': ['magdalenas'], 'bolleria': ['croissants']}
pan = f'''<section class="cab-pagina"><div class="envoltura"><h1>Pan y dulces</h1><p class="lead">Lo que hacemos en el obrador. Las fotos son nuestras; lo que hay cada día puede variar, así que si buscas algo concreto, llámanos.</p></div></section>
''' + ''.join(f'''<section class="familia" id="{k}">{''.join(f'<span id="{a}"></span>' for a in anclas.get(k, []))}<div class="envoltura">
<div class="txt"><h2>{t}</h2><p>{d}</p></div>
<div class="fotos">{''.join(foto(n, a, c) for n, a, c in fs)}</div>
</div></section>''' for k, t, d, fs in fam) + f'''<section class="seccion"><div class="envoltura" style="text-align:center"><h2>¿Quieres reservar algo?</h2><p class="lead" style="margin:14px auto 24px">Encárgalo y pásate a recogerlo cuando te venga bien.</p><a class="vidrio lleno" href="encargos.html?v={V}">Encargar</a></div></section>'''

# ---------- Encargos ----------
prods = ['Pan de masa madre', 'Barras', 'Empanada', 'Magdalenas', 'Bollería', 'Pastas', 'Tarta', 'Roscón', 'Otro']
encargos = f'''<section class="cab-pagina"><div class="envoltura"><h1>Encargos</h1><p class="lead">Dinos qué quieres y para cuándo. Te llamamos para confirmarlo; se paga y se recoge en el obrador.</p></div></section>
<div class="envoltura encargo">
<form class="pedido" id="pedido" novalidate>
<fieldset style="border:0;padding:0;margin:0"><legend style="font-weight:600;font-size:15px;margin-bottom:8px">¿Qué te preparamos?</legend>
<div class="productos">{''.join(f'<label><input type="checkbox" name="p" value="{p}">{p}</label>' for p in prods)}</div></fieldset>
<label>Detalles<textarea name="detalle" placeholder="Por ejemplo: dos hogazas y una empanada grande"></textarea></label>
<div class="fila2"><label>Día de recogida<input type="date" name="dia" required></label><label>Hora aproximada<input type="time" name="hora" min="08:00" max="21:00"></label></div>
<div class="fila2"><label>Tu nombre<input name="nombre" autocomplete="name" required></label><label>Teléfono<input name="tel" type="tel" inputmode="tel" autocomplete="tel" required></label></div>
<p class="aviso" id="error" role="alert"></p>
<button class="vidrio lleno" type="submit" style="justify-self:start;border:0;cursor:pointer;font:inherit;font-weight:600">{I_WA}Enviar el encargo por WhatsApp</button>
<p class="aviso">Se abrirá WhatsApp con el encargo ya escrito. No se paga nada por adelantado.</p>
</form>
<aside class="ticket" aria-live="polite">
<div class="t-cab"><b>OBRADOR BALBINO</b>Juan Martínez Villergas, 8<br>Parquesol · Valladolid<br>Tel. {TELF}</div>
<div id="t-lineas"><p class="vacio">Marca lo que quieres y aparecerá aquí.</p></div>
<div class="sep"></div>
<div class="l"><span>Recogida</span><span id="t-dia">—</span></div>
<div class="l"><span>Nombre</span><span id="t-nom">—</span></div>
<div class="sep"></div>
<div class="l"><span>Pago</span><span>En el obrador</span></div>
<div class="codigo" aria-hidden="true"></div>
<p class="pie-t">ENCARGO PENDIENTE DE CONFIRMAR</p>
</aside>
</div>'''

# ---------- Visítanos ----------
visita = f'''<section class="cab-pagina"><div class="envoltura"><h1>Visítanos</h1><p class="lead">{DIR}, {CP}.</p></div></section>
<div class="envoltura">
<div class="tarjetas">
<a class="tarjeta" href="tel:+34{TEL}">{I_TEL}<b>Llamar</b><span>{TELF}</span></a>
<a class="tarjeta" href="{WA}">{I_WA}<b>WhatsApp</b><span>Escríbenos</span></a>
<a class="tarjeta" href="{MAPS}">{I_MAP}<b>Cómo llegar</b><span>Parquesol, Valladolid</span></a>
</div>
<div class="visita" style="padding-bottom:clamp(36px,5vw,64px)">
<div>{ESTADO}{HORARIO}<p style="margin-top:22px"><a class="vidrio" href="{IG}">{I_IG}Síguenos en Instagram</a></p></div>
<iframe class="mapa" src="{EMBED}" title="Mapa de Obrador Balbino" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
</div></div>'''

# ================= v2: más completa y con movimiento =================
I_IG2 = I_IG
RESENAS = [
 ('Juan', 'Excelente lugar para comprar el pan y bollería, tiene desde empanadas hasta tartas por encargo. La atención al cliente es estupenda.'),
 ('Albi', 'Una panadería donde elaboran todo artesanalmente. Las empanadas, increíbles. ¡Las milhojas! Da gusto entrar y que te reciban así.'),
 ('Señor O', 'Panadería artesana de las que ya no quedan. Sus magdalenas de naranja son simplemente espectaculares, y la empanada de atún con huevo, de otro nivel.'),
 ('Gustavo M.', 'Magníficos bizcochos de chocolate, naranja y yogur, inmejorable atención. ¡Enhorabuena y gracias por seguir haciendo dulcería artesanal!'),
 ('José Antonio S.', 'Compro casi todos los días. La calidad del pan y de la bollería es notable. Otro producto estrella son sus magdalenas.'),
 ('Ángel', 'No busques más, este es el mejor obrador de Parquesol. He probado el pan, los saladitos, los lazos, las magdalenas de yogur y de aceite y la empanada de atún.'),
 ('Sara D.', '¡Un obrador de 10! Todo buenísimo: el pan, las magdalenas, las pastas... Además, el trato es inmejorable.'),
 ('Eva R.', 'Nos encantan todos sus productos, tienen auténticas delicias, todo artesanal y riquísimo.'),
]
def resena(n, t):
    return f'<figure class="res"><div class="estrellas" aria-label="5 de 5 estrellas">★★★★★</div><blockquote>{t}</blockquote><figcaption>{n} · reseña de Google</figcaption></figure>'

TIRA = ['croissants', 'magdalenas', 'empanada', 'hogazas', 'pastas', 'napolitanas', 'bunuelos', 'pasteles-chocolate', 'salados', 'bizcochos', 'magdalenas-chocolate', 'barras']
tira = '<div class="tira" aria-hidden="true"><div class="tira-in">' + ''.join(f'<img src="img/{n}-900.webp" alt="" loading="lazy">' for n in TIRA * 2) + '</div></div>'

PILARES = [('Masa madre', 'La base de nuestro pan.'), ('Fermentación lenta', 'Le damos al pan el tiempo que necesita.'),
           ('Cuarta generación', 'Una familia de panaderos.'), ('Hecho aquí', 'Todo sale de nuestro obrador de Parquesol.')]
pilares = '<div class="pilares">' + ''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in PILARES) + '</div>'

inicio = f'''
<section class="portada"><div class="envoltura">
<div class="entra">
<h1>Obrador<br>Balbino</h1>
<div class="raya" aria-hidden="true"></div>
<p class="lead">Pan de masa madre y fermentación lenta. Cuarta generación de panaderos, en Parquesol.</p>
<div class="botones"><a class="vidrio lleno" href="pan.html?v={V}">Ver el pan y los dulces</a><a class="vidrio" href="{MAPS}">{I_MAP}Cómo llegar</a></div>
<p class="dato" data-estado><span class="punto"></span><span>Consultando horario…</span></p>
</div>
<figure class="entra-f"><img src="img/pan-masa-madre-900.webp" alt="Pan de masa madre cortado, con la miga alveolada" width="900" height="1200" fetchpriority="high"><figcaption>Pan de masa madre del obrador</figcaption></figure>
</div></section>
{tira}
<section class="seccion"><div class="envoltura">{pilares}</div></section>

<section class="seccion avena"><div class="envoltura">
<div class="cabecera-s"><h2>Lo que sale del horno</h2><p>Todo se elabora en nuestro obrador, cada día.</p></div>
<div class="oficio">{''.join(f'<a href="pan.html?v={V}#{n}"><div class="marco"><img src="img/{n}-900.webp" alt="{a}" loading="lazy" width="900" height="1200"></div><h3>{t}</h3><p>{d}</p></a>' for n, a, t, d in oficio)}</div>
</div></section>

<section class="temporada"><div class="envoltura">
<div><h2>Roscón de Reyes</h2><p>Lo hacemos de forma artesanal en el obrador. Encárgalo con tiempo y pásate a recogerlo.</p></div>
<a class="vidrio encargar" href="encargos.html?v={V}">Encargar roscón</a>
</div></section>

<section class="seccion"><div class="envoltura dos">
<div class="marco"><img src="img/regalo-900.webp" alt="Bolsa de dulces de Obrador Balbino con lazo rojo" loading="lazy" width="640" height="1138"></div>
<div><h2>Cuatro generaciones haciendo pan</h2>
<p class="cita">Masa madre, fermentación lenta y el oficio de cuatro generaciones de panaderos.</p>
<p class="lead">Estamos en la calle Juan Martínez Villergas, en Parquesol. Pasa a por pan recién hecho, empanadas o una docena de magdalenas.</p>
<a class="vidrio" href="contacto.html?v={V}">Horario y cómo llegar</a></div>
</div></section>

<section class="seccion avena"><div class="envoltura">
<div class="cabecera-s"><h2>Lo que dicen de nosotros</h2><p><b class="nota">4,7</b> de 5 en Google, con 18 reseñas.</p></div>
<div class="res-dos">{resena(*RESENAS[2])}{resena(*RESENAS[6])}</div>
<p style="margin-top:28px"><a class="vidrio" href="contacto.html?v={V}#resenas">Leer más reseñas</a></p>
</div></section>

<section class="seccion"><div class="envoltura visita">
<div><h2 style="margin-bottom:18px">Horario</h2>{ESTADO}{HORARIO}</div>
<div><h2 style="margin-bottom:18px">Encargos</h2><p class="lead">Tartas, roscones, empanadas o pan para una comida: dinos qué necesitas y para qué día, y te confirmamos por teléfono.</p><a class="vidrio encargar" href="encargos.html?v={V}">Encargar</a></div>
</div></section>
'''

# ---- Pan y dulces: galería fijada que pasa en horizontal + familias con aparición
GAL = [('hogazas', 'Hogazas de masa madre'), ('empanada-corte', 'Empanada artesana'), ('magdalenas', 'Magdalenas caseras'), ('croissants', 'Croissants'),
       ('pasteles-chocolate', 'Pasteles'), ('salados', 'Saladitos'), ('pastas', 'Pastas'), ('bunuelos', 'Buñuelos')]
galeria = f'''<section class="pin" data-pin><div class="pin-sticky">
<div class="envoltura pin-cab"><h2>Del obrador al mostrador</h2><p>Desliza hacia abajo para ver lo que hacemos.</p></div>
<div class="pin-pista">{''.join(f'<figure><img src="img/{n}-900.webp" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for n, c in GAL)}</div>
<div class="envoltura"><div class="pin-barra"><span></span></div></div>
</div></section>'''
fam.insert(4, ('saladitos', 'Saladitos', 'Para picar o para una celebración.', [('salados', 'Saladitos de hojaldre', 'Saladitos')]))
fam[5][3][:] = [('pastas', 'Pastas con guinda', 'Pastas'), ('pastas-chocolate', 'Pastas bañadas en chocolate', 'Pastas de chocolate'), ('pasteles-chocolate', 'Pasteles rellenos de nata', 'Pasteles de nata'), ('bunuelos', 'Buñuelos', 'Buñuelos'),
               ('bizcochos', 'Bizcochos', 'Bizcochos'), ('pasteles', 'Pasteles rellenos', 'Pasteles'), ('pastel', 'Pastel de capas con chocolate', 'Pasteles de capas')]
pan = f'''<section class="cab-pagina"><div class="envoltura"><h1>Pan y dulces</h1><p class="lead">Lo que hacemos en el obrador. Las fotos son nuestras; lo que hay cada día puede variar, así que si buscas algo concreto, llámanos.</p></div></section>
{galeria}''' + ''.join(f'''<section class="familia" id="{k}">{''.join(f'<span id="{a}"></span>' for a in anclas.get(k, []))}<div class="envoltura">
<div class="txt"><h2>{t}</h2><p>{d}</p></div>
<div class="fotos">{''.join(f'<figure class="aparece"><div class="marco"><img src="img/{n}-900.webp" alt="{a}" loading="lazy"></div><figcaption>{c}</figcaption></figure>' for n, a, c in fs)}</div>
</div></section>''' for k, t, d, fs in fam) + f'''<section class="seccion"><div class="envoltura" style="text-align:center"><h2>¿Quieres reservar algo?</h2><p class="lead" style="margin:14px auto 24px">Encárgalo y pásate a recogerlo cuando te venga bien.</p><a class="vidrio encargar" href="encargos.html?v={V}">Encargar</a></div></section>'''

# ---- Contacto
FAQ = [('¿Hacéis tartas y roscones por encargo?', 'Sí. Puedes encargarlos desde la página de encargos, por WhatsApp o llamando al ' + TELF + '. Te confirmamos el día y la hora de recogida.'),
       ('¿Abrís los fines de semana?', 'Sí: sábados y domingos, de 9:00 a 15:00. De lunes a viernes abrimos de 8:00 a 15:00 y de 17:15 a 21:15.'),
       ('¿Dónde estáis exactamente?', 'En la calle Juan Martínez Villergas, 8, en Parquesol (Valladolid).'),
       ('¿Cómo se paga un encargo?', 'Se paga al recogerlo en el obrador. No hace falta pagar nada por adelantado.')]
contacto = f'''<section class="cab-pagina"><div class="envoltura"><h1>Contacto</h1><p class="lead">{DIR}, {CP}. Llámanos, escríbenos o pásate por el obrador.</p></div></section>
<div class="envoltura">
<div class="tarjetas t4">
<a class="tarjeta c-tel" href="tel:+34{TEL}">{I_TEL}<b>Llamar</b><span>{TELF}</span></a>
<a class="tarjeta c-wa" href="{WA}">{I_WA}<b>WhatsApp</b><span>Escríbenos</span></a>
<a class="tarjeta c-map" href="{MAPS}">{I_MAP}<b>Cómo llegar</b><span>Parquesol, Valladolid</span></a>
<a class="tarjeta c-ig" href="{IG}">{I_IG}<b>Instagram</b><span>@obradorbalbino</span></a>
</div>
<div class="visita" style="padding-bottom:clamp(36px,5vw,64px)">
<div><h2 style="margin-bottom:18px">Horario</h2>{ESTADO}{HORARIO}</div>
<iframe class="mapa" src="{EMBED}" title="Mapa de Obrador Balbino" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
</div></div>
<section class="seccion avena" id="resenas"><div class="envoltura">
<div class="cabecera-s"><h2>Reseñas</h2><p><b class="nota">4,7</b> de 5 en Google, con 18 reseñas.</p></div>
</div>
<div class="carrusel" aria-label="Reseñas de clientes"><div class="carrusel-in">{''.join(resena(*r) for r in RESENAS)}{''.join(resena(*r).replace('<figure class="res"', '<figure class="res" aria-hidden="true"') for r in RESENAS)}</div></div>
</section>
<section class="seccion"><div class="envoltura faq-env">
<h2>Preguntas frecuentes</h2>
<div class="faq">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)}</div>
</div></section>
<section class="seccion avena tienda-s"><div class="envoltura">
<div class="cabecera-s"><h2>Nuestra tienda</h2><p>Calle Juan Martínez Villergas, 8, en Parquesol. Busca el cartel de Balbino.</p></div>
<div class="tienda-fotos"><figure class="aparece"><div class="marco"><img src="img/fachada-900.webp" alt="Fachada de Obrador Balbino con su cartel y el escaparate" loading="lazy" width="900" height="1125"></div><figcaption>La fachada</figcaption></figure><figure class="aparece"><div class="marco"><img src="img/tienda-900.webp" alt="Interior de la tienda con el mostrador y las vitrinas" loading="lazy" width="640" height="1138"></div><figcaption>Dentro del obrador</figcaption></figure></div>
</div></section>
<section class="temporada"><div class="envoltura"><div><h2>¿Quieres encargar algo?</h2><p>Dinos qué necesitas y para qué día.</p></div><a class="vidrio encargar" href="encargos.html?v={V}">Encargar</a></div></section>'''

D = 'Obrador Balbino, panadería artesana en Parquesol (Valladolid): pan de masa madre y fermentación lenta, empanadas artesanas y magdalenas caseras.'
for f, t, c in [('index.html', 'Obrador Balbino · Pan artesanal en Parquesol, Valladolid', inicio),
                ('pan.html', 'Pan y dulces · Obrador Balbino', pan),
                ('encargos.html', 'Encargos · Obrador Balbino', encargos),
                ('contacto.html', 'Contacto · Obrador Balbino', contacto)]:
    open(os.path.join(B, f), 'w').write(pagina(f, t, D, c))
from contador import inyecta
print('páginas ok, contador en', inyecta(B, 'obrador-balbino'))
