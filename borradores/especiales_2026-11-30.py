# Videos especiales del 30-nov-2026 (sketch con musica de payaso y dato util).
# La PAES regular fue el 30-nov-2026: armar_especial.py calcula la cuenta regresiva hacia esa fecha,
# asi que esta semana no van "cuenta" (darian dias negativos). Se alternan sketch y dato.
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
H = "#PAES #PAES2027 #PAESMatematica #Matematica #Chile #ProfePi"
PROFE = {"fondo": "aula", "personaje": "profe", "expresion": "feliz", "entrada": "derecha",
         "cartel": "¿Lo sacas en 15 segundos? 🧠", "t_cartel": 0.9, "y_cartel": 700}


def prob(nivel, enunciado, alts, valores, correcta, verif, pasos, cierre):
    return {"nivel": nivel, "enunciado": enunciado, "alternativas": alts, "valores": valores, "correcta": correcta,
            "verificacion": verif,
            "pizarra": {"pasos": [{"lineas": l, "voz": v} for l, v in pasos], "cierre": {"voz": cierre}}}


def sketch(texto, escenas, problema):
    return {"formato": "sketch", "musica": "payaso", "texto_post": texto, "escenas": escenas, "problema": problema}


def dato(texto, cartel, subtitulo, intro, titulo, pasos, remate, cierre):
    return {"formato": "dato", "musica": "rock", "texto_post": texto,
            "pizarra_dato": {"cartel": cartel, "subtitulo": subtitulo, "intro_voz": intro, "titulo": titulo,
                             "pasos": [{"lineas": l, "voz": v} for l, v in pasos], "remate": remate, "cierre": {"voz": cierre}}}


S, D = [], []

# ---------------- SKETCHES
S.append(sketch(f"Benja declaró vacaciones y durmió 14 horas seguidas 😴🛌 ¿Qué fracción del día pasó durmiendo? {H} #Vacaciones #Fracciones",
  [{"fondo": "pieza", "personaje": "benja", "expresion": "feliz", "entrada": "caminando", "voz": "¡Se acabaron las clases! Hoy duermo todo lo que quiera.", "efecto": "boing", "t_efecto": 0.75},
   {"fondo": "pieza", "personaje": "benja", "expresion": "sorpresa", "cartel": "😴 Se acostó a las 2:00<br>Despertó a las 16:00", "efecto": "bocina", "t_cartel": 0.1, "sacudir": True, "dur_min": 2.4},
   {"fondo": "pieza", "personaje": "benja", "expresion": "nervioso", "voz": "¿Por qué está oscureciendo? ¡Si recién desayuné!", "efecto": "trombon"},
   dict(PROFE, voz="Benja, al menos dime qué parte del día te pasaste durmiendo.")],
  prob("M1", "Benja se acuesta a las <b>2:00</b> y despierta a las <b>16:00</b> del mismo día. ¿Qué <b>fracción del día</b> (24 horas) pasó durmiendo?",
       [r"$\dfrac{7}{12}$", r"$\dfrac{7}{50}$", r"$\dfrac{5}{12}$", r"$\dfrac{2}{3}$"], ["7/12", "7/50", "5/12", "2/3"], 0,
       "horas = 16 - 2; respuesta = Rational(horas, 24)",
       [(["Horas durmiendo", r"$16 - 2 = 14 \text{ h}$"], "De las dos a las dieciséis horas hay catorce horas."),
        (["Fracción del día", r"$\dfrac{14}{24} = \dfrac{7}{12}$"], "Catorce de veinticuatro horas, simplificado, son siete doceavos.")],
       "La respuesta es la a: siete doceavos. Más de la mitad del día, Benja.")))

S.append(sketch(f"Amigo secreto con tope de $5.000 🎁 Benja encontró el regalo perfecto… a $6.490 😱 ¿Le alcanza con el 30% de descuento? {H} #AmigoSecreto #Navidad",
  [{"fondo": "pieza", "personaje": "benja", "expresion": "feliz", "entrada": "caminando", "voz": "Me tocó la Coni en el amigo secreto. Tope: cinco mil pesos.", "efecto": "boing", "t_efecto": 0.75},
   {"fondo": "pieza", "personaje": "benja", "expresion": "sorpresa", "cartel": "🎁 Regalo perfecto: $6.490<br>🔥 30% de descuento", "efecto": "redoble", "t_cartel": 0.1, "dur_min": 2.4},
   {"fondo": "pieza", "personaje": "benja", "expresion": "nervioso", "voz": "¿Me alcanza o le regalo un chicle?", "efecto": "tictac"},
   dict(PROFE, voz="Calcula el descuento, Benja. ¿Cuánto vuelto te queda?")],
  prob("M1", "Un regalo cuesta <b>\\$6.490</b> y tiene <b>30% de descuento</b>. Si Benja paga con <b>\\$5.000</b>, ¿cuánto <b>vuelto</b> recibe?",
       [r"\$457", r"\$3.053", r"Le faltan \$1.490", r"\$543"], ["457", "3053", "-1490", "543"], 0,
       "precio = Rational(6490)*Rational(70, 100); respuesta = 5000 - precio",
       [(["Precio con descuento", r"$6.490 \cdot 0{,}7 = 4.543$"], "Con treinta por ciento de descuento se paga el setenta por ciento: cuatro mil quinientos cuarenta y tres."),
        (["Vuelto", r"$5.000 - 4.543 = 457$"], "Cinco mil menos eso: cuatrocientos cincuenta y siete pesos de vuelto.")],
       "La respuesta es la a: cuatrocientos cincuenta y siete pesos. Y alcanza para un chicle de yapa.")))

S.append(sketch(f"Benja: «Esta temporada me la veo en una tarde» 📺🍿 10 capítulos de 48 minutos… ¿Cuántas horas son? {H} #Series #Vacaciones",
  [{"fondo": "pieza", "personaje": "benja", "expresion": "feliz", "entrada": "caminando", "voz": "Salió la nueva temporada. Me la veo enterita esta tarde.", "efecto": "boing", "t_efecto": 0.75},
   {"fondo": "pieza", "personaje": "benja", "expresion": "sorpresa", "cartel": "📺 10 capítulos<br>⏱️ 48 minutos cada uno", "efecto": "bocina", "t_cartel": 0.1, "sacudir": True, "dur_min": 2.4},
   {"fondo": "pieza", "personaje": "benja", "expresion": "llora", "voz": "Esa tarde va a durar hasta mañana.", "efecto": "trombon"},
   dict(PROFE, voz="Pasa los minutos a horas, Benja. ¿Cuánto es en total?")],
  prob("M1", "Una temporada tiene <b>10 capítulos</b> de <b>48 minutos</b> cada uno. ¿Cuántas <b>horas</b> dura en total?",
       ["8 horas", "4,8 horas", "10 horas", "4 horas"], ["8", "24/5", "10", "4"], 0,
       "minutos = 10*48; respuesta = Rational(minutos, 60)",
       [(["Minutos totales", r"$10 \cdot 48 = 480 \text{ min}$"], "Diez capítulos de cuarenta y ocho minutos: cuatrocientos ochenta minutos."),
        (["A horas: dividir por 60", r"$480 \div 60 = 8 \text{ h}$"], "Una hora tiene sesenta minutos, no cien. Cuatrocientos ochenta dividido en sesenta: ocho horas.")],
       "La respuesta es la a: ocho horas. Las horas se dividen por sesenta, no por cien.")))

S.append(sketch(f"Promo 4x3 en la heladería 🍦☀️ Benja invitó a sus amigos. ¿Cuánto sale cada helado en realidad? {H} #Verano #Helados",
  [{"fondo": "aula", "personaje": "benja", "expresion": "feliz", "entrada": "caminando", "voz": "¡Promo cuatro por tres en helados! Yo invito.", "efecto": "boing", "t_efecto": 0.75},
   {"fondo": "aula", "personaje": "benja", "expresion": "sorpresa", "cartel": "🍦 $1.800 cada uno<br>Lleva 4, paga 3", "efecto": "redoble", "t_cartel": 0.1, "dur_min": 2.4},
   {"fondo": "aula", "personaje": "benja", "expresion": "nervioso", "voz": "¿Y cuánto le cobro a cada uno después?", "efecto": "tictac"},
   dict(PROFE, voz="Saca el precio por helado, Benja. ¿Cuánto es?")],
  prob("M1", "Cada helado cuesta <b>\\$1.800</b> y hay promoción <b>4x3</b>: llevas 4 y pagas 3. Si Benja compra 4, ¿cuánto pagó <b>en promedio por helado</b>?",
       [r"\$1.350", r"\$1.200", r"\$1.800", r"\$450"], ["1350", "1200", "1800", "450"], 0,
       "total = 3*1800; respuesta = Rational(total, 4)",
       [(["Lo que paga", r"$3 \cdot 1.800 = 5.400$"], "Paga solo tres helados: cinco mil cuatrocientos pesos."),
        (["Entre los cuatro", r"$5.400 \div 4 = 1.350$"], "Pero se lleva cuatro: cinco mil cuatrocientos dividido en cuatro, mil trescientos cincuenta.")],
       "La respuesta es la a: mil trescientos cincuenta pesos. El total se divide por los que te llevas, no por los que pagas.")))

S.append(sketch(f"Benja empezó a correr en vacaciones 🏃‍♂️💦 Cada día medio kilómetro más. ¿Cuánto corre el día 7? {H} #Verano #Regularidades",
  [{"fondo": "pieza", "personaje": "benja", "expresion": "feliz", "entrada": "caminando", "voz": "Este verano me pongo en forma. Hoy corro dos kilómetros.", "efecto": "boing", "t_efecto": 0.75},
   {"fondo": "pieza", "personaje": "benja", "expresion": "sorpresa", "cartel": "🏃 Día 1: 2 km<br>Cada día: +0,5 km", "efecto": "redoble", "t_cartel": 0.1, "dur_min": 2.4},
   {"fondo": "pieza", "personaje": "benja", "expresion": "llora", "voz": "Llevo tres días y ya no siento las piernas.", "efecto": "trombon", "sacudir": True},
   dict(PROFE, voz="Ánimo, Benja. ¿Cuánto tendrías que correr el día siete?")],
  prob("M1", "Benja corre <b>2 km</b> el primer día y cada día corre <b>0,5 km más</b> que el anterior. ¿Cuántos kilómetros corre el <b>día 7</b>?",
       ["5 km", "5,5 km", "3,5 km", "4,5 km"], ["5", "11/2", "7/2", "9/2"], 0,
       "km = Rational(2)\nfor dia in range(2, 8): km += Rational(1, 2)\nrespuesta = km",
       [(["Aumentos hasta el día 7", r"$7 - 1 = 6 \text{ aumentos}$"], "Del día uno al día siete hay seis aumentos, no siete."),
        (["Sumamos", r"$2 + 6 \cdot 0{,}5 = 5 \text{ km}$"], "Dos kilómetros más seis veces medio kilómetro: cinco kilómetros.")],
       "La respuesta es la a: cinco kilómetros. El primer día no tiene aumento: cuenta bien los saltos.")))

S.append(sketch(f"Benja trabaja de empaque en el súper para comprarse un celular 📱🛒 ¿Cuántos turnos le faltan? {H} #TrabajoDeVerano #Porcentajes",
  [{"fondo": "aula", "personaje": "benja", "expresion": "feliz", "entrada": "caminando", "voz": "Conseguí pega de empaque en el súper. ¡Celular nuevo, allá voy!", "efecto": "boing", "t_efecto": 0.75},
   {"fondo": "aula", "personaje": "benja", "expresion": "sorpresa", "cartel": "📱 Celular: $90.000<br>💰 Ya tiene el 30%", "efecto": "redoble", "t_cartel": 0.1, "dur_min": 2.4},
   {"fondo": "aula", "personaje": "benja", "expresion": "nervioso", "voz": "Saco tres mil quinientos en propinas por turno. ¿Cuántos turnos me faltan?", "efecto": "tictac"},
   dict(PROFE, voz="Primero calcula lo que te falta, Benja. Después divides.")],
  prob("M1", "Un celular cuesta <b>\\$90.000</b> y Benja ya tiene el <b>30%</b>. Si gana <b>\\$3.500</b> por turno, ¿cuál es la <b>menor</b> cantidad de turnos que necesita para juntar lo que le falta?",
       ["18", "26", "8", "17"], ["18", "26", "8", "17"], 0,
       "falta = 90000 - Rational(30, 100)*90000; t = 0\nwhile t*3500 < falta: t += 1\nrespuesta = Integer(t)",
       [(["Lo que le falta", r"$90.000 \cdot 0{,}7 = 63.000$"], "Si ya tiene el treinta por ciento, le falta el setenta: sesenta y tres mil pesos."),
        (["Turnos", r"$63.000 \div 3.500 = 18$"], "Sesenta y tres mil dividido en tres mil quinientos: dieciocho turnos justos.")],
       "La respuesta es la a: dieciocho turnos. Si divides el precio completo, te sobran como ocho turnos de trabajo.")))

S.append(sketch(f"Benja quedó a cargo de comprar la carne para Año Nuevo 🥩🎆 ¿Cuánto le sale? {H} #AñoNuevo #Proporcionalidad",
  [{"fondo": "pieza", "personaje": "benja", "expresion": "feliz", "entrada": "caminando", "voz": "Mi tío me encargó la carne para el asado de Año Nuevo.", "efecto": "boing", "t_efecto": 0.75},
   {"fondo": "pieza", "personaje": "benja", "expresion": "sorpresa", "cartel": "🥩 300 g por persona · 14 personas<br>$9.990 el kilo", "tam": 60, "efecto": "redoble", "t_cartel": 0.1, "dur_min": 2.6},
   {"fondo": "pieza", "personaje": "benja", "expresion": "llora", "voz": "¡Pensé que eran cuatro millones!", "efecto": "trombon", "sacudir": True},
   dict(PROFE, voz="Ojo con los gramos y los kilos, Benja. ¿Cuánto cuesta de verdad?")],
  prob("M1", "Para un asado se calculan <b>300 g</b> de carne por persona y van <b>14 personas</b>. Si el kilo cuesta <b>\\$9.990</b>, ¿cuánto cuesta la carne?",
       [r"\$41.958", r"\$419.580", r"\$39.960", r"\$29.970"], ["41958", "419580", "39960", "29970"], 0,
       "kg = Rational(300*14, 1000); respuesta = kg*9990",
       [(["Carne total", r"$300 \cdot 14 = 4.200 \text{ g} = 4{,}2 \text{ kg}$"], "Trescientos gramos por catorce: cuatro mil doscientos gramos, que son cuatro coma dos kilos."),
        (["Precio", r"$4{,}2 \cdot 9.990 = 41.958$"], "Cuatro coma dos por nueve mil novecientos noventa: cuarenta y un mil novecientos cincuenta y ocho pesos.")],
       "La respuesta es la a: cuarenta y un mil novecientos cincuenta y ocho pesos. Mil gramos son un kilo: no te comas un cero.")))

S.append(sketch(f"La abuela le dio $30.000 de Navidad a Benja y su hermana, en razón 2 : 3 🎄💸 ¿Cuánto le tocó a Benja? {H} #Navidad #Razones",
  [{"fondo": "pieza", "personaje": "benja", "expresion": "feliz", "entrada": "caminando", "voz": "¡La abuela nos regaló treinta mil pesos! Mitad y mitad, ¿cierto?", "efecto": "boing", "t_efecto": 0.75},
   {"fondo": "pieza", "personaje": "benja", "expresion": "sorpresa", "cartel": "🎄 «Repártanlo en razón 2&nbsp;:&nbsp;3»<br>Benja 2 · Hermana 3", "efecto": "bocina", "t_cartel": 0.1, "sacudir": True, "dur_min": 2.4},
   {"fondo": "pieza", "personaje": "benja", "expresion": "llora", "voz": "¿Por qué ella recibe más?", "efecto": "trombon"},
   dict(PROFE, voz="Porque tú rompiste el florero, Benja. ¿Cuánto te tocó?")],
  prob("M1", "Una abuela reparte <b>\\$30.000</b> entre Benja y su hermana en la razón <b>2 : 3</b>, respectivamente. ¿Cuánto recibe <b>Benja</b>?",
       [r"\$12.000", r"\$18.000", r"\$15.000", r"\$10.000"], ["12000", "18000", "15000", "10000"], 0,
       "x = symbols('x'); k = solve(Eq(2*x + 3*x, 30000), x)[0]; respuesta = 2*k",
       [(["Partes totales", r"$2 + 3 = 5$"], "La razón dos es a tres da cinco partes en total."),
        (["Valor de una parte", r"$30.000 \div 5 = 6.000$"], "Cada parte vale treinta mil dividido en cinco: seis mil."),
        (["Benja: 2 partes", r"$2 \cdot 6.000 = 12.000$"], "Benja recibe dos partes: doce mil pesos.")],
       "La respuesta es la a: doce mil pesos. En un reparto proporcional, suma primero las partes.")))

S.append(sketch(f"Benja llegó al paradero a las 8:05… y la micro pasa cada 12 minutos 🚌⏰ ¿Cuánto espera? {H} #Micro #Tiempo",
  [{"fondo": "aula", "personaje": "benja", "expresion": "feliz", "entrada": "caminando", "voz": "Llegué al paradero. La micro pasa altiro, seguro.", "efecto": "boing", "t_efecto": 0.75},
   {"fondo": "aula", "personaje": "benja", "expresion": "sorpresa", "cartel": "🚌 Pasó a las 7:50<br>Pasa cada 12 minutos", "efecto": "redoble", "t_cartel": 0.1, "dur_min": 2.4},
   {"fondo": "aula", "personaje": "benja", "expresion": "nervioso", "voz": "¿Cuánto me queda esperando acá al sol?", "efecto": "tictac"},
   dict(PROFE, voz="Cuenta de doce en doce desde las siete cincuenta, Benja.")],
  prob("M1", "Una micro pasó a las <b>7:50</b> y pasa cada <b>12 minutos</b>. Si Benja llega al paradero a las <b>8:05</b>, ¿cuántos minutos <b>espera</b> la siguiente?",
       ["9", "3", "12", "15"], ["9", "3", "12", "15"], 0,
       "t = 7*60 + 50; llega = 8*60 + 5\nwhile t < llega: t += 12\nrespuesta = Integer(t - llega)",
       [(["Horarios de la micro", r"$7{:}50 \to 8{:}02 \to 8{:}14$"], "Desde las siete cincuenta, de doce en doce: ocho cero dos y ocho catorce."),
        (["Espera", r"$8{:}14 - 8{:}05 = 9 \text{ min}$"], "La de las ocho cero dos ya se fue. Espera hasta las ocho catorce: nueve minutos.")],
       "La respuesta es la a: nueve minutos. Por tres minutos, Benja. Por tres minutos.")))

S.append(sketch(f"Benja tiene 3 poleras, 2 bermudas y 2 pares de zapatillas 👕🩳👟 ¿Cuántas tenidas distintas puede armar? {H} #Combinatoria #Verano",
  [{"fondo": "pieza", "personaje": "benja", "expresion": "nervioso", "entrada": "caminando", "voz": "No tengo nada que ponerme para el paseo.", "efecto": "tictac"},
   {"fondo": "pieza", "personaje": "benja", "expresion": "sorpresa", "cartel": "👕 3 poleras · 🩳 2 bermudas<br>👟 2 pares de zapatillas", "tam": 60, "efecto": "redoble", "t_cartel": 0.1, "dur_min": 2.4},
   {"fondo": "pieza", "personaje": "benja", "expresion": "feliz", "voz": "Bueno… quizás sí tengo algo.", "efecto": "boing", "t_efecto": 0.3},
   dict(PROFE, voz="A ver, Benja: ¿cuántas tenidas distintas puedes armar?")],
  prob("M1", "Benja tiene <b>3 poleras</b>, <b>2 bermudas</b> y <b>2 pares de zapatillas</b>. Si una tenida lleva una prenda de cada tipo, ¿cuántas tenidas <b>distintas</b> puede armar?",
       ["12", "7", "6", "24"], ["12", "7", "6", "24"], 0,
       "import itertools\nrespuesta = Integer(len(list(itertools.product(range(3), range(2), range(2)))))",
       [(["Una elección por tipo", r"$3 \cdot 2 \cdot 2$"], "Elige una polera, una bermuda y unas zapatillas: cada elección se combina con todas las demás."),
        (["Principio multiplicativo", r"$3 \cdot 2 \cdot 2 = 12$"], "Tres por dos por dos: doce tenidas distintas.")],
       "La respuesta es la a: doce tenidas. Las opciones se multiplican, no se suman.")))

# ---------------- DATOS UTILES
D.append(dato(f"💡 Propiedades de potencias en 30 segundos ⚡ Multiplicar, potencia de potencia y exponente cero. Guárdalo 📌 {H} #Potencias #TipsPAES",
  "💡 DATO PAES", "3 reglas de potencias", "Dato PAES: tres reglas de potencias que tienes que dominar.", "Potencias",
  [(["Misma base, se multiplican", r"$a^m \cdot a^n = a^{m+n}$"], "Si multiplicas potencias de igual base, los exponentes se suman. Dos al cubo por dos a la cuarta es dos a la siete."),
   (["Potencia de una potencia", r"$(a^m)^n = a^{m \cdot n}$"], "Si elevas una potencia a otra, los exponentes se multiplican."),
   (["Exponente cero", r"$a^0 = 1 \quad (a \neq 0)$"], "Y cualquier número distinto de cero elevado a cero da uno.")],
  "Sumar · Multiplicar · Uno", "Multiplicar potencias suma exponentes; potencia de potencia los multiplica. Guárdalo."))

D.append(dato(f"💡 La pendiente de una recta con dos puntos, sin enredarte 📈 Guárdalo 📌 {H} #FuncionLineal #TipsPAES",
  "💡 DATO PAES", "Pendiente con dos puntos", "Dato PAES: cómo sacar la pendiente de una recta con dos puntos.", "Pendiente",
  [(["Diferencia de y sobre diferencia de x", r"$m = \dfrac{y_2 - y_1}{x_2 - x_1}$"], "La pendiente es la diferencia de las ye dividida por la diferencia de las equis."),
   (["Ejemplo: (1, 3) y (4, 9)", r"$m = \dfrac{9 - 3}{4 - 1} = 2$"], "Con los puntos uno tres y cuatro nueve: nueve menos tres es seis, cuatro menos uno es tres. Pendiente dos."),
   (["Mismo orden arriba y abajo"], "Ojo: si arriba restas el segundo menos el primero, abajo también.")],
  "Δy sobre Δx", "Diferencia de las ye sobre diferencia de las equis, siempre en el mismo orden."))

D.append(dato(f"💡 Tríos pitagóricos: resuelve triángulos rectángulos sin calcular raíces 📐🤯 Guárdalo 📌 {H} #Pitagoras #Geometria #TipsPAES",
  "💡 TRUCO PAES", "Tríos pitagóricos", "Truco PAES: tríos pitagóricos para no calcular raíces.", "Tríos pitagóricos",
  [(["Los más usados", r"$3,4,5 \quad 5,12,13 \quad 8,15,17$"], "Tres, cuatro, cinco. Cinco, doce, trece. Y ocho, quince, diecisiete. Cumplen Pitágoras con números enteros."),
   (["Sus múltiplos también", r"$6,8,10 \quad 9,12,15$"], "Sus múltiplos también funcionan: seis, ocho, diez, o nueve, doce, quince."),
   (["Ejemplo: catetos 9 y 12", r"$\text{hipotenusa} = 15$"], "Si los catetos miden nueve y doce, es el tres, cuatro, cinco por tres: la hipotenusa mide quince.")],
  "3-4-5 · 5-12-13 · 8-15-17", "Si reconoces el trío, la respuesta sale al tiro."))

D.append(dato(f"💡 Subir 10% y después bajar 10% NO te deja igual 😱 Guárdalo 📌 {H} #Porcentajes #TipsPAES",
  "💡 DATO PAES", "Porcentajes sucesivos", "Dato PAES: subir diez por ciento y después bajar diez por ciento no te deja igual.", "Sucesivos",
  [(["Subir 10%: por 1,1", r"$100 \cdot 1{,}1 = 110$"], "Subir un diez por ciento es multiplicar por uno coma uno. Cien pasa a ciento diez."),
   (["Bajar 10%: por 0,9", r"$110 \cdot 0{,}9 = 99$"], "Bajar un diez por ciento es multiplicar por cero coma nueve. Ciento diez pasa a noventa y nueve."),
   (["Se multiplican los factores", r"$1{,}1 \cdot 0{,}9 = 0{,}99$"], "En total se multiplicó por cero coma nueve nueve: bajó un uno por ciento.")],
  "Los % se multiplican", "Los porcentajes sucesivos se multiplican, no se suman ni se restan."))

D.append(dato(f"💡 Fracciones, decimales y porcentajes que tienes que saber de memoria 🧠 Guárdalo 📌 {H} #Fracciones #TipsPAES",
  "💡 DATO PAES", "Equivalencias clave", "Dato PAES: equivalencias que te ahorran tiempo en la prueba.", "Equivalencias",
  [(["Un cuarto", r"$\dfrac{1}{4} = 0{,}25 = 25\%$"], "Un cuarto es cero coma veinticinco, o sea, veinticinco por ciento."),
   (["Un quinto", r"$\dfrac{1}{5} = 0{,}2 = 20\%$"], "Un quinto es cero coma dos: veinte por ciento."),
   (["Un octavo", r"$\dfrac{1}{8} = 0{,}125 = 12{,}5\%$"], "Y un octavo es cero coma uno dos cinco: doce coma cinco por ciento.")],
  "¡Apréndelas! 📌", "Con estas equivalencias, muchos porcentajes salen de cabeza."))

D.append(dato(f"💡 La mediana: el error que todos cometen es no ordenar los datos 📊 Guárdalo 📌 {H} #Estadistica #TipsPAES",
  "💡 DATO PAES", "Cómo sacar la mediana", "Dato PAES: cómo sacar la mediana sin caer en la trampa.", "Mediana",
  [(["Primero, ordena", r"$7, 2, 9, 4 \to 2, 4, 7, 9$"], "Lo primero es ordenar los datos de menor a mayor. Si no, la mediana sale mal."),
   (["Si son impares: el del medio", r"$2, 4, 7 \to 4$"], "Si la cantidad de datos es impar, la mediana es el dato del centro."),
   (["Si son pares: promedio de los dos centrales", r"$\dfrac{4 + 7}{2} = 5{,}5$"], "Si es par, promedias los dos del centro. Cuatro más siete, dividido en dos: cinco coma cinco.")],
  "Ordena primero", "Ordena primero, y después busca el centro."))

D.append(dato(f"💡 ¿Cuánto suman los ángulos interiores de un polígono? Una fórmula para todos 🔷 Guárdalo 📌 {H} #Geometria #TipsPAES",
  "💡 DATO PAES", "Ángulos de un polígono", "Dato PAES: la suma de los ángulos interiores de cualquier polígono.", "Ángulos interiores",
  [(["Fórmula", r"$S = (n - 2) \cdot 180^\circ$"], "Si el polígono tiene ene lados, la suma de sus ángulos interiores es ene menos dos, por ciento ochenta grados."),
   (["Hexágono: n = 6", r"$(6 - 2) \cdot 180^\circ = 720^\circ$"], "En un hexágono: seis menos dos es cuatro, por ciento ochenta, setecientos veinte grados."),
   (["Si es regular, divide por n", r"$720^\circ \div 6 = 120^\circ$"], "Si es regular, cada ángulo mide setecientos veinte dividido en seis: ciento veinte grados.")],
  "(n − 2) · 180°", "Se puede dividir en ene menos dos triángulos: de ahí sale la fórmula."))

D.append(dato(f"💡 Racionalizar en 20 segundos: sacar la raíz del denominador ✨ Guárdalo 📌 {H} #Raices #TipsPAES",
  "💡 DATO PAES", "Racionalizar", "Dato PAES: cómo racionalizar, o sea, sacar la raíz del denominador.", "Racionalizar",
  [(["Amplifica por la misma raíz", r"$\dfrac{1}{\sqrt{2}} \cdot \dfrac{\sqrt{2}}{\sqrt{2}}$"], "Multiplica arriba y abajo por la misma raíz que está en el denominador."),
   (["Abajo queda un entero", r"$= \dfrac{\sqrt{2}}{2}$"], "Raíz de dos por raíz de dos es dos. Queda raíz de dos sobre dos."),
   (["Otro ejemplo", r"$\dfrac{6}{\sqrt{3}} = \dfrac{6\sqrt{3}}{3} = 2\sqrt{3}$"], "Seis sobre raíz de tres es seis raíz de tres sobre tres: dos raíz de tres.")],
  "Amplifica por la raíz", "Si una alternativa tiene la raíz abajo y otra arriba, pueden ser la misma. Racionaliza y compara."))

D.append(dato(f"💡 Probabilidad del complemento: a veces es más fácil calcular lo contrario 🎲 Guárdalo 📌 {H} #Probabilidad #TipsPAES",
  "💡 TRUCO PAES", "El complemento", "Truco PAES: cuando es más fácil calcular lo contrario.", "Complemento",
  [(["Lo que no ocurre", r"$P(\text{no } A) = 1 - P(A)$"], "La probabilidad de que algo no ocurra es uno menos la probabilidad de que ocurra."),
   (["Ejemplo: 2 monedas", r"$P(\text{ninguna cara}) = \dfrac{1}{4}$"], "Al lanzar dos monedas, la probabilidad de no sacar ninguna cara es un cuarto."),
   (["Al menos una cara", r"$1 - \dfrac{1}{4} = \dfrac{3}{4}$"], "Entonces, sacar al menos una cara es uno menos un cuarto: tres cuartos.")],
  "«Al menos uno» → 1 − P", "Cuando leas «al menos uno», piensa en el complemento."))

E = []
for i in range(max(len(S), len(D))):
    if i < len(S): E.append(S[i])
    if i < len(D): E.append(D[i])
for k, e in enumerate(E, 1):
    e["tipo"] = "especial"; e["uid"] = f"s1130-{k:02d}"
json.dump(E, open(os.path.join(AQUI, "especiales_2026-11-30.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(E), "especiales")
