import re
from gen import *

SF = {'in': [('whoosh', 0), ('pop', 0.4)], 'hit': [('whoosh', 0), ('hit', 0.1)], 'ok': [('whoosh', 0), ('notify', 0.5)], 'alarm': [('whoosh', 0), ('alarm', 0.3), ('glitch', 0.3)],
      'scare': [('heartbeat', 0), ('sting', 0), ('heartbeat', 0.45), ('glitch', 0.8)], 'end': [('whoosh', 0), ('pop', 0.3), ('pop', 0.5), ('notify', 0.62)], 'rise': [('riser', 0), ('pop', 0.6)],
      'buzz': [('whoosh', 0), ('buzz', 0.2), ('notify', 0.4)], 'pops': [('whoosh', 0), ('pop', 0.3), ('pop', 0.5), ('pop', 0.7)], 'fail': [('whoosh', 0), ('fail', 0.5)], 'tick': [('whoosh', 0)] + [('tick', 0.1 + 0.7 * i / 14) for i in range(15)]}
SAY = [('@minimocodigo', 'mínimo código'), ('GHz', 'gigahercios'), ('FPS', 'efe pe ese'), ('VPN', 've pe ene'), ('DNS', 'de ene ese'), ('QR', 'ku erre'), ('HTTP', 'hache te te pe'), ('IP', 'i pe'),
       ('404', 'cuatro cero cuatro'), ('wifi', 'guifi'), ('Wi-Fi', 'guifi'), ('SIM', 'sim'), ('SMS', 'ese eme ese'), ('2:40', 'dos con cuarenta'), ('11:11', 'once con once'), ('1234', 'uno dos tres cuatro'), ('3:00', 'las tres'),
       ('11:40', 'once cuarenta'), ('…', '...'), ('a 00', 'a cero cero'), ('1947', 'mil novecientos cuarenta y siete'), ('1994', 'mil novecientos noventa y cuatro'), ('1900', 'mil novecientos'), ('1999', 'mil novecientos noventa y nueve'), ('24', 'veinticuatro'), ('60', 'sesenta'), ('30', 'treinta'), ('99', 'noventa y nueve')]
def say(s):
    for a, b in SAY: s = s.replace(a, b)
    return s

def T1(items, endp=None):
    out = []; n = len(items)
    for i, (art, cap, sf, *r) in enumerate(items):
        pad = r[0] if r else (1.0 if i == n - 1 else 0.35); o = {}
        if sf == 'scare': o = dict(kb=0.12, vig=0.8, fo=0.6); pad = r[0] if r else 1.3
        out.append(mk1(art, cap, say(cap), pad, SF[sf], bg=i + 1 if i < n - 1 else 10, **o))
    return out
def T2(items):
    out = []; n = len(items)
    for i, (art, cap, sf, *r) in enumerate(items):
        pad = r[0] if r else (1.0 if i == n - 1 else 0.35); out.append(mk2(art, cap, say(cap), pad, SF[sf]))
    return out
def T3(items):
    out = []; n = len(items)
    for i, (art, cap, sf, *r) in enumerate(items):
        pad = r[0] if r else (1.0 if i == n - 1 else 0.35); out.append(mk3(art, cap, say(cap), pad, SF[sf], bg=(i + (3 if i == n - 1 else 0)) % 8))
    return out
CTA = 'Sigue @minimocodigo para más.'
def bet(*a, **k): return c_scene(*a, **k)

V = {}
# ================= T1 suspenso =================
V['t1_tienda2'] = T1([
 (k_big('PARTE 2', 'La tienda de las 3 AM', shake=True), 'Parte dos. La línea misteriosa seguía ahí, esperando.', 'hit'),
 (k_code(st.CODE[:6], sus=st.SUS, fname='tienda.js'), 'Marco la leyó despacio. Era código escondido, hecho para pasar desapercibido.', 'in'),
 (k_icon('user', 'Un ex programador', 'Trabajó en la tienda hace dos años'), 'La había dejado alguien: un programador que trabajó en la tienda tiempo atrás.', 'in'),
 (k_icon('key', 'Seguía activa', 'Su clave nunca se canceló', acc=(235, 70, 90)), 'Y lo peor: la clave de ese programador seguía activa, dos años después.', 'alarm'),
 (k_chain(['Entró a las 3 AM', 'Apagó los pagos', 'Borró el rastro'], marks=['x', 'x', 'x'], qmark=False), 'Esa noche alguien usó esa clave, apagó los pagos y trató de borrar el rastro.', 'buzz'),
 (k_icon('folder', 'Una copia de ayer', 'Marco hacía respaldo diario', acc=(60, 200, 120)), 'Por suerte, Marco tenía una copia de seguridad de la noche anterior.', 'ok'),
 (k_graph('ventas por hora', 'De vuelta', up=True), 'Restauró la tienda, cambió todas las claves, y en cuatro horas volvió a vender.', 'rise'),
 (k_chain(['Respaldo diario', 'Claves nuevas', 'Verificación en 2 pasos'], qmark=False), 'Desde entonces: respaldo diario, claves nuevas y verificación en dos pasos.', 'pops'),
 (k_icon('magnifier', '¿Quién entró?', 'Marco aún no lo sabe', acc=(255, 190, 60), shake=True), 'Pero hay algo que Marco nunca supo: quién usó esa clave esa noche.', 'scare'),
 (k_end('MAÑANA', 'NUEVA HISTORIA'), 'Mañana, otra historia. Sigue @minimocodigo para no perdértela.', 'end'),
])
V['t1_sim1'] = T1([
 (k_clock('11:11', 'de la noche'), 'Lucía dormía cuando su celular se quedó sin señal. Eran las 11:11 de la noche.', 'hit'),
 (k_icon('phone', 'Sin servicio', 'Solo llamadas de emergencia', acc=(120, 126, 150)), 'Pensó que era la red. Lo apagó, lo prendió. Nada.', 'in'),
 (k_phone('11:40', [('Correo', 'Contraseña cambiada'), ('Banco', 'Código de verificación'), ('Correo', 'Nuevo inicio de sesión')], cap='desde su tablet'), 'Entonces vio su correo desde la tablet: tres avisos seguidos. Alguien entraba a sus cuentas.', 'buzz'),
 (k_alert('BANCO', 'Código de verificación enviado a tu número', 'warn'), 'Su banco acababa de enviar un código. Pero a ella no le llegó.', 'alarm'),
 (k_pair('phone', 'Lucía', 'user', 'Desconocido'), 'Ese código le llegó a otra persona, porque su número ya no estaba en su teléfono.', 'in'),
 (k_count('saldo de su cuenta', 1200, 0, pre='$', col=(255, 90, 110)), 'En minutos, el saldo de Lucía empezó a bajar.', 'rise'),
 (k_big('¿CÓMO?', 'Sin tener su celular', shake=True), '¿Cómo pudo alguien quitarle su número sin tener su celular?', 'hit'),
 (k_icon('magnifier', 'Una llamada rara', 'Esa misma tarde', acc=(255, 190, 60), shake=True), 'Lucía recordó una llamada extraña de esa tarde. Y ahí empezó a entenderlo.', 'scare'),
 (k_end('PARTE 2', 'MAÑANA'), 'Mañana te cuento qué pasó. Sigue @minimocodigo para no perderte la parte dos.', 'end'),
])
V['t1_sim2'] = T1([
 (k_big('PARTE 2', 'El número robado', shake=True), 'Parte dos. Lucía descubrió cómo le quitaron su número.', 'hit'),
 (k_chat([(1, 'Perdí mi chip, necesito uno nuevo'), (0, 'Confirme sus datos, por favor'), (1, 'Nombre y fecha de nacimiento...')], title='Llamada a la operadora'), 'El atacante llamó a la operadora fingiendo ser ella. Dijo que había perdido su chip.', 'in'),
 (k_icon('user', 'Datos de Lucía', 'Los había publicado ella misma', acc=(255, 190, 60)), 'Tenía sus datos porque Lucía los había publicado en sus redes sociales.', 'in'),
 (k_pair('phone', 'Chip de Lucía', 'phone', 'Chip del atacante'), 'La operadora pasó el número a otro chip. A eso se le llama SIM swap, cambio de chip.', 'alarm'),
 (k_icon('mail', 'Códigos por SMS', 'Ahora le llegan a otro', acc=(235, 70, 90)), 'Y como el banco mandaba los códigos por mensaje, todo le llegó al atacante.', 'buzz'),
 (k_icon('phone', 'Llamó al banco', 'Desde un teléfono prestado', acc=(60, 200, 120)), 'Lucía llamó al banco desde un teléfono prestado y logró frenar el resto.', 'ok'),
 (k_chain(['PIN en tu chip', 'App de códigos', 'No publiques tus datos'], qmark=False), 'Tres defensas: un PIN en tu operadora, una app de códigos y no publicar tus datos.', 'pops'),
 (k_end('MAÑANA', 'NUEVA HISTORIA'), 'Mañana, otra historia. Sigue @minimocodigo para no perdértela.', 'end'),
])
V['t1_camara1'] = T1([
 (k_clock('2:40', 'de la madrugada'), 'Diego despertó con sed. Eran las 2:40 de la madrugada.', 'hit'),
 (k_icon('camera', 'Cámara de la sala', 'Se movía sola', acc=(120, 126, 150), shake=True), 'Al pasar por la sala vio que la cámara de seguridad se movía sola.', 'buzz'),
 (k_icon('phone', 'Sin sesión activa', 'Nadie la controlaba desde su app', acc=(255, 190, 60)), 'Revisó la app en su celular. Nadie la estaba usando. Eso no tenía sentido.', 'in'),
 (k_alert('CÁMARA', 'Se está transmitiendo audio', 'warn'), 'De pronto, la cámara emitió un sonido. Una voz desconocida salió del parlante.', 'alarm'),
 (k_big('¿QUIÉN?', 'Lo estaban mirando', shake=True), 'Alguien lo estaba mirando desde otro lugar. Y Diego no sabía desde dónde.', 'hit'),
 (k_chain(['Router', 'Wifi', 'Cámara'], qmark=True), 'Revisó el router, el wifi y la cámara. Todo parecía normal.', 'pops'),
 (k_icon('key', '¿La clave?', 'Algo que olvidó al instalarla', acc=(255, 190, 60), shake=True), 'Entonces recordó algo que había olvidado hacer el día que instaló la cámara.', 'scare'),
 (k_end('PARTE 2', 'MAÑANA'), 'Mañana te cuento qué pasó. Sigue @minimocodigo para no perderte la parte dos.', 'end'),
])
V['t1_camara2'] = T1([
 (k_big('PARTE 2', 'La clave de fábrica', shake=True), 'Parte dos. Diego abrió la configuración de su cámara.', 'hit'),
 (k_code(['usuario: admin', 'clave: 1234', 'acceso remoto: activo', 'actualización: nunca'], fname='camara.cfg'), 'Usuario: admin. Clave: 1234. La misma que traía de fábrica.', 'tick'),
 (k_icon('globe', 'Internet lo ve todo', 'Hay buscadores de dispositivos', acc=(80, 120, 255)), 'Hay programas que buscan por internet cámaras con claves comunes, y las prueban solos.', 'in'),
 (k_chain(['Probó admin', 'Probó 1234', 'Entró'], marks=['x', 'x', 'x'], qmark=False), 'El intruso solo tuvo que probar las claves más comunes. Y entró.', 'buzz'),
 (k_icon('lock', 'Clave nueva', 'Larga y única', acc=(60, 200, 120)), 'Diego cambió la clave por una larga y única, y actualizó el aparato.', 'ok'),
 (k_chain(['Cambia claves de fábrica', 'Actualiza tus aparatos', 'Red aparte para ellos'], qmark=False), 'Tres reglas: cambia las claves de fábrica, actualiza tus aparatos y ponlos en una red aparte.', 'pops'),
 (k_end('MAÑANA', 'NUEVA HISTORIA'), 'Mañana, otra historia. Sigue @minimocodigo para no perdértela.', 'end'),
])
V['t1_juego1'] = T1([
 (k_icon('game', 'El juego de moda', 'Costaba mucho dinero', acc=(235, 90, 70)), 'Santi quería el videojuego del momento, pero costaba mucho. Y encontró una versión gratis.', 'hit'),
 (k_chat([(0, 'Descarga gratis, todo desbloqueado'), (1, '+9,999 descargas'), (0, 'Desactiva tu antivirus antes')], title='Foro'), 'Un enlace en un foro prometía todo desbloqueado. Solo había que apagar el antivirus.', 'in'),
 (k_icon('warn', 'Apaga el antivirus', 'Dice que es un falso positivo', acc=(255, 190, 60)), '¿Apagar el antivirus? Santi dudó un segundo… y le dio clic.', 'alarm'),
 (k_icon('game', 'Instalado', 'Todo desbloqueado', acc=(60, 200, 120)), 'El juego abrió perfecto. Santi estaba feliz.', 'ok'),
 (k_clock('3:00', 'el ventilador sonando'), 'Pero esa noche su computadora no dejaba de hacer ruido, aunque nadie la usaba.', 'buzz'),
 (k_count('uso del procesador', 5, 100, suf='%'), 'Abrió el administrador de tareas: el procesador al cien por ciento, sin hacer nada.', 'rise'),
 (k_alert('CUENTA', 'Inicio de sesión desde otro país', 'warn'), 'Y entonces le llegó un aviso: alguien entraba a su cuenta del juego desde otro país.', 'scare'),
 (k_end('PARTE 2', 'MAÑANA'), 'Mañana te cuento qué pasó. Sigue @minimocodigo para no perderte la parte dos.', 'end'),
])
V['t1_juego2'] = T1([
 (k_big('PARTE 2', 'El juego gratis', shake=True), 'Parte dos. Santi buscó qué había en su computadora.', 'hit'),
 (k_icon('bug', 'Programa escondido', 'Dentro del instalador', acc=(235, 70, 90)), 'Dentro del instalador había programas escondidos que Santi nunca vio.', 'in'),
 (k_pair('laptop', 'Tu PC', 'coin', 'Minado de cripto'), 'Uno usaba su computadora para minar criptomonedas para otra persona, gastando su luz.', 'buzz'),
 (k_pair('key', 'Tus claves', 'user', 'Ladrón'), 'Otro copiaba las claves guardadas en su navegador y las mandaba a un ladrón.', 'alarm'),
 (k_chain(['Borró el juego', 'Escaneó su PC', 'Cambió sus claves'], qmark=False), 'Santi borró el juego, escaneó su computadora y cambió sus claves desde otro dispositivo.', 'pops'),
 (k_icon('shield', 'Solo tiendas oficiales', 'Lo gratis a veces sale caro', acc=(60, 200, 120)), 'Lo gratis a veces sale caro. Descarga de tiendas oficiales y no apagues tu antivirus.', 'ok'),
 (k_end('MAÑANA', 'ÚLTIMA HISTORIA'), 'Mañana, la última historia del año. Sigue @minimocodigo.', 'end'),
])
V['t1_copia'] = T1([
 (k_clock('11:40', 'noche del 31 de diciembre'), 'Era 31 de diciembre. Ana quería terminar su trabajo antes de la cena de año nuevo.', 'hit'),
 (k_icon('folder', 'Todo el año', 'Fotos, trabajos y documentos', acc=(255, 190, 60)), 'En su laptop estaban todas las fotos del año y su proyecto más importante.', 'in'),
 (k_alert('LAPTOP', 'Error del disco duro', 'warn'), 'De pronto la pantalla se puso negra. El disco falló.', 'alarm'),
 (k_count('archivos en la laptop', 4820, 0, col=(255, 90, 110)), 'Reinició diez veces. Cada vez había menos archivos. El año entero desaparecía.', 'rise'),
 (k_icon('cloud', 'Copia en la nube', 'Se subió esa mañana', acc=(60, 200, 120)), 'Hasta que recordó: esa misma mañana había activado la copia automática en la nube.', 'ok'),
 (k_graph('recuperando archivos', '100%', up=True), 'Abrió la nube desde su celular. Todo estaba ahí, hasta el último archivo.', 'rise'),
 (k_chain(['Copia automática', 'Una copia fuera de casa', 'Probar que funcione'], qmark=False), 'Tres reglas de respaldo: automática, una copia fuera de casa y probar que funcione.', 'pops'),
 (k_big('FELIZ AÑO', 'Respalda hoy, empieza tranquilo'), 'Feliz año nuevo. Respalda hoy y empieza el año tranquilo.', 'ok'),
 (k_end('FELIZ', 'AÑO NUEVO'), 'Gracias por seguirme este mes. Sigue @minimocodigo el próximo año.', 'end'),
])
# ================= T2 explicativos =================
V['t2_microondas'] = T2([
 (e_vs(('wifi', 'Wi-Fi'), ('bolt', 'Microondas')), '¿Sabías que tu microondas puede dejar tu wifi sin señal?', 'in'),
 (e_flow([('wifi', 'Wi-Fi 2.4 GHz'), ('bolt', 'Horno 2.4 GHz')]), 'Muchos routers usan casi la misma frecuencia que los hornos: 2.4 GHz.', 'in'),
 (e_hero('bolt', 'Interferencia', 'Dos señales, mismo espacio'), 'Cuando el horno funciona, una pequeña parte de esa energía se escapa e interfiere.', 'in'),
 (e_hero('wifi', 'Se traba el video', 'Menos velocidad o sin conexión'), 'Por eso el video se traba o la conexión se cae mientras calientas tu comida.', 'fail'),
 (e_vs(('wifi', '2.4 GHz'), ('globe', '5 GHz')), 'La solución: usar la banda de 5 GHz, que es más rápida y no choca con el microondas.', 'in'),
 (e_hero('wifi', '5 GHz', 'Más veloz, menos alcance'), 'Eso sí, la banda de 5 llega menos lejos y las paredes le afectan más.', 'in'),
 (e_list([('wifi', 'Acércate al router'), ('wifi', 'Usa la banda de 5 GHz'), ('bolt', 'Router lejos del horno')]), 'Acércate al router, usa la banda de 5 y no pongas el router junto al microondas.', 'pops'),
 (e_cta('Más datos de tecnología'), CTA, 'end'),
])
V['t2_bug'] = T2([
 (e_hero('bug', 'El primer bug', 'Un insecto de verdad'), '¿Sabías que el primer bug de la historia fue un insecto de verdad?', 'in'),
 (e_num('1947', 'Universidad de Harvard', 'año del hallazgo'), 'En 1947, el equipo de una computadora enorme llamada Mark dos tenía un fallo.', 'in'),
 (e_hero('server', 'Una sala completa', 'Funcionaba con relevadores'), 'Esa computadora llenaba una sala entera y funcionaba con piezas mecánicas llamadas relevadores.', 'in'),
 (e_hero('bug', 'Una polilla atrapada', 'Dentro de un relevador'), 'Al revisarla, encontraron una polilla atrapada dentro de uno de los relevadores.', 'fail'),
 (e_hero('folder', 'Pegada en el cuaderno', 'Primer caso real de un bug'), 'La pegaron en el cuaderno de registro, con una nota: primer caso real de un bug encontrado.', 'in'),
 (e_hero('user', 'Grace Hopper', 'Pionera de la programación'), 'Grace Hopper ayudó a que esta historia se hiciera famosa en el mundo de la computación.', 'in'),
 (e_hero('bug', 'La palabra ya existía', 'Se usaba en ingeniería'), 'Aunque la palabra bug ya se usaba para fallos técnicos. Esa polilla solo la hizo legendaria.', 'in'),
 (e_cta('Más datos de tecnología'), CTA, 'end'),
])
V['t2_dns'] = T2([
 (e_hero('globe', 'DNS', 'La agenda de internet'), '¿Sabías que internet usa una agenda gigante para encontrar las páginas?', 'in'),
 (e_hero('user', 'Tú escribes un nombre', 'Como una dirección web'), 'Tú escribes un nombre fácil de recordar, porque recordar números sería imposible.', 'in'),
 (e_num('192.0.2.1', 'Dirección IP', 'lo que entiende la máquina'), 'Pero las computadoras no entienden nombres. Solo números llamados direcciones IP.', 'in'),
 (e_flow([('user', 'Tu navegador'), ('server', 'Servidor DNS'), ('globe', 'La página')]), 'Tu navegador le pregunta a un servidor DNS: ¿cuál es el número de esta página?', 'pops'),
 (e_hero('server', 'El DNS responde', 'Te da el número correcto'), 'El servidor DNS responde con el número y tu navegador va directo a esa página.', 'in'),
 (e_hero('bolt', 'En milisegundos', 'Antes de que cargue'), 'Todo eso pasa en milisegundos, antes de que veas aparecer la página.', 'rise'),
 (e_hero('warn', 'Si el DNS falla', 'La página no abre'), 'Y si el DNS falla, la página puede estar bien, pero tú no puedes llegar a ella.', 'fail'),
 (e_cta('Más datos de tecnología'), CTA, 'end'),
])
V['t2_404'] = T2([
 (e_hero('warn', 'Error 404', 'Página no encontrada'), '¿Sabes qué significa realmente el error 404?', 'in'),
 (e_flow([('user', 'Tú pides'), ('server', 'Servidor'), ('x', 'No existe')]), 'Tu navegador pide una página. El servidor responde. Pero esa página no existe.', 'pops'),
 (e_num('404', 'Código HTTP', 'no encontrado'), 'Cada respuesta de una web lleva un número. El 404 significa: no encontrado.', 'in'),
 (e_list([('check', '200: todo bien'), ('warn', '404: no existe'), ('server', '500: falló el servidor')]), 'El 200 es todo bien. El 404, que no existe. Y el 500, que el servidor falló.', 'pops'),
 (e_hero('server', 'El servidor funciona', 'No encuentra esa dirección'), 'Un 404 no significa que el sitio esté caído. Solo que esa dirección no existe.', 'in'),
 (e_hero('magnifier', 'Causas comunes', 'Enlace roto o página borrada'), 'Pasa por un enlace mal escrito, una página borrada o que cambió de lugar.', 'in'),
 (e_hero('globe', 'Una buena web', 'Tiene un 404 útil'), 'Una buena web te muestra un 404 amable, con un buscador o un enlace al inicio.', 'in'),
 (e_cta('Más datos de tecnología'), CTA, 'end'),
])
V['t2_qr'] = T2([
 (e_hero('qr', 'Código QR', 'Cuadritos con información'), '¿Sabías que un código QR guarda información en cuadritos blancos y negros?', 'in'),
 (e_hero('camera', 'Tu cámara lo lee', 'Y lo vuelve texto'), 'Tu cámara lo escanea y convierte esos cuadros en texto, como una dirección web.', 'in'),
 (e_hero('qr', 'Tres esquinas', 'Indican cómo está girado'), 'Los tres cuadros grandes de las esquinas le dicen a la cámara cómo está girado el código.', 'in'),
 (e_hero('shield', 'Corrección de errores', 'Funciona aunque esté dañado'), 'Además guarda datos extra, y por eso puede leerse aunque esté rayado o sucio.', 'in'),
 (e_hero('qr', 'Inventado en Japón', 'En 1994, para fábricas'), 'Se inventó en Japón, en 1994, para rastrear piezas de autos en una fábrica.', 'in'),
 (e_hero('warn', 'Cuidado', 'Puede llevar a un sitio falso'), 'Pero cuidado: un QR puede llevarte a una página falsa. Mira bien la dirección antes de entrar.', 'alarm'),
 (e_cta('Más datos de tecnología'), CTA, 'end'),
])
V['t2_fps'] = T2([
 (e_hero('game', 'FPS', 'Cuadros por segundo'), '¿Sabías que un videojuego es una secuencia de imágenes que cambian muy rápido?', 'in'),
 (e_num('60', 'cuadros por segundo', 'un juego fluido'), 'Cuando un juego corre a 60 FPS, tu pantalla muestra 60 imágenes cada segundo.', 'in'),
 (e_num('24', 'cuadros por segundo', 'el cine clásico'), 'El cine, tradicionalmente, usa 24 imágenes por segundo.', 'in'),
 (e_vs(('game', '30 FPS'), ('game', '60 FPS')), 'Con más cuadros, el movimiento se ve más suave y el control se siente más rápido.', 'in'),
 (e_hero('chip', 'Depende de tu equipo', 'Procesador y tarjeta gráfica'), 'Los FPS dependen de tu procesador, tu tarjeta gráfica y qué tan pesado sea el juego.', 'in'),
 (e_hero('laptop', 'Monitor de 60 Hz', 'Muestra 60 imágenes por segundo'), 'Y ojo: un monitor de 60 hercios no puede mostrar más de 60 imágenes por segundo.', 'in'),
 (e_list([('game', 'Baja los gráficos'), ('gear', 'Actualiza controladores'), ('laptop', 'Cierra otros programas')]), 'Para subir FPS: baja los gráficos, actualiza controladores y cierra otros programas.', 'pops'),
 (e_cta('Más datos de tecnología'), CTA, 'end'),
])
V['t2_y2k'] = T2([
 (e_hero('clock', 'Efecto 2000', 'El miedo a la medianoche'), '¿Sabías que un cambio de año puso nerviosos a los programadores de todo el mundo?', 'in'),
 (e_num('99', 'Dos dígitos', 'para guardar el año'), 'Muchos programas viejos guardaban el año con solo dos números, para ahorrar memoria.', 'in'),
 (e_flow([('clock', '1999'), ('bolt', '00'), ('warn', '¿1900?')]), 'Al pasar de 99 a 00, un programa podía creer que volvía a 1900.', 'pops'),
 (e_hero('warn', 'Posibles fallos', 'Bancos, facturas, sistemas'), 'Se temían errores en bancos, facturas y sistemas importantes.', 'alarm'),
 (e_hero('gear', 'Años de trabajo', 'Miles de programadores'), 'Por eso miles de programadores pasaron años revisando y corrigiendo código.', 'in'),
 (e_hero('check', 'Llegó el año 2000', 'Casi nada falló'), 'Cuando llegó el año dos mil, hubo fallos menores, pero casi nada grave.', 'ok'),
 (e_hero('shield', 'Se arregló a tiempo', 'Gracias a ese trabajo'), 'No era mentira: se arregló a tiempo, gracias a todo ese trabajo.', 'in'),
 (e_cta('Feliz año nuevo'), 'Feliz año nuevo. Sigue @minimocodigo para más datos.', 'end'),
])
# ================= T3 personajes =================
V['t3_wifi'] = T3([
 (bet('wifi', 'happy', 'Wifi gratis', bub='¡Wifi gratis en el café!'), 'Beto llegó a un café y vio un wifi gratis. ¡Perfecto!', 'in'),
 (bet('laptop', 'happy', 'Su banco', bub='Reviso mi saldo'), 'Se conectó sin pensarlo y entró a su banco para revisar su saldo.', 'in'),
 (bet('wifi', 'worry', 'Red falsa', fx='bad'), 'Pero alguien había creado una red falsa con el mismo nombre.', 'alarm'),
 (bet('key', 'shock', 'Su clave', fx='steal'), 'Todo lo que Beto escribía pasaba por esa red. Incluso su clave.', 'buzz'),
 (bet('mail', 'sad', 'Alertas', fx='notify'), 'Horas después, su banco le avisó de movimientos que él no hizo.', 'fail'),
 (bet('shield', 'think', 'Datos móviles o VPN', fx='check'), 'Beto aprendió: en redes públicas no entres al banco. Usa tus datos móviles o una VPN.', 'ok'),
 (bet('wifi', 'calm', bub='¿Cuál es la red oficial?'), 'Y antes de conectarte, pregunta cuál es la red oficial del lugar.', 'in'),
 (c_end('¿Usas wifi', 'público?'), '¿Y tú usas wifi público para todo? Sigue @minimocodigo para más consejos.', 'end'),
])
V['t3_enlace'] = T3([
 (bet('mail', 'happy', fx='notify', bub='¡Gané un premio!'), 'Beto recibió un mensaje: ganaste un teléfono nuevo. Solo entra a este enlace.', 'in'),
 (bet('phone', 'think', bub='¿Yo participé?'), 'Se emocionó, pero algo no cuadraba: él no había participado en nada.', 'in'),
 (bet('globe', 'worry', 'Enlace raro', fx='cross'), 'La dirección era rara, con letras y números mezclados y un nombre parecido al de una tienda real.', 'alarm'),
 (bet('key', 'shock', 'Tus datos', fx='steal'), 'Esas páginas copian a tiendas reales para robar tus claves y datos de tarjeta.', 'buzz'),
 (bet('warn', 'calm', bub='Si me apuran, desconfío'), 'Siempre meten prisa: ahora, hoy, última oportunidad. Si te apuran, desconfía.', 'in'),
 (bet('shield', 'happy', 'Borrar y bloquear', fx='check'), 'Beto no abrió nada. Borró el mensaje y bloqueó el número.', 'ok'),
 (bet('user', 'think', bub='Entro yo mismo a la página'), 'Si tienes dudas, entra tú mismo a la página oficial, sin tocar enlaces del mensaje.', 'in'),
 (c_end('¿Tocarías', 'ese enlace?'), 'Y tú, ¿habrías tocado ese enlace? Sigue @minimocodigo para más consejos.', 'end'),
])
V['t3_update'] = T3([
 (bet('gear', 'calm', 'Actualización', fx='notify', bub='Luego lo hago'), 'Beto tenía una actualización pendiente hace meses. Siempre decía: luego lo hago.', 'in'),
 (bet('phone', 'happy', bub='Mañana, sin falta'), 'Su celular se lo recordaba cada día. Y cada día, él la posponía.', 'in'),
 (bet('bug', 'worry', 'Falla conocida', fx='bad'), 'Pero esas actualizaciones arreglan fallas de seguridad que ya son públicas.', 'alarm'),
 (bet('folder', 'shock', 'Sus fotos', fx='steal'), 'Un atacante usó justo esa falla para meterse en su teléfono.', 'buzz'),
 (bet('folder', 'sad', 'Fotos perdidas', fx='cross'), 'Beto perdió fotos y tuvo que cambiar todas sus claves.', 'fail'),
 (bet('gear', 'happy', 'Automático', fx='check', bub='Ya las activé'), 'Ahora activó las actualizaciones automáticas y duerme más tranquilo.', 'ok'),
 (c_end('¿Tienes algo', 'pendiente?'), '¿Tú tienes alguna actualización pendiente? Sigue @minimocodigo para más consejos.', 'end'),
])
V['t3_respaldo'] = T3([
 (bet('phone', 'happy', bub='Mil fotos aquí'), 'Beto guardaba mil fotos de sus partidas, sus amigos y su familia, solo en su celular.', 'in'),
 (bet('phone', 'shock', 'Se cayó', fx='shake'), 'Un día, el celular se le cayó al piso. La pantalla se apagó.', 'hit'),
 (bet('x', 'sad', 'No enciende', fx='cross'), 'No volvió a encender. Y las fotos estaban solo ahí.', 'fail'),
 (bet('folder', 'sad', bub='Todo perdido'), 'Tres años de recuerdos se fueron en un segundo.', 'fail'),
 (bet('cloud', 'think', 'Copia en la nube'), 'Su amiga le explicó: una copia en la nube o en un disco externo lo habría salvado.', 'in'),
 (bet('cloud', 'happy', 'Automática', fx='check', bub='Ahora sí'), 'Beto activó la copia automática. Ahora sus fotos viven en dos lugares.', 'ok'),
 (c_end('¿Tienes copia', 'de tus fotos?'), '¿Y tú? ¿Tienes copia de tus fotos? Sigue @minimocodigo para más consejos.', 'end'),
])
V['t3_permisos'] = T3([
 (bet('phone', 'happy', 'App linterna', bub='¡Linterna gratis!'), 'Beto descargó una app de linterna gratis. Solo servía para alumbrar. O eso creía.', 'in'),
 (bet('user', 'think', 'Pide permisos', fx='notify'), 'La app pidió permiso para ver sus contactos, su ubicación y su micrófono.', 'in'),
 (bet('warn', 'think', bub='¿Para qué?'), '¿Para qué necesita una linterna tus contactos? Beto dijo que sí, sin leer.', 'alarm'),
 (bet('user', 'worry', 'Sus datos', fx='steal'), 'La app empezó a mandar sus datos a empresas que no conocía.', 'buzz'),
 (bet('mail', 'sad', 'Spam', fx='notify'), 'Empezó a recibir mensajes basura y llamadas raras en su número.', 'fail'),
 (bet('shield', 'happy', 'Permisos justos', fx='check', bub='Reviso los permisos'), 'Ahora Beto revisa los permisos. Si no tienen sentido, no instala la app.', 'ok'),
 (c_end('¿Qué permisos', 'diste hoy?'), '¿Y tú? ¿Qué permisos has dado hoy? Sigue @minimocodigo para más consejos.', 'end'),
])
V['t3_negocio'] = T3([
 (bet('laptop', 'happy', 'Su negocio', bub='Mi tienda de ropa'), 'Beto abrió una tienda de ropa y quería que más gente la encontrara.', 'in'),
 (bet('phone', 'think', 'Solo Instagram'), 'Pero solo tenía Instagram. Cuando alguien buscaba su tienda en Google, no aparecía.', 'in'),
 (bet('magnifier', 'sad', 'Google', fx='cross'), 'Muchos clientes buscaban en Google y encontraban solo a la competencia.', 'fail'),
 (bet('globe', 'think', 'Página web', bub='Necesito una web'), 'Entonces hizo una página web con su catálogo, su ubicación y un botón de WhatsApp.', 'in'),
 (bet('phone', 'happy', 'Rápida en celular', fx='check'), 'La hizo ligera para que cargue rápido en el celular, donde compra casi todo el mundo.', 'ok'),
 (bet('coin', 'happy', 'Más clientes', fx='check', bub='¡Llegan clientes!'), 'En unas semanas, más clientes llegaban desde Google directo a su WhatsApp.', 'ok'),
 (c_end('¿Tu negocio', 'ya tiene web?'), '¿Tu negocio ya tiene página web? Sigue @minimocodigo y cuéntame.', 'end'),
])
V['t3_codigo'] = T3([
 (bet('phone', 'happy', 'Código', fx='notify', bub='¿Un código?'), 'Beto recibió un mensaje con un código de seis dígitos. Él no lo había pedido.', 'buzz'),
 (bet('user', 'worry', 'Llamada', fx='notify'), 'Minutos después lo llamaron: soy del banco, necesito el código que te llegó.', 'in'),
 (bet('warn', 'think', bub='Suena oficial'), 'La voz sonaba seria y sabía su nombre. Beto estuvo a punto de decirlo.', 'alarm'),
 (bet('lock', 'shock', 'Es tu llave', fx='steal'), 'Pero se detuvo: ese código servía para entrar a SU cuenta. Era la llave.', 'buzz'),
 (bet('phone', 'calm', 'Colgó', fx='check', bub='Llamo yo al banco'), 'Colgó y llamó al número oficial del banco, que confirmó que era un intento de estafa.', 'ok'),
 (bet('shield', 'happy', 'Nunca lo compartas', fx='check'), 'Regla de oro: ningún banco te pedirá nunca un código de verificación. Nunca lo compartas.', 'ok'),
 (c_end('Nunca des', 'tu código'), 'Guarda esto: tu código es tu llave. Sigue @minimocodigo para más consejos.', 'end'),
])
V['t3_propositos'] = T3([
 (bet('clock', 'happy', '31 de diciembre', bub='¡Fin de año!'), 'Era 31 de diciembre y Beto escribió su lista de propósitos, pero de tecnología.', 'in'),
 (bet('key', 'think', 'Gestor de claves', bub='Una clave por sitio'), 'Uno: usar un gestor de contraseñas y una clave distinta en cada sitio.', 'in'),
 (bet('shield', 'happy', 'Dos pasos', fx='check'), 'Dos: activar la verificación en dos pasos en el correo, el banco y los juegos.', 'ok'),
 (bet('cloud', 'happy', 'Copia automática', fx='check'), 'Tres: tener copia de seguridad automática de sus fotos y archivos.', 'ok'),
 (bet('gear', 'calm', 'Actualizar', fx='check'), 'Cuatro: actualizar su celular y sus apps cuando salga una actualización.', 'ok'),
 (bet('warn', 'think', bub='Pienso antes de dar clic'), 'Y cinco: pensar dos veces antes de tocar un enlace o dar un código.', 'in'),
 (c_end('Feliz', 'año nuevo'), 'Feliz año nuevo. Gracias por seguirme este mes. Sigue @minimocodigo el próximo año.', 'end'),
])
