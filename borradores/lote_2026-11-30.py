# Lote 30-nov-2026: problemas normales (4 alternativas, con guion de voz).
import json, os, random, re

AQUI = os.path.dirname(os.path.abspath(__file__))
N, A, G, E = "Números", "Álgebra y funciones", "Geometría", "Probabilidad y estadística"
LET = "ABCD"; VOZ_LET = {"A": "a", "B": "be", "C": "ce", "D": "de"}


def P(nivel, eje, tema, gancho, enunciado, alts, valores, correcta, pasos, trampa, clave, verif, pz_pasos, resp_voz, clave_voz):
    return dict(nivel=nivel, eje=eje, tema=tema, gancho=gancho, enunciado=enunciado, alternativas=alts, valores=valores,
                correcta=correcta, pasos=pasos, trampa=trampa, clave=clave, verificacion=verif,
                _pz=pz_pasos, _resp=resp_voz, _clave_voz=clave_voz)


L = []
# ======================= M1 · NÚMEROS
# ---- M1 Números y Álgebra
L.append(P("M1", N, "Estimación de raíces: lado de un patio", "¿Entre qué números está? 📏",
  r"Un patio cuadrado tiene <b>70 m²</b> de área. ¿Entre qué números enteros consecutivos está la medida de su <b>lado</b>, en metros?",
  ["Entre 8 y 9", "Entre 35 y 36", "Entre 7 y 8", "Entre 9 y 10"], ["8", "35", "7", "9"], 0,
  [r"El lado es $$\sqrt{70}$$", r"Se buscan los cuadrados perfectos vecinos: $$8^2 = 64 < 70 < 81 = 9^2$$ Por lo tanto, $$8 < \sqrt{70} < 9$$"],
  r"Dividir el área por 2, como si la raíz fuera la mitad (B), o guiarse por el primer dígito de 70 (C).",
  r"Para ubicar $\sqrt{n}$, busca los <b>cuadrados perfectos</b> que encierran a $n$.",
  "respuesta = floor(sqrt(70))",
  [(["El lado es la raíz", r"$\ell = \sqrt{70}$"], "Si el área es setenta, el lado es raíz de setenta."),
   (["Cuadrados vecinos", r"$64 < 70 < 81$"], "Ocho al cuadrado es sesenta y cuatro, y nueve al cuadrado es ochenta y uno. Setenta queda entremedio.")],
  "entre ocho y nueve", "Para estimar una raíz, busca los cuadrados perfectos más cercanos. Sacar la mitad no tiene nada que ver con la raíz."))

L.append(P("M1", N, "Rapidez constante: trote en el parque", "Ritmo de trote 🏃",
  r"Catalina trota a ritmo constante y recorre <b>3 km en 18 minutos</b>. A ese mismo ritmo, ¿cuánto demora en recorrer <b>5 km</b>?",
  ["30 minutos", "20 minutos", r"10,8 minutos", "23 minutos"], ["30", "20", "54/5", "23"], 0,
  [r"Minutos por kilómetro: $$18 : 3 = 6$$", r"Para 5 km: $$6 \cdot 5 = 30 \text{ minutos}$$"],
  r"Sumar los 2 km de diferencia a los minutos (B), o invertir la proporción, $\dfrac{18 \cdot 3}{5}$ (C).",
  r"A ritmo constante, tiempo y distancia son <b>directamente proporcionales</b>: calcula el tiempo por unidad.",
  "x = symbols('x'); respuesta = solve(Eq(Rational(18, 3), x/5), x)[0]",
  [(["Por kilómetro", r"$18 : 3 = 6 \text{ min}$"], "Dieciocho minutos en tres kilómetros son seis minutos por kilómetro."),
   (["Para cinco kilómetros", r"$6 \cdot 5 = 30 \text{ min}$"], "Seis por cinco: treinta minutos.")],
  "treinta minutos", "Más distancia al mismo ritmo significa más tiempo en la misma proporción. Si te sale menos de dieciocho minutos, armaste la proporción al revés."))

L.append(P("M1", N, "Total a partir de un porcentaje: encuesta del liceo", "¿Cuántos respondieron? 📋",
  r"En una encuesta del liceo, <b>84 estudiantes</b> dijeron que llegan en bicicleta, y ellos corresponden al <b>35%</b> de los encuestados. ¿Cuántos estudiantes respondieron la encuesta?",
  ["240", r"29,4", "119", "294"], ["240", "147/5", "119", "294"], 0,
  [r"Si $x$ es el total: $$0{,}35 \cdot x = 84$$", r"Despejando: $$x = \frac{84}{0{,}35} = 240$$"],
  r"Calcular el 35% de 84 (B), o sumar 84 y 35 (C).",
  r"Si conoces la <b>parte</b> y el porcentaje, el total es $\text{parte} : \dfrac{p}{100}$.",
  "x = symbols('x'); respuesta = solve(Eq(Rational(35, 100)*x, 84), x)[0]",
  [(["La parte es el 35%", r"$0{,}35 \cdot x = 84$"], "Ochenta y cuatro estudiantes son el treinta y cinco por ciento del total."),
   (["Despejamos", r"$x = 84 : 0{,}35 = 240$"], "Ochenta y cuatro dividido en cero coma treinta y cinco da doscientos cuarenta.")],
  "doscientos cuarenta", "Aquí ochenta y cuatro ya es el porcentaje. Para volver al total se divide, no se multiplica."))

L.append(P("M1", N, "Jerarquía de operaciones", "¿Qué se hace primero? 🧮",
  r"¿Cuál es el valor de $$18 - 6 : 3 \cdot 2 + 4$$?",
  ["18", "12", "21", "6"], ["18", "12", "21", "6"], 0,
  [r"Primero división y multiplicación, de izquierda a derecha: $$6 : 3 \cdot 2 = 2 \cdot 2 = 4$$", r"Luego sumas y restas: $$18 - 4 + 4 = 18$$"],
  r"Operar todo de izquierda a derecha sin jerarquía (B), o multiplicar $3 \cdot 2$ antes de dividir (C).",
  r"Orden: paréntesis, potencias, <b>multiplicación y división</b> (de izquierda a derecha) y al final sumas y restas.",
  "respuesta = 18 - Rational(6, 3)*2 + 4",
  [(["Primero dividir y multiplicar", r"$6 : 3 \cdot 2 = 4$"], "Primero la división y la multiplicación, de izquierda a derecha: seis dividido en tres es dos, por dos, cuatro."),
   (["Después sumar y restar", r"$18 - 4 + 4 = 18$"], "Ahora dieciocho menos cuatro más cuatro: dieciocho.")],
  "dieciocho", "Multiplicación y división van antes que sumas y restas, y entre ellas se avanza de izquierda a derecha."))

L.append(P("M1", N, "Producto de raíces: área de un rectángulo", "Raíces que se multiplican ✖️",
  r"Un rectángulo mide $\sqrt{12}$ cm de largo y $\sqrt{3}$ cm de ancho. ¿Cuál es su <b>área</b>?",
  [r"6 cm²", r"$\sqrt{15}$ cm²", r"36 cm²", r"$2\sqrt{3}$ cm²"], ["6", "sqrt(15)", "36", "2*sqrt(3)"], 0,
  [r"Raíces del mismo índice se multiplican por dentro: $$\sqrt{12} \cdot \sqrt{3} = \sqrt{36}$$", r"Y $$\sqrt{36} = 6$$"],
  r"Sumar los números de adentro, $\sqrt{12 + 3}$ (B), u olvidar sacar la raíz al final (C).",
  r"$\sqrt{a} \cdot \sqrt{b} = \sqrt{a \cdot b}$, pero $\sqrt{a} + \sqrt{b} \ne \sqrt{a + b}$.",
  "respuesta = sqrt(12)*sqrt(3)",
  [(["Multiplicamos por dentro", r"$\sqrt{12} \cdot \sqrt{3} = \sqrt{36}$"], "El área es largo por ancho. Raíz de doce por raíz de tres es raíz de treinta y seis."),
   (["Sacamos la raíz", r"$\sqrt{36} = 6$"], "Y raíz de treinta y seis es seis.")],
  "seis centímetros cuadrados", "Las raíces del mismo índice se multiplican por dentro. Con la suma no pasa lo mismo."))

L.append(P("M1", N, "Oferta 3x2 como porcentaje de descuento", "¿3x2 o descuento? 🛒",
  r"En una farmacia, un protector solar cuesta <b>\$12.000</b> y está en oferta <b>«lleve 3 y pague 2»</b>. ¿A qué porcentaje de descuento sobre el total de los 3 equivale la oferta?",
  [r"≈ 33,3%", "50%", r"≈ 66,7%", "25%"], ["100/3", "50", "200/3", "25"], 0,
  [r"Sin oferta, 3 cuestan $$3 \cdot 12.000 = 36.000$$ y se pagan $$24.000$$", r"Se ahorran 12.000: $$\frac{12.000}{36.000} = \frac{1}{3} \approx 33{,}3\%$$"],
  r"Pensar que «uno gratis de dos» es 50% (B), o dar el porcentaje que <b>sí</b> se paga (C).",
  r"Descuento porcentual: $\dfrac{\text{ahorro}}{\text{precio original}} \cdot 100$.",
  "precio = 12000; respuesta = Rational(3*precio - 2*precio, 3*precio)*100",
  [(["Lo que ahorras", r"$36.000 - 24.000 = 12.000$"], "Tres protectores cuestan treinta y seis mil, y pagas veinticuatro mil. Ahorras doce mil."),
   (["Sobre el total", r"$\dfrac{12.000}{36.000} \approx 33{,}3\%$"], "Doce mil sobre treinta y seis mil es un tercio: más o menos treinta y tres por ciento.")],
  "treinta y tres coma tres por ciento", "Un tres por dos regala uno de cada tres productos, no la mitad. Por eso equivale a un tercio de descuento."))

L.append(P("M1", N, "División de decimales: botellas de agua", "Llenando botellas 💧",
  r"Una familia reparte <b>12 litros</b> de agua de un bidón en botellas de <b>1,5 litros</b>. ¿Cuántas botellas llena completamente?",
  ["8", "18", "80", r"10,5"], ["8", "18", "80", "21/2"], 0,
  [r"Se divide el total por la capacidad: $$12 : 1{,}5$$", r"Amplificando por 10: $$120 : 15 = 8$$"],
  r"Multiplicar en vez de dividir (B), correr mal la coma (C) o restar $12 - 1{,}5$ (D).",
  r"Para dividir por un decimal, amplifica ambos números por 10, 100… hasta que el divisor sea entero.",
  "respuesta = Integer(12) / Rational(3, 2)",
  [(["Dividimos", r"$12 : 1{,}5$"], "Hay que ver cuántas veces cabe uno coma cinco en doce."),
   (["Sin la coma", r"$120 : 15 = 8$"], "Multiplicamos ambos por diez: ciento veinte dividido en quince da ocho.")],
  "ocho botellas", "Para dividir por un decimal, amplifica los dos números por diez y la coma desaparece."))

L.append(P("M1", N, "Comparación de potencias", "¿Cuál es más grande? 🤔",
  r"Sin usar calculadora, ¿cuál de las siguientes afirmaciones es <b>verdadera</b>?",
  [r"$2^{30} < 3^{20}$", r"$2^{30} > 3^{20}$", r"$2^{30} = 3^{20}$", "No se pueden comparar sin calcularlas"], ["1", "2", "3", "4"], 0,
  [r"Se escriben con el mismo exponente: $$2^{30} = (2^3)^{10} = 8^{10}$$ $$3^{20} = (3^2)^{10} = 9^{10}$$", r"Como $8 < 9$: $$8^{10} < 9^{10}$$"],
  r"Creer que gana el exponente mayor (B), o pensar que hay que calcularlas (D).",
  r"Para comparar potencias, iguala las <b>bases</b> o los <b>exponentes</b> usando $(a^m)^n = a^{m \cdot n}$.",
  "respuesta = Integer(1) if 2**30 < 3**20 else (Integer(2) if 2**30 > 3**20 else Integer(3))",
  [(["Mismo exponente", r"$2^{30} = 8^{10}$", r"$3^{20} = 9^{10}$"], "Dos elevado a treinta es ocho elevado a diez, y tres elevado a veinte es nueve elevado a diez."),
   (["Comparamos bases", r"$8^{10} < 9^{10}$"], "Con el mismo exponente, gana la base mayor. Nueve es mayor que ocho.")],
  "dos elevado a treinta es menor que tres elevado a veinte", "El exponente más grande no siempre gana. Iguala los exponentes y compara las bases."))

L.append(P("M1", N, "Horas decimales a horas y minutos", "¿Cuánto dura el viaje? 🚌",
  r"Un viaje en bus de Santiago a La Serena dura <b>6,4 horas</b>. ¿Cuánto es eso en horas y minutos?",
  ["6 h 24 min", "6 h 40 min", "6 h 4 min", "6 h 30 min"], ["384", "400", "364", "390"], 0,
  [r"La parte decimal son horas, no minutos: $$0{,}4 \text{ h} = 0{,}4 \cdot 60 = 24 \text{ min}$$", r"Total: $$6 \text{ h } 24 \text{ min}$$"],
  r"Leer el 0,4 como 40 minutos (B) o como 4 minutos (C).",
  r"Una hora tiene <b>60 minutos</b>, no 100: multiplica la parte decimal por 60.",
  "respuesta = Rational(64, 10)*60",
  [(["La parte decimal", r"$0{,}4 \cdot 60 = 24$"], "Seis horas y cero coma cuatro de hora. Cero coma cuatro por sesenta minutos son veinticuatro minutos."),
   (["Juntamos", r"$6 \text{ h } 24 \text{ min}$"], "El viaje dura seis horas y veinticuatro minutos.")],
  "seis horas y veinticuatro minutos", "Las horas no son decimales normales: una hora tiene sesenta minutos. Cero coma cuatro horas no son cuarenta minutos."))

L.append(P("M1", N, "Diferencia de alturas con números enteros", "Del fondo del mar al cielo 🐋",
  r"Una ballena se sumerge a <b>1.250 m bajo</b> el nivel del mar y, en ese momento, un cóndor vuela a <b>3.400 m sobre</b> el nivel del mar. ¿Cuál es la <b>diferencia de altura</b> entre ambos?",
  ["4.650 m", "2.150 m", "−4.650 m", "3.400 m"], ["4650", "2150", "-4650", "3400"], 0,
  [r"Alturas con signo: $$+3.400 \text{ y } -1.250$$", r"Diferencia: $$3.400 - (-1.250) = 3.400 + 1.250 = 4.650$$"],
  r"Restar los valores sin considerar el signo (B), o restar en el orden inverso y dar una distancia negativa (C).",
  r"Restar un negativo es <b>sumar</b>: $a - (-b) = a + b$.",
  "condor, ballena = 3400, -1250; respuesta = abs(condor - ballena)",
  [(["Con signo", r"$3.400 \ \text{y}\ -1.250$"], "El cóndor está en más tres mil cuatrocientos, y la ballena en menos mil doscientos cincuenta."),
   (["Restamos", r"$3.400 - (-1.250) = 4.650$"], "Restar un negativo es sumar: tres mil cuatrocientos más mil doscientos cincuenta, cuatro mil seiscientos cincuenta.")],
  "cuatro mil seiscientos cincuenta metros", "Cuando uno está bajo cero y el otro sobre cero, las distancias se suman. Restar un negativo es sumar."))

# ======================= M1 · ÁLGEBRA Y FUNCIONES
L.append(P("M1", A, "Valorización de expresiones con negativos", "Ojo con los signos ➖",
  r"Si $a = -2$ y $b = 3$, ¿cuál es el valor de $$a^2 - 2ab + b$$?",
  ["19", "11", "−5", "−13"], ["19", "11", "-5", "-13"], 0,
  [r"Se reemplaza con paréntesis: $$(-2)^2 - 2(-2)(3) + 3$$", r"Se calcula: $$4 + 12 + 3 = 19$$"],
  r"Calcular $(-2)^2$ como $-4$ (B), o equivocarse con el signo de $-2ab$ (C).",
  r"Al reemplazar un número negativo, ponlo <b>siempre entre paréntesis</b>.",
  "a, b = -2, 3; respuesta = Integer(a**2 - 2*a*b + b)",
  [(["Con paréntesis", r"$(-2)^2 - 2(-2)(3) + 3$"], "Reemplazamos a por menos dos, siempre entre paréntesis."),
   (["Calculamos", r"$4 + 12 + 3 = 19$"], "Menos dos al cuadrado es cuatro. Menos dos por menos dos por tres es más doce. Más tres: diecinueve.")],
  "diecinueve", "Con negativos, el paréntesis te salva: menos dos al cuadrado es cuatro, no menos cuatro."))

L.append(P("M1", A, "Función afín: Celsius a Fahrenheit", "Frío en Calama 🥶",
  r"La temperatura en grados Fahrenheit se obtiene con $F = 1{,}8\,C + 32$. Si en Calama la mínima fue de $-5\ ^\circ\text{C}$, ¿a cuántos grados Fahrenheit corresponde?",
  [r"23 °F", r"41 °F", r"−41 °F", r"48,6 °F"], ["23", "41", "-41", "243/5"], 0,
  [r"Se reemplaza $C = -5$: $$1{,}8 \cdot (-5) = -9$$", r"Se suma 32: $$-9 + 32 = 23$$"],
  r"Olvidar el signo negativo (B), o sumar antes de multiplicar, $1{,}8 \cdot (-5 + 32)$ (D).",
  r"En una función afín $f(x) = mx + n$, primero se multiplica por $m$ y después se suma $n$.",
  "C = -5; respuesta = Rational(18, 10)*C + 32",
  [(["Multiplicamos", r"$1{,}8 \cdot (-5) = -9$"], "Uno coma ocho por menos cinco es menos nueve."),
   (["Sumamos treinta y dos", r"$-9 + 32 = 23$"], "Menos nueve más treinta y dos: veintitrés grados Fahrenheit.")],
  "veintitrés grados Fahrenheit", "Respeta el orden: primero multiplica, después suma. Y no pierdas el signo menos en el camino."))

L.append(P("M1", A, "Soluciones enteras de una inecuación doble", "¿Cuántos enteros caben? 🔢",
  r"¿Cuántos números <b>enteros</b> cumplen la inecuación $$-3 < 2x + 1 \le 7$$?",
  ["5", "6", "4", "10"], ["5", "6", "4", "10"], 0,
  [r"Se resta 1 y se divide por 2 en las tres partes: $$-4 < 2x \le 6 \ \Rightarrow\ -2 < x \le 3$$", r"Enteros: $$-1,\ 0,\ 1,\ 2,\ 3$$ son 5."],
  r"Incluir el $-2$, aunque la desigualdad es estricta (B), o dejar fuera el 3 (C).",
  r"Fíjate si cada extremo lleva $<$ (no se incluye) o $\le$ (sí se incluye).",
  "respuesta = Integer(len([x for x in range(-100, 100) if -3 < 2*x + 1 <= 7]))",
  [(["Despejamos x", r"$-2 < x \le 3$"], "Restamos uno y dividimos por dos en las tres partes: x es mayor que menos dos y menor o igual que tres."),
   (["Contamos", r"$-1,\ 0,\ 1,\ 2,\ 3$"], "El menos dos no entra, pero el tres sí. Son menos uno, cero, uno, dos y tres.")],
  "cinco", "Mira bien los extremos: el menor estricto deja fuera el número, el menor o igual lo incluye."))

L.append(P("M1", A, "Sistema 2x2: concurso de trivia", "Trivia del curso 🎤",
  r"En un concurso de trivia, cada respuesta correcta suma <b>5 puntos</b> y cada incorrecta resta <b>2 puntos</b>. Sofía respondió <b>20 preguntas</b> y obtuvo <b>58 puntos</b>. ¿Cuántas respondió correctamente?",
  ["14", "6", r"11,6", "10"], ["14", "6", "58/5", "10"], 0,
  [r"Si $c$ son las correctas, las incorrectas son $20 - c$: $$5c - 2(20 - c) = 58$$", r"$$7c - 40 = 58 \ \Rightarrow\ c = 14$$"],
  r"Dar el número de incorrectas (B), o dividir 58 por 5 ignorando el descuento (C).",
  r"Con dos incógnitas que suman un total, escribe una en función de la otra: $x$ y $\text{total} - x$.",
  "c, i = symbols('c i'); respuesta = solve([Eq(c + i, 20), Eq(5*c - 2*i, 58)], [c, i])[c]",
  [(["Planteamos", r"$5c - 2(20 - c) = 58$"], "Si c son las correctas, las incorrectas son veinte menos c."),
   (["Resolvemos", r"$7c = 98 \Rightarrow c = 14$"], "Queda siete c menos cuarenta igual a cincuenta y ocho. Siete c es noventa y ocho, y c es catorce.")],
  "catorce", "Cuando el total de preguntas es fijo, una incógnita basta. Y ojo: menos dos por menos c da más dos c."))

L.append(P("M1", A, "Factorización por factor común", "Saca el factor común 🧲",
  r"¿Cuál de las siguientes expresiones es la factorización de $$6x^2 - 9x$$?",
  [r"$3x(2x - 3)$", r"$3x(2x - 9)$", r"$3x(2x + 3)$", r"$6x(x - 9)$"], ["3*x*(2*x - 3)", "3*x*(2*x - 9)", "3*x*(2*x + 3)", "6*x*(x - 9)"], 0,
  [r"El mayor factor común de $6x^2$ y $9x$ es $$3x$$", r"Se divide cada término por $3x$: $$6x^2 : 3x = 2x \qquad 9x : 3x = 3$$ $$3x(2x - 3)$$"],
  r"Sacar el factor común solo del primer término (B), o cambiar el signo (C).",
  r"Para comprobar una factorización, <b>multiplica</b> de vuelta y debe darte la expresión original.",
  "x = symbols('x'); respuesta = factor(6*x**2 - 9*x)",
  [(["Factor común", r"$3x$"], "El factor común de seis x al cuadrado y nueve x es tres x."),
   (["Dividimos cada término", r"$3x(2x - 3)$"], "Seis x al cuadrado dividido en tres x es dos x. Nueve x dividido en tres x es tres. Queda tres x por dos x menos tres.")],
  "tres x por dos x menos tres", "El factor común se divide en todos los términos, no solo en el primero. Multiplica de vuelta para comprobar."))

L.append(P("M1", A, "Evaluación de una función cuadrática", "Evalúa con cuidado ✏️",
  r"Si $f(x) = 2x^2 - 3x + 1$, ¿cuál es el valor de $f(-2)$?",
  ["15", "23", "−1", "3"], ["15", "23", "-1", "3"], 0,
  [r"Se reemplaza con paréntesis: $$f(-2) = 2(-2)^2 - 3(-2) + 1$$", r"$$= 2 \cdot 4 + 6 + 1 = 15$$"],
  r"Elevar $2 \cdot (-2)$ al cuadrado (B), calcular $(-2)^2$ como $-4$ (C) o perder el signo de $-3x$ (D).",
  r"En $2x^2$ solo la $x$ va al cuadrado: primero la potencia, después la multiplicación.",
  "x = symbols('x'); f = 2*x**2 - 3*x + 1; respuesta = f.subs(x, -2)",
  [(["Reemplazamos", r"$2(-2)^2 - 3(-2) + 1$"], "Reemplazamos x por menos dos, entre paréntesis."),
   (["Calculamos", r"$8 + 6 + 1 = 15$"], "Menos dos al cuadrado es cuatro, por dos, ocho. Menos tres por menos dos es más seis. Más uno: quince.")],
  "quince", "Primero la potencia y después la multiplicación. En dos x al cuadrado, solo la x va al cuadrado."))

L.append(P("M1", A, "Ecuación cuadrática: no dividir por x", "No pierdas una solución ⚠️",
  r"¿Cuáles son <b>todas</b> las soluciones de la ecuación $$x^2 = 5x$$?",
  [r"$x = 0$ y $x = 5$", r"Solo $x = 5$", r"$x = -5$ y $x = 5$", r"Solo $x = 0$"], ["FiniteSet(0, 5)", "FiniteSet(5)", "FiniteSet(-5, 5)", "FiniteSet(0)"], 0,
  [r"Se iguala a cero: $$x^2 - 5x = 0$$", r"Se factoriza: $$x(x - 5) = 0 \ \Rightarrow\ x = 0 \text{ o } x = 5$$"],
  r"Dividir ambos lados por $x$ y perder la solución $x = 0$ (B), o creer que hay un $\pm$ como en $x^2 = 25$ (C).",
  r"Nunca dividas por la incógnita: <b>iguala a cero y factoriza</b>.",
  "x = symbols('x'); respuesta = FiniteSet(*solve(Eq(x**2, 5*x), x))",
  [(["Igualamos a cero", r"$x^2 - 5x = 0$"], "Pasamos todo a un lado: x al cuadrado menos cinco x igual cero."),
   (["Factorizamos", r"$x(x - 5) = 0$"], "Factor común x. Un producto es cero si uno de los factores es cero: x igual cero o x igual cinco.")],
  "x igual cero y x igual cinco", "Si divides por x, se te escapa la solución cero. Iguala a cero y factoriza."))

L.append(P("M1", A, "Comparación de funciones afines: planes de gimnasio", "¿Qué gimnasio conviene? 🏋️",
  r"El gimnasio A cobra <b>\$30.000</b> de matrícula y <b>\$18.000</b> mensuales. El gimnasio B no cobra matrícula y cuesta <b>\$23.000</b> mensuales. ¿Desde cuántos meses completos el gimnasio A resulta <b>más barato</b>?",
  ["7", "6", "2", "5"], ["7", "6", "2", "5"], 0,
  [r"Costos en $m$ meses: $$A = 30.000 + 18.000m \qquad B = 23.000m$$", r"A es más barato si $$30.000 + 18.000m < 23.000m \ \Rightarrow\ m > 6$$ El primer entero es 7."],
  r"Quedarse con el empate en 6 meses (B), o dividir la matrícula por la mensualidad, $30.000 : 18.000$ (C).",
  r"Para comparar dos planes, plantea la <b>inecuación</b> y revisa si el empate cuenta o no.",
  "m = 1\nwhile not (30000 + 18000*m < 23000*m): m += 1\nrespuesta = Integer(m)",
  [(["Planteamos", r"$30.000 + 18.000m < 23.000m$"], "El gimnasio A cuesta treinta mil más dieciocho mil por mes. El B, veintitrés mil por mes."),
   (["Resolvemos", r"$30.000 < 5.000m \Rightarrow m > 6$"], "Treinta mil es menor que cinco mil m, o sea, m mayor que seis. En el mes seis empatan.")],
  "siete meses", "En el mes seis los dos cuestan lo mismo. Para que A sea más barato, tienes que pasar el empate."))

L.append(P("M1", A, "Punto que pertenece a una recta", "¿Dónde está el punto? 📍",
  r"El punto $(k,\ 7)$ pertenece a la recta de ecuación $$y = 3x - 5$$ ¿Cuál es el valor de $k$?",
  ["4", "16", r"$\dfrac{2}{3}$", "12"], ["4", "16", "2/3", "12"], 0,
  [r"La primera coordenada es $x$ y la segunda es $y$: $$7 = 3k - 5$$", r"$$3k = 12 \ \Rightarrow\ k = 4$$"],
  r"Reemplazar el 7 en la $x$, $3 \cdot 7 - 5$ (B), o restar 5 en vez de sumarlo (C).",
  r"Un punto pertenece a una recta si sus coordenadas <b>cumplen la ecuación</b>: $(x, y)$, siempre en ese orden.",
  "k = symbols('k'); respuesta = solve(Eq(7, 3*k - 5), k)[0]",
  [(["Reemplazamos", r"$7 = 3k - 5$"], "En el punto, k es la x y siete es la y. Reemplazamos: siete igual tres k menos cinco."),
   (["Despejamos", r"$3k = 12 \Rightarrow k = 4$"], "Sumamos cinco: tres k igual doce. Entonces k es cuatro.")],
  "cuatro", "En un par ordenado, primero va la x y después la y. Si reemplazas el siete en la x, te sale dieciséis, que es una trampa."))

L.append(P("M1", A, "Ecuación lineal: arriendo de bicicleta", "Pedaleando por la ciudad 🚲",
  r"Arrendar una bicicleta pública cuesta <b>\$500</b> por desbloquearla más <b>\$120</b> por minuto. Si Tomás pagó <b>\$3.620</b>, ¿cuántos minutos la usó?",
  ["26", r"≈ 30,2", "31", r"≈ 34,3"], ["26", "181/6", "31", "103/3"], 0,
  [r"Si $m$ son los minutos: $$500 + 120m = 3.620$$", r"$$120m = 3.120 \ \Rightarrow\ m = 26$$"],
  r"Dividir el total por 120 sin restar el desbloqueo (B), o sumar los \$500 en vez de restarlos (D).",
  r"En un cobro <b>fijo + variable</b>, primero se descuenta el cargo fijo y luego se divide por la tarifa.",
  "m = symbols('m'); respuesta = solve(Eq(500 + 120*m, 3620), m)[0]",
  [(["Planteamos", r"$500 + 120m = 3.620$"], "Quinientos fijos más ciento veinte por minuto da tres mil seiscientos veinte."),
   (["Despejamos", r"$120m = 3.120 \Rightarrow m = 26$"], "Restamos quinientos: tres mil ciento veinte. Dividido en ciento veinte: veintiséis minutos.")],
  "veintiséis minutos", "Primero saca el cobro fijo y después divide por la tarifa. Si te da un decimal raro, revisa el planteamiento."))

# ---- M1 Geometría y Probabilidad
# ======================= M1 · GEOMETRÍA
L.append(P("M1", G, "Diagonal de un paralelepípedo: el estuche", "¿Cabe el lápiz? ✏️",
  r"Un estuche con forma de paralelepípedo mide <b>12 cm</b> de largo, <b>4 cm</b> de ancho y <b>3 cm</b> de alto. ¿Cuál es el largo del lápiz más largo que cabe estirado de una esquina a la esquina <b>opuesta</b>?",
  ["13 cm", "19 cm", r"$\sqrt{160}$ cm", "5 cm"], ["13", "19", "sqrt(160)", "5"], 0,
  [r"Diagonal de la base: $$\sqrt{12^2 + 4^2} = \sqrt{160}$$", r"Con la altura: $$\sqrt{160 + 3^2} = \sqrt{169} = 13$$"],
  r"Sumar las tres medidas (B), o quedarse con la diagonal de la base (C).",
  r"Diagonal de un paralelepípedo: $d = \sqrt{a^2 + b^2 + c^2}$.",
  "a, b, c = 12, 4, 3; respuesta = sqrt(a**2 + b**2 + c**2)",
  [(["Diagonal de la base", r"$12^2 + 4^2 = 160$"], "Primero la diagonal del fondo: doce al cuadrado más cuatro al cuadrado, ciento sesenta."),
   (["Sumamos la altura", r"$\sqrt{160 + 9} = 13$"], "Ahora Pitágoras otra vez con la altura: ciento sesenta más nueve es ciento sesenta y nueve, y su raíz es trece.")],
  "trece centímetros", "La diagonal de una caja es la raíz de largo al cuadrado más ancho al cuadrado más alto al cuadrado. Sumar las medidas no sirve."))

L.append(P("M1", G, "Corona circular: la plaza con pileta", "Pasto alrededor de la pileta ⛲",
  r"Una plaza circular tiene <b>radio 10 m</b>. En su centro hay una pileta circular de <b>radio 6 m</b> y el resto se cubre con pasto. ¿Cuál es el <b>área con pasto</b>?",
  [r"$64\pi$ m²", r"$16\pi$ m²", r"$136\pi$ m²", r"$8\pi$ m²"], ["64*pi", "16*pi", "136*pi", "8*pi"], 0,
  [r"Área de toda la plaza: $$\pi \cdot 10^2 = 100\pi$$", r"Se resta la pileta: $$100\pi - \pi \cdot 6^2 = 64\pi$$"],
  r"Restar los radios antes de elevar, $(10 - 6)^2\pi$ (B), o sumar las áreas (C).",
  r"Área de un anillo: $\pi R^2 - \pi r^2$. Se restan <b>áreas</b>, no radios.",
  "R, r = 10, 6; respuesta = pi*R**2 - pi*r**2",
  [(["Círculo grande", r"$\pi \cdot 10^2 = 100\pi$"], "El área de toda la plaza es pi por diez al cuadrado: cien pi."),
   (["Le quitamos la pileta", r"$100\pi - 36\pi = 64\pi$"], "La pileta ocupa pi por seis al cuadrado, treinta y seis pi. Restamos: sesenta y cuatro pi metros cuadrados.")],
  "sesenta y cuatro pi metros cuadrados", "Para un anillo, resta las áreas completas, no los radios. Diez menos seis, al cuadrado, da dieciséis pi, y eso es mucho menos pasto del real."))

L.append(P("M1", G, "Punto medio de un segmento: punto de encuentro", "¿Dónde nos juntamos? 📍",
  r"En un plano cartesiano, la casa de Sofía está en $(-2, 5)$ y su colegio en $(6, 1)$. Quiere juntarse con una amiga justo en el <b>punto medio</b> entre ambos lugares. ¿Cuáles son sus coordenadas?",
  [r"$(2, 3)$", r"$(4, 6)$", r"$(8, -4)$", r"$(4, 2)$"], ["2+3*I", "4+6*I", "8-4*I", "4+2*I"], 0,
  [r"Se promedian las abscisas: $$\frac{-2 + 6}{2} = 2$$", r"Se promedian las ordenadas: $$\frac{5 + 1}{2} = 3$$"],
  r"Sumar sin dividir por 2 (B), o restar las coordenadas, que da el vector entre los puntos (C).",
  r"Punto medio: $\left(\dfrac{x_1 + x_2}{2}, \dfrac{y_1 + y_2}{2}\right)$, el <b>promedio</b> de los extremos.",
  "x1, y1, x2, y2 = -2, 5, 6, 1; respuesta = Rational(x1 + x2, 2) + I*Rational(y1 + y2, 2)",
  [(["Promedio de las x", r"$\dfrac{-2 + 6}{2} = 2$"], "Para el punto medio se promedian las coordenadas. En x: menos dos más seis, dividido en dos, da dos."),
   (["Promedio de las y", r"$\dfrac{5 + 1}{2} = 3$"], "En y: cinco más uno, dividido en dos, da tres.")],
  "el punto dos, tres", "El punto medio es el promedio de los extremos. Si restas las coordenadas, obtienes el vector entre ellos, no el lugar de encuentro."))

L.append(P("M1", G, "Ángulo exterior de un triángulo", "El ángulo de afuera 📐",
  r"Las vigas de un tijeral forman un triángulo con dos ángulos interiores de <b>48°</b> y <b>65°</b>. ¿Cuánto mide el <b>ángulo exterior</b> adyacente al tercer ángulo interior?",
  ["113°", "67°", "247°", "132°"], ["113", "67", "247", "132"], 0,
  [r"Tercer ángulo interior: $$180^\circ - 48^\circ - 65^\circ = 67^\circ$$", r"El exterior es su suplemento: $$180^\circ - 67^\circ = 113^\circ$$"],
  r"Marcar el ángulo interior (B), o restar a 360° (C).",
  r"Un ángulo exterior de un triángulo mide la <b>suma de los dos interiores no adyacentes</b>.",
  "a, b = 48, 65; tercero = 180 - a - b; respuesta = 180 - tercero",
  [(["Tercer ángulo", r"$180^\circ - 48^\circ - 65^\circ = 67^\circ$"], "El tercer ángulo interior mide ciento ochenta menos cuarenta y ocho menos sesenta y cinco: sesenta y siete grados."),
   (["Su exterior", r"$180^\circ - 67^\circ = 113^\circ$"], "El exterior es su suplemento: ciento trece grados. Justo la suma de los otros dos.")],
  "ciento trece grados", "Un ángulo exterior de un triángulo es igual a la suma de los dos interiores no adyacentes. Ojo, no marques el ángulo interior."))

L.append(P("M1", G, "Simetría central: el videojuego", "Gira el personaje 🎮",
  r"En un videojuego, un personaje está en el punto $P(3, -4)$. Al activar un poder, se traslada a su punto <b>simétrico respecto del origen</b>. ¿Cuáles son las nuevas coordenadas?",
  [r"$(-3, 4)$", r"$(-3, -4)$", r"$(3, 4)$", r"$(-4, 3)$"], ["-3+4*I", "-3-4*I", "3+4*I", "-4+3*I"], 0,
  [r"La simetría respecto del origen cambia el signo de <b>ambas</b> coordenadas: $$(x, y) \to (-x, -y)$$", r"Se aplica: $$(3, -4) \to (-3, 4)$$"],
  r"Reflejar solo respecto del eje Y (B) o del eje X (C).",
  r"Simetría central en el origen = rotación de $180^\circ$: $(x, y) \to (-x, -y)$.",
  "x, y = 3, -4; respuesta = -x + I*(-y)",
  [(["Simetría con el origen", r"$(x, y) \to (-x, -y)$"], "La simetría respecto del origen cambia el signo de las dos coordenadas."),
   (["Aplicamos", r"$(3, -4) \to (-3, 4)$"], "Tres pasa a menos tres, y menos cuatro pasa a cuatro.")],
  "el punto menos tres, cuatro", "Simetría central es lo mismo que girar en ciento ochenta grados. Si cambias un solo signo, solo reflejaste en un eje."))

L.append(P("M1", G, "Volumen al duplicar la arista: cubos de hielo", "Hielo XL 🧊",
  r"Una cubetera hace cubos de hielo de <b>3 cm</b> de arista. Una nueva hace cubos de <b>6 cm</b> de arista. ¿Cuántas veces mayor es el <b>volumen</b> de un cubo nuevo?",
  ["8", "2", "4", "6"], ["8", "2", "4", "6"], 0,
  [r"Volúmenes: $$3^3 = 27 \text{ cm}^3 \qquad 6^3 = 216 \text{ cm}^3$$", r"Se comparan: $$216 : 27 = 8$$"],
  r"Pensar que si la arista se duplica, el volumen también (B), o confundirlo con el área (C).",
  r"Si las longitudes se multiplican por $k$, las áreas se multiplican por $k^2$ y los volúmenes por $k^3$.",
  "a = 3; respuesta = Rational((2*a)**3, a**3)",
  [(["Volúmenes", r"$3^3 = 27 \quad 6^3 = 216$"], "El cubo de tres centímetros tiene veintisiete centímetros cúbicos. El de seis, doscientos dieciséis."),
   (["Comparamos", r"$216 \div 27 = 8$"], "Doscientos dieciséis dividido en veintisiete: ocho veces.")],
  "ocho veces", "Si las longitudes se multiplican por dos, el área se multiplica por cuatro y el volumen por ocho: dos al cubo."))

L.append(P("M1", G, "Razón de semejanza: foto ampliada", "Amplía la foto 📸",
  r"Una foto rectangular de <b>10 cm × 15 cm</b> se amplía sin deformarse, de modo que su lado menor queda en <b>25 cm</b>. ¿Cuál es el <b>perímetro</b> de la foto ampliada?",
  ["125 cm", "110 cm", r"62,5 cm", "100 cm"], ["125", "110", "125/2", "100"], 0,
  [r"Razón de ampliación: $$k = \frac{25}{10} = 2{,}5$$", r"El perímetro se multiplica por $k$: $$2{,}5 \cdot 2(10 + 15) = 125$$"],
  r"Sumar 15 cm a cada lado, lo que deforma la foto (B), o calcular solo el semiperímetro (C).",
  r"En figuras semejantes, los perímetros están en la <b>misma razón</b> que los lados.",
  "k = Rational(25, 10); respuesta = k*2*(10 + 15)",
  [(["Razón de ampliación", r"$k = \dfrac{25}{10} = 2{,}5$"], "El lado de diez pasa a veinticinco: la foto se amplió dos coma cinco veces."),
   (["Perímetro", r"$2{,}5 \cdot 50 = 125$"], "El perímetro original es cincuenta. Por dos coma cinco: ciento veinticinco centímetros.")],
  "ciento veinticinco centímetros", "En figuras semejantes, el perímetro crece con la misma razón que los lados. Sumar quince a cada lado deforma la foto."))

L.append(P("M1", G, "Ponderación y resta de vectores", "Combina vectores ➡️",
  r"Sean los vectores $\vec{u} = (2, -1)$ y $\vec{v} = (-3, 4)$. ¿Cuál es el vector $$3\vec{u} - \vec{v}$$?",
  [r"$(9, -7)$", r"$(3, 1)$", r"$(5, -5)$", r"$(9, 1)$"], ["9-7*I", "3+I", "5-5*I", "9+I"], 0,
  [r"Se pondera: $$3\vec{u} = (6, -3)$$", r"Se resta coordenada a coordenada: $$(6 - (-3),\ -3 - 4) = (9, -7)$$"],
  r"Sumar $\vec{v}$ en vez de restarlo (B), u olvidar multiplicar por 3 (C).",
  r"Restar un vector es sumar su <b>opuesto</b>: se cambia el signo de cada coordenada.",
  "u = Matrix([2, -1]); v = Matrix([-3, 4]); w = 3*u - v; respuesta = w[0] + I*w[1]",
  [(["Ponderamos", r"$3\vec{u} = (6, -3)$"], "Tres veces u es seis, menos tres."),
   (["Restamos v", r"$(6 + 3,\ -3 - 4) = (9, -7)$"], "Restar v es cambiarle el signo: seis más tres da nueve, y menos tres menos cuatro da menos siete.")],
  "nueve, menos siete", "Al restar un vector, cambia el signo de cada coordenada. El error más común es en la segunda: menos tres menos cuatro es menos siete, no uno."))

L.append(P("M1", G, "Área del manto de un cilindro: etiqueta de lata", "La etiqueta de la lata 🥫",
  r"Una lata de bebida tiene forma de cilindro de <b>radio 3 cm</b> y <b>altura 12 cm</b>. ¿Cuánto papel se necesita para una etiqueta que cubra <b>solo el manto</b>, sin las tapas?",
  [r"$72\pi$ cm²", r"$108\pi$ cm²", r"$36\pi$ cm²", r"$90\pi$ cm²"], ["72*pi", "108*pi", "36*pi", "90*pi"], 0,
  [r"El manto desenrollado es un rectángulo de largo $$2\pi \cdot 3 = 6\pi$$", r"Por la altura: $$6\pi \cdot 12 = 72\pi$$"],
  r"Calcular el volumen, $\pi r^2 h$ (B), u olvidar el 2 del perímetro (C).",
  r"Área del manto de un cilindro: $2\pi r h$, el perímetro de la base por la altura.",
  "r, h = 3, 12; respuesta = 2*pi*r*h",
  [(["El manto es un rectángulo", r"$2\pi \cdot 3 = 6\pi$"], "Si desenrollas la etiqueta, es un rectángulo. Su largo es el perímetro de la base: seis pi."),
   (["Por la altura", r"$6\pi \cdot 12 = 72\pi$"], "Por la altura de doce centímetros: setenta y dos pi centímetros cuadrados.")],
  "setenta y dos pi centímetros cuadrados", "La etiqueta es solo el manto: dos pi por radio por altura. Si sumas las tapas, es el área total; si usas el área de la base por la altura, es el volumen."))

L.append(P("M1", G, "Perímetro y área con lados relacionados: el huerto", "El huerto del liceo 🥬",
  r"El huerto del liceo es un rectángulo de <b>perímetro 36 m</b>, cuyo largo es el <b>doble</b> de su ancho. ¿Cuál es el <b>área</b> del huerto?",
  ["72 m²", "81 m²", "18 m²", "144 m²"], ["72", "81", "18", "144"], 0,
  [r"Si el ancho es $a$, el largo es $2a$: $$2(2a + a) = 36 \Rightarrow a = 6$$", r"Lados de 6 m y 12 m: $$A = 12 \cdot 6 = 72$$"],
  r"Suponer que es un cuadrado de lado 9 (B), o sumar los lados en vez de multiplicarlos (C).",
  r"Con un dato de perímetro y una relación entre lados, plantea una <b>ecuación</b> para hallar los lados antes del área.",
  "a = symbols('a'); an = solve(Eq(2*(2*a + a), 36), a)[0]; respuesta = an*2*an",
  [(["Planteamos", r"$2(2a + a) = 36$"], "Si el ancho es a, el largo es dos a. El perímetro es dos por tres a igual a treinta y seis, así que a es seis."),
   (["Área", r"$12 \cdot 6 = 72$"], "El largo mide doce y el ancho seis: área setenta y dos metros cuadrados.")],
  "setenta y dos metros cuadrados", "Primero usa el perímetro para encontrar los lados y después calcula el área. Suponer que es un cuadrado da ochenta y uno, y no lo es."))

# ======================= M1 · PROBABILIDAD Y ESTADÍSTICA
L.append(P("M1", E, "Percentil: tu lugar en el ensayo", "¿Qué es el percentil? 📊",
  r"En un ensayo PAES rindieron <b>250 estudiantes</b>. El puntaje de Camila quedó en el <b>percentil 84</b>. Aproximadamente, ¿cuántos estudiantes obtuvieron un puntaje <b>menor o igual</b> que el de ella?",
  ["210", "84", "40", "166"], ["210", "84", "40", "166"], 0,
  [r"Percentil 84: el 84% de los datos es menor o igual a ese valor.", r"$$0{,}84 \cdot 250 = 210$$"],
  r"Creer que el percentil es la cantidad de estudiantes (B), o contar los que la superaron (C).",
  r"El percentil $k$ deja <b>el $k\%$ de los datos</b> bajo o igual a ese valor.",
  "respuesta = Rational(84, 100)*250",
  [(["Percentil 84: el 84%", r"$0{,}84 \cdot 250 = 210$"], "Percentil ochenta y cuatro significa que el ochenta y cuatro por ciento obtuvo un puntaje menor o igual."),
   (["Sobre ella", r"$250 - 210 = 40$"], "Eso es doscientos diez de doscientos cincuenta. Solo cuarenta estudiantes la superaron.")],
  "doscientos diez", "El percentil no es el puesto ni el puntaje: es el porcentaje de datos que quedan bajo ese valor."))

L.append(P("M1", E, "Promedio con transformación lineal: puntaje a nota", "De puntaje a nota 📝",
  r"En una prueba, el promedio del curso fue <b>42 puntos</b>. Cada puntaje $p$ se transforma en nota con la fórmula $$N = \dfrac{p}{10} + 1$$ ¿Cuál es el <b>promedio de las notas</b> del curso?",
  [r"5,2", r"4,2", r"4,3", "7"], ["26/5", "21/5", "43/10", "7"], 0,
  [r"Cada nota se obtiene dividiendo por 10 y sumando 1.", r"El promedio sufre la misma transformación: $$\frac{42}{10} + 1 = 5{,}2$$"],
  r"Olvidar sumar 1 (B), o sumar antes de dividir, $\dfrac{42 + 1}{10}$ (C).",
  r"Si a cada dato se le aplica $a \cdot x + b$, el promedio también queda $a \cdot \bar{x} + b$.",
  "p = symbols('p'); N = p/10 + 1; respuesta = N.subs(p, 42)",
  [(["Fórmula de cada nota", r"$N = \dfrac{p}{10} + 1$"], "Cada nota se obtiene dividiendo el puntaje por diez y sumando uno."),
   (["Se aplica al promedio", r"$\dfrac{42}{10} + 1 = 5{,}2$"], "El promedio cambia igual: cuarenta y dos dividido en diez es cuatro coma dos, más uno, cinco coma dos.")],
  "cinco coma dos", "Si a todos los datos los multiplicas y les sumas algo, el promedio sufre exactamente la misma operación. No hace falta calcular nota por nota."))

L.append(P("M1", E, "Probabilidad de al menos uno: tres monedas", "¿Quién lava la loza? 🪙",
  r"Para decidir quién lava la loza, Tomás lanza <b>3 monedas</b>. Si sale <b>al menos una cara</b>, le toca a su hermana. ¿Cuál es la probabilidad de que le toque a su hermana?",
  [r"$\dfrac{7}{8}$", r"$\dfrac{1}{2}$", r"$\dfrac{3}{8}$", r"$\dfrac{1}{8}$"], ["7/8", "1/2", "3/8", "1/8"], 0,
  [r"Lo contrario de «al menos una cara» es «ninguna cara»: $$\left(\frac{1}{2}\right)^3 = \frac{1}{8}$$", r"Por complemento: $$1 - \frac{1}{8} = \frac{7}{8}$$"],
  r"Pensar que cada moneda da un $\dfrac{1}{2}$ y quedarse con eso (B), o calcular «exactamente una cara» (C).",
  r"Para «al menos uno», calcula el <b>complemento</b>: $P = 1 - P(\text{ninguno})$.",
  "from itertools import product\ncasos = list(product('CS', repeat=3))\nrespuesta = Rational(sum(1 for c in casos if 'C' in c), len(casos))",
  [(["Lo contrario: ninguna cara", r"$\left(\dfrac{1}{2}\right)^3 = \dfrac{1}{8}$"], "Lo contrario de al menos una cara es que salgan puros sellos: un medio al cubo, un octavo."),
   (["Restamos a uno", r"$1 - \dfrac{1}{8} = \dfrac{7}{8}$"], "Entonces la probabilidad pedida es uno menos un octavo: siete octavos.")],
  "siete octavos", "Cuando leas al menos uno, piensa en el contrario: ninguno. Es mucho más corto de calcular."))

L.append(P("M1", E, "Frecuencia esperada: el dado del juego", "600 lanzamientos 🎲",
  r"En un juego de mesa se lanza un dado común <b>600 veces</b>. ¿Cuántas veces se espera obtener un número <b>mayor que 4</b>?",
  ["200", "100", "300", "400"], ["200", "100", "300", "400"], 0,
  [r"Mayor que 4: solo 5 y 6. $$P = \frac{2}{6} = \frac{1}{3}$$", r"Frecuencia esperada: $$600 \cdot \frac{1}{3} = 200$$"],
  r"Contar un solo caso favorable (B), o incluir el 4 (C).",
  r"Frecuencia esperada = <b>número de repeticiones × probabilidad</b> del evento.",
  "fav = [k for k in range(1, 7) if k > 4]; respuesta = 600*Rational(len(fav), 6)",
  [(["Casos favorables", r"$\{5, 6\} \Rightarrow P = \dfrac{2}{6}$"], "Mayor que cuatro son solo el cinco y el seis: dos de seis casos, un tercio."),
   (["Por los lanzamientos", r"$600 \cdot \dfrac{1}{3} = 200$"], "En seiscientos lanzamientos se esperan seiscientos por un tercio: doscientas veces.")],
  "doscientas veces", "Mayor que cuatro no incluye al cuatro. La frecuencia esperada es el número de repeticiones por la probabilidad."))

L.append(P("M1", E, "Probabilidad clásica: cuántos agregar", "Dulces del cumpleaños 🍬",
  r"En una bolsa de cumpleaños hay <b>3 dulces de frutilla</b> y <b>7 de menta</b>. ¿Cuántos dulces de frutilla hay que <b>agregar</b> para que la probabilidad de sacar uno de frutilla al azar sea $\dfrac{1}{2}$?",
  ["4", "2", "7", "5"], ["4", "2", "7", "5"], 0,
  [r"Si se agregan $x$: $$\frac{3 + x}{10 + x} = \frac{1}{2}$$", r"$$6 + 2x = 10 + x \Rightarrow x = 4$$"],
  r"Tomar la mitad del total original, $5 - 3$ (B), o poner tantos como de menta (C).",
  r"Al agregar elementos, cambian <b>los casos favorables y también el total</b>.",
  "x = symbols('x'); respuesta = solve(Eq((3 + x)/(10 + x), Rational(1, 2)), x)[0]",
  [(["Planteamos", r"$\dfrac{3 + x}{10 + x} = \dfrac{1}{2}$"], "Si agregas x de frutilla, crecen los favorables y también el total."),
   (["Resolvemos", r"$6 + 2x = 10 + x$", r"$x = 4$"], "Multiplicando cruzado: seis más dos x igual a diez más x, así que x es cuatro.")],
  "cuatro dulces", "Al agregar dulces, el total también crece. Con cuatro más quedan siete de frutilla y siete de menta: mitad y mitad."))

L.append(P("M1", E, "Probabilidad clásica: divisores en la rifa", "La rifa del curso 🎟️",
  r"En la rifa del curso hay números del <b>1 al 30</b> y se saca uno al azar. ¿Cuál es la probabilidad de que el número sea un <b>divisor de 30</b>?",
  [r"$\dfrac{4}{15}$", r"$\dfrac{1}{5}$", r"$\dfrac{7}{30}$", r"$\dfrac{1}{30}$"], ["4/15", "1/5", "7/30", "1/30"], 0,
  [r"Divisores de 30: $$1, 2, 3, 5, 6, 10, 15, 30$$ Son 8.", r"$$P = \frac{8}{30} = \frac{4}{15}$$"],
  r"Olvidar el 1 y el 30 (B), o olvidar solo uno de ellos (C).",
  r"Al listar divisores, incluye siempre el <b>1</b> y el <b>propio número</b>.",
  "respuesta = Rational(len(divisors(30)), 30)",
  [(["Divisores de 30", r"$1, 2, 3, 5, 6, 10, 15, 30$"], "Los divisores de treinta son ocho: uno, dos, tres, cinco, seis, diez, quince y treinta."),
   (["Probabilidad", r"$\dfrac{8}{30} = \dfrac{4}{15}$"], "Ocho casos favorables de treinta: cuatro quinceavos.")],
  "cuatro quinceavos", "Al listar divisores, no olvides el uno ni el mismo número. Son los que más se escapan."))

L.append(P("M1", E, "Media y mediana con un dato extremo", "El que vive lejos 🚌",
  r"Los minutos que tardan 7 amigos en llegar al colegio son: <b>15, 20, 20, 25, 30, 35 y 86</b>. ¿Cuál es la <b>diferencia</b> entre la media y la mediana?",
  ["8", "13", "5", r"13,5"], ["8", "13", "5", "27/2"], 0,
  [r"Media: $$\frac{231}{7} = 33$$", r"Mediana (dato central): 25. Diferencia: $$33 - 25 = 8$$"],
  r"Restar la moda en vez de la mediana (B), o dividir la suma por 6 (D).",
  r"Un <b>dato extremo</b> arrastra la media, pero casi no mueve la mediana.",
  "d = [15, 20, 20, 25, 30, 35, 86]; respuesta = Rational(sum(d), len(d)) - sorted(d)[len(d)//2]",
  [(["Media", r"$\dfrac{231}{7} = 33$"], "La suma de los tiempos es doscientos treinta y uno; dividida en siete, la media es treinta y tres minutos."),
   (["Mediana y diferencia", r"$33 - 25 = 8$"], "La mediana es el dato del centro, veinticinco. La diferencia es ocho minutos.")],
  "ocho minutos", "Un dato extremo, como el de ochenta y seis minutos, tira la media hacia arriba, pero casi no mueve la mediana."))

L.append(P("M1", E, "Mediana en diagrama de tallo y hojas", "Tallo y hojas 🌱",
  r"Los puntajes de 9 estudiantes en un control se muestran en un diagrama de tallo y hojas (4 | 2 significa 42):<br><b>4 | 2 5 5 8</b><br><b>5 | 0 3 7</b><br><b>6 | 1 4</b><br>¿Cuál es la <b>mediana</b>?",
  ["50", "45", "53", "22"], ["50", "45", "53", "22"], 0,
  [r"Los datos ordenados son: $$42, 45, 45, 48, 50, 53, 57, 61, 64$$", r"Con 9 datos, la mediana es el 5.º: $$50$$"],
  r"Confundir la mediana con la moda (B), o calcular el rango (D).",
  r"En un tallo y hojas los datos ya están <b>ordenados</b>: la mediana es el dato central.",
  "d = [42, 45, 45, 48, 50, 53, 57, 61, 64]; respuesta = Integer(sorted(d)[len(d)//2])",
  [(["Leemos los datos", r"$42, 45, 45, 48, 50, \ldots$"], "Cada hoja junto a su tallo forma un dato: cuarenta y dos, cuarenta y cinco, y así. Son nueve datos, ya ordenados."),
   (["El del centro", r"$\text{quinto dato} = 50$"], "Con nueve datos, la mediana es el quinto: cincuenta.")],
  "cincuenta puntos", "En el tallo y hojas los datos ya vienen ordenados. Solo cuenta hasta el centro, y no confundas la mediana con la moda, que es cuarenta y cinco."))

L.append(P("M1", E, "Regla multiplicativa con reposición: los calcetines", "Calcetines a oscuras 🧦",
  r"En un cajón hay <b>4 calcetines negros</b> y <b>6 blancos</b>. Se saca uno al azar, se <b>devuelve</b>, y se saca otro. ¿Cuál es la probabilidad de que <b>ambos</b> sean negros?",
  [r"$\dfrac{4}{25}$", r"$\dfrac{2}{15}$", r"$\dfrac{4}{5}$", r"$\dfrac{2}{5}$"], ["4/25", "2/15", "4/5", "2/5"], 0,
  [r"Primera extracción: $$P(N) = \frac{4}{10} = \frac{2}{5}$$", r"Como se devuelve, la segunda es igual: $$\frac{2}{5} \cdot \frac{2}{5} = \frac{4}{25}$$"],
  r"Calcular como si no se devolviera, $\dfrac{4}{10} \cdot \dfrac{3}{9}$ (B), o sumar las probabilidades (C).",
  r"Para «esto <b>y</b> esto» en extracciones independientes, se <b>multiplican</b> las probabilidades.",
  "p = Rational(4, 10); respuesta = p*p",
  [(["Primera extracción", r"$P = \dfrac{4}{10} = \dfrac{2}{5}$"], "Hay cuatro negros de diez: dos quintos."),
   (["Se devuelve: igual", r"$\dfrac{2}{5} \cdot \dfrac{2}{5} = \dfrac{4}{25}$"], "Como el calcetín se devuelve, la segunda vez es igual. Multiplicamos: cuatro veinticincoavos.")],
  "cuatro veinticincoavos", "Con reposición, las probabilidades no cambian entre extracciones. Si no se devolviera, la segunda sería tres novenos."))

L.append(P("M1", E, "Promedio al retirar un dato: el equipo de básquetbol", "Sale el más alto 🏀",
  r"Los <b>5 titulares</b> de un equipo de básquetbol tienen una estatura promedio de <b>1,80 m</b>. Si sale el más alto, que mide <b>1,96 m</b>, ¿cuál es la estatura promedio de los <b>4</b> que quedan?",
  [r"1,76 m", r"1,80 m", r"1,88 m", r"1,408 m"], ["44/25", "9/5", "47/25", "176/125"], 0,
  [r"Suma de las 5 estaturas: $$5 \cdot 1{,}80 = 9{,}00$$", r"Sin el más alto: $$\frac{9{,}00 - 1{,}96}{4} = 1{,}76$$"],
  r"Creer que el promedio no cambia (B), o promediar 1,80 con 1,96 (C).",
  r"Para agregar o quitar datos, trabaja con la <b>suma total</b> y divide por la <b>nueva</b> cantidad.",
  "n, m, x = 5, Rational(180, 100), Rational(196, 100); respuesta = (n*m - x)/(n - 1)",
  [(["Suma de estaturas", r"$5 \cdot 1{,}80 = 9{,}00$"], "Si el promedio de cinco es uno coma ochenta, la suma de las estaturas es nueve metros."),
   (["Sin el más alto", r"$\dfrac{9 - 1{,}96}{4} = 1{,}76$"], "Restamos uno coma noventa y seis y dividimos entre los cuatro que quedan: uno coma setenta y seis.")],
  "uno coma setenta y seis metros", "Para quitar o agregar un dato, trabaja con la suma total. Y divide por la nueva cantidad de datos, no por la original."))

# ---- M2
L.append(P("M2", N, "Logaritmos con valores aproximados", "Sin calculadora 🧮",
  r"Si $\log 2 \approx 0{,}301$ y $\log 3 \approx 0{,}477$, ¿cuál es el valor aproximado de $\log 12$?",
  [r"1,079", r"0,778", r"≈ 0,287", r"1,556"], ["1079/1000", "778/1000", "287154/1000000", "1556/1000"], 0,
  [r"Se descompone: $$12 = 2^2 \cdot 3$$", r"Por propiedades: $$\log 12 = 2\log 2 + \log 3 \approx 0{,}602 + 0{,}477 = 1{,}079$$"],
  r"Olvidar el cuadrado y sumar $\log 2 + \log 3$ (B), o multiplicar los logaritmos, $0{,}602 \cdot 0{,}477$ (C).",
  r"El logaritmo de un <b>producto</b> es la <b>suma</b> de los logaritmos, y el de una potencia baja el exponente.",
  "l2, l3 = Rational(301, 1000), Rational(477, 1000); respuesta = 2*l2 + l3",
  [(["Descomponemos", r"$12 = 2^2 \cdot 3$"], "Doce es dos al cuadrado por tres."),
   (["Propiedades", r"$2\log 2 + \log 3$"], "Entonces logaritmo de doce es dos veces logaritmo de dos, más logaritmo de tres."),
   (["Reemplazamos", r"$0{,}602 + 0{,}477 = 1{,}079$"], "Cero coma seis cero dos más cero coma cuatro siete siete: uno coma cero siete nueve.")],
  "uno coma cero siete nueve", "El logaritmo de un producto se separa en suma, nunca en multiplicación. Y el exponente baja adelante."))

L.append(P("M2", N, "Logaritmos de distinta base", "Ojo con el signo ➖",
  r"¿Cuál es el valor de $$\log_2\left(\dfrac{1}{8}\right) + \log_3 81$$?",
  ["1", "7", "−7", "−1"], ["1", "7", "-7", "-1"], 0,
  [r"Como $2^{-3} = \dfrac{1}{8}$: $$\log_2\left(\frac{1}{8}\right) = -3$$", r"Como $3^4 = 81$: $$\log_3 81 = 4$$ Entonces $$-3 + 4 = 1$$"],
  r"Olvidar que el logaritmo de una fracción menor que 1 es negativo y sumar $3 + 4$ (B), o confundir los exponentes y obtener $-4 + 3$ (D).",
  r"$\log_b x = y$ significa $b^y = x$. Si $0 < x < 1$ y $b > 1$, el logaritmo es <b>negativo</b>.",
  "respuesta = simplify(log(Rational(1, 8), 2) + log(81, 3))",
  [(["Primer logaritmo", r"$2^{-3} = \dfrac{1}{8}$"], "Dos elevado a menos tres es un octavo, así que el primer logaritmo vale menos tres."),
   (["Segundo logaritmo", r"$3^4 = 81$"], "Tres a la cuarta es ochenta y uno: el segundo vale cuatro."),
   (["Sumamos", r"$-3 + 4 = 1$"], "Menos tres más cuatro: uno.")],
  "uno", "Pregúntate siempre a qué exponente hay que elevar la base. Si el número es una fracción menor que uno, el exponente es negativo."))

L.append(P("M2", N, "Capitalización semestral", "Tu depósito crece 🏦",
  r"Se depositan <b>\$2.000.000</b> en un banco a un interés compuesto del <b>3% semestral</b>. ¿Cuánto dinero habrá al cabo de <b>1 año</b>, sin retiros?",
  [r"\$2.121.800", r"\$2.120.000", r"\$2.060.000", r"\$2.360.000"], ["2121800", "2120000", "2060000", "2360000"], 0,
  [r"Un año tiene <b>2 semestres</b>, así que el interés se capitaliza 2 veces.", r"$$2.000.000 \cdot 1{,}03^2 = 2.121.800$$"],
  r"Calcular con interés simple, $2.000.000 \cdot 1{,}06$ (B), o aplicar un solo semestre (C).",
  r"Interés compuesto: $C_f = C_0 (1 + i)^n$, donde $n$ es el número de <b>períodos</b> de la tasa.",
  "C0, i, n = 2000000, Rational(3, 100), 2; respuesta = C0*(1 + i)**n",
  [(["Períodos", r"$1 \text{ año} = 2 \text{ semestres}$"], "La tasa es semestral, y un año tiene dos semestres."),
   (["Capital final", r"$2.000.000 \cdot 1{,}03^2$"], "Dos millones por uno coma cero tres al cuadrado da dos millones ciento veintiún mil ochocientos.")],
  "dos millones ciento veintiún mil ochocientos pesos", "En interés compuesto, el segundo semestre gana interés también sobre el interés del primero. Por eso supera los dos millones ciento veinte mil del interés simple."))

L.append(P("M2", N, "Interés simple versus compuesto", "¿Simple o compuesto? 💰",
  r"Se invierte <b>\$1.000.000</b> durante <b>3 años</b> al <b>10% anual</b>. ¿Cuánto <b>más</b> se obtiene con interés compuesto que con interés simple?",
  [r"\$31.000", r"\$300.000", r"\$331.000", r"\$10.000"], ["31000", "300000", "331000", "10000"], 0,
  [r"Simple: $$1.000.000 \cdot (1 + 0{,}1 \cdot 3) = 1.300.000$$", r"Compuesto: $$1.000.000 \cdot 1{,}1^3 = 1.331.000$$ Diferencia: $$31.000$$"],
  r"Dar el interés simple ganado (B) o el interés compuesto ganado (C) en vez de la diferencia.",
  r"Simple: $C_0(1 + i\,n)$. Compuesto: $C_0(1 + i)^n$. El compuesto gana <b>interés sobre el interés</b>.",
  "C0, i, n = 1000000, Rational(1, 10), 3; respuesta = C0*(1 + i)**n - C0*(1 + i*n)",
  [(["Interés simple", r"$1.000.000 \cdot 1{,}3 = 1.300.000$"], "Con interés simple, tres años al diez por ciento suman un treinta por ciento: un millón trescientos mil."),
   (["Interés compuesto", r"$1.000.000 \cdot 1{,}1^3 = 1.331.000$"], "Con compuesto, uno coma uno al cubo: un millón trescientos treinta y un mil."),
   (["Diferencia", r"$31.000$"], "La diferencia es treinta y un mil pesos.")],
  "treinta y un mil pesos", "Lee bien qué te preguntan: aquí no es el interés ganado, sino cuánto más da el compuesto."))

L.append(P("M2", A, "Función exponencial a partir de dos datos", "Levaduras en el laboratorio 🧪",
  r"Un cultivo de levaduras se modela con $f(t) = a \cdot b^t$, con $t$ en horas. Si $f(0) = 3$ y $f(2) = 48$ (en miles), ¿cuántos miles habrá a las <b>3 horas</b>?",
  ["192", "768", r"70,5", "96"], ["192", "768", "141/2", "96"], 0,
  [r"Con $t = 0$: $$a \cdot b^0 = a = 3$$", r"Con $t = 2$: $$3b^2 = 48 \Rightarrow b = 4$$ Entonces $$f(3) = 3 \cdot 4^3 = 192$$"],
  r"Olvidar sacar la raíz y usar $b = 16$ (B), o suponer un crecimiento lineal (C).",
  r"En $f(t) = a \cdot b^t$, $a$ es el <b>valor inicial</b> y $b$ el <b>factor</b> por cada unidad de tiempo.",
  "a, b = symbols('a b', positive=True); s = solve([Eq(a*b**0, 3), Eq(a*b**2, 48)], [a, b], dict=True)[0]; respuesta = s[a]*s[b]**3",
  [(["Valor inicial", r"$f(0) = a = 3$"], "Al reemplazar cero, la potencia vale uno: a es tres."),
   (["El factor", r"$3b^2 = 48 \Rightarrow b = 4$"], "Tres por be al cuadrado es cuarenta y ocho: be al cuadrado es dieciséis, y be es cuatro."),
   (["A las tres horas", r"$3 \cdot 4^3 = 192$"], "Tres por cuatro al cubo: ciento noventa y dos.")],
  "ciento noventa y dos mil levaduras", "Primero saca el valor inicial con t igual a cero, y después el factor con el otro dato."))

L.append(P("M2", A, "Función logarítmica: punto del gráfico", "¿Por dónde pasa? 📈",
  r"El gráfico de $f(x) = \log_2(x - 1)$ pasa por el punto $(a, 3)$. ¿Cuál es el valor de $a$?",
  ["9", "7", "10", "4"], ["9", "7", "10", "4"], 0,
  [r"Se reemplaza: $$\log_2(a - 1) = 3$$", r"Por definición de logaritmo: $$a - 1 = 2^3 = 8 \Rightarrow a = 9$$"],
  r"Restar en vez de sumar, $2^3 - 1 = 7$ (B), o elevar al revés, $3^2 + 1 = 10$ (C).",
  r"$\log_b y = c$ equivale a $y = b^c$: el logaritmo se «deshace» con la potencia de la misma base.",
  "x = symbols('x'); respuesta = solve(Eq(x - 1, 2**3), x)[0]",
  [(["Reemplazamos", r"$\log_2(a - 1) = 3$"], "El punto dice que cuando equis es a, la función vale tres."),
   (["Pasamos a potencia", r"$a - 1 = 2^3 = 8$"], "Logaritmo en base dos igual a tres significa que a menos uno es dos al cubo, ocho."),
   (["Despejamos", r"$a = 9$"], "Entonces a es nueve.")],
  "nueve", "Para despejar un logaritmo, escríbelo como potencia: la base elevada al resultado da el argumento."))

L.append(P("M2", G, "Tangente en contexto: ancho de un río", "Medir el río sin cruzarlo 🌊",
  r"Desde un punto $A$ en la orilla del río Biobío se ve un árbol justo enfrente. Se camina <b>30 m</b> por la orilla hasta $B$, desde donde la visual al árbol forma <b>60°</b> con la orilla. ¿Cuál es el ancho del río?",
  [r"$30\sqrt{3}$ m", r"$10\sqrt{3}$ m", "60 m", "15 m"], ["30*sqrt(3)", "10*sqrt(3)", "60", "15"], 0,
  [r"El triángulo es rectángulo en $A$. El ancho es el cateto <b>opuesto</b> a 60° y los 30 m son el <b>adyacente</b>.", r"$$\tan 60^\circ = \frac{x}{30} \Rightarrow x = 30\sqrt{3}$$"],
  r"Dividir en vez de multiplicar, $\dfrac{30}{\sqrt{3}}$ (B), o usar coseno y obtener la hipotenusa (C).",
  r"Tangente = <b>opuesto</b> / <b>adyacente</b>. Recuerda: $\tan 60^\circ = \sqrt{3}$.",
  "x = symbols('x', positive=True); respuesta = solve(Eq(tan(pi/3), x/30), x)[0]",
  [(["Catetos", r"$\tan 60^\circ = \dfrac{x}{30}$"], "El ancho es opuesto al ángulo de sesenta grados, y los treinta metros son el cateto adyacente: usamos tangente."),
   (["Despejamos", r"$x = 30\sqrt{3}$"], "Tangente de sesenta es raíz de tres. El ancho es treinta raíz de tres metros, unos cincuenta y dos.")],
  "treinta raíz de tres metros", "Ubica qué lado conoces y cuál buscas respecto del ángulo. Opuesto y adyacente, siempre tangente."))

L.append(P("M2", G, "Valores exactos de razones trigonométricas", "Ángulos notables 📐",
  r"¿Cuál es el valor de $$\sin 30^\circ \cdot \cos 60^\circ + \tan 45^\circ$$?",
  [r"$\dfrac{5}{4}$", r"$\dfrac{1}{4}$", "2", r"$1 + \dfrac{\sqrt{3}}{4}$"], ["5/4", "1/4", "2", "1 + sqrt(3)/4"], 0,
  [r"Valores notables: $$\sin 30^\circ = \frac{1}{2},\ \cos 60^\circ = \frac{1}{2},\ \tan 45^\circ = 1$$", r"$$\frac{1}{2} \cdot \frac{1}{2} + 1 = \frac{5}{4}$$"],
  r"Creer que $\tan 45^\circ = 0$ (B), o sumar en vez de multiplicar (C).",
  r"Ángulos notables: $\sin 30^\circ = \cos 60^\circ = \dfrac{1}{2}$ y $\tan 45^\circ = 1$.",
  "respuesta = sin(pi/6)*cos(pi/3) + tan(pi/4)",
  [(["Valores notables", r"$\dfrac{1}{2} \cdot \dfrac{1}{2} + 1$"], "Seno de treinta y coseno de sesenta valen un medio, y tangente de cuarenta y cinco vale uno."),
   (["Calculamos", r"$\dfrac{1}{4} + 1 = \dfrac{5}{4}$"], "Un medio por un medio es un cuarto, más uno: cinco cuartos.")],
  "cinco cuartos", "Aprende de memoria los valores de treinta, cuarenta y cinco y sesenta grados. Y respeta la prioridad: primero el producto."))

L.append(P("M2", A, "Rectas coincidentes", "Dos rectas, una sola 🟰",
  r"¿Para qué valor de $k$ las rectas $2x + 3y = 6$ y $4x + ky = 12$ son <b>coincidentes</b>?",
  ["6", "3", "12", r"$-\dfrac{8}{3}$"], ["6", "3", "12", "-8/3"], 0,
  [r"Son coincidentes si una ecuación es múltiplo de la otra. Como $4 = 2 \cdot 2$ y $12 = 2 \cdot 6$, el factor es 2.", r"$$k = 2 \cdot 3 = 6$$"],
  r"Copiar el coeficiente sin multiplicar (B), o confundir con perpendiculares, $2 \cdot 4 + 3k = 0$ (D).",
  r"Rectas coincidentes: coeficientes <b>proporcionales</b>, $\dfrac{a_1}{a_2} = \dfrac{b_1}{b_2} = \dfrac{c_1}{c_2}$.",
  "k = symbols('k'); respuesta = solve(Eq(Rational(2, 4), 3/k), k)[0]; assert Rational(6, 12) == Rational(2, 4)",
  [(["Buscamos el factor", r"$4 = 2 \cdot 2,\quad 12 = 2 \cdot 6$"], "Para ser la misma recta, la segunda ecuación debe ser la primera multiplicada por un número. Ese número es dos."),
   (["Aplicamos", r"$k = 2 \cdot 3 = 6$"], "Entonces k es dos por tres: seis.")],
  "seis", "Si todos los coeficientes son proporcionales, las dos ecuaciones describen la misma recta y hay infinitas soluciones."))

L.append(P("M2", A, "Pendiente desde la ecuación general", "Despeja la y ✏️",
  r"¿Cuál es la <b>pendiente</b> de la recta $3x - 2y + 8 = 0$?",
  [r"$\dfrac{3}{2}$", "3", r"$-\dfrac{3}{2}$", "4"], ["3/2", "3", "-3/2", "4"], 0,
  [r"Se despeja $y$: $$2y = 3x + 8$$", r"$$y = \frac{3}{2}x + 4$$ La pendiente es el coeficiente de $x$: $\dfrac{3}{2}$."],
  r"Tomar el coeficiente de $x$ sin despejar (B), equivocar el signo (C), o confundir con el coeficiente de posición (D).",
  r"En $ax + by + c = 0$, la pendiente es $m = -\dfrac{a}{b}$.",
  "x, y = symbols('x y'); recta = solve(Eq(3*x - 2*y + 8, 0), y)[0]; respuesta = diff(recta, x)",
  [(["Despejamos y", r"$2y = 3x + 8$"], "Pasamos el menos dos y al otro lado: dos y es igual a tres equis más ocho."),
   (["Forma principal", r"$y = \dfrac{3}{2}x + 4$"], "Dividimos por dos: la pendiente es tres medios y el coeficiente de posición es cuatro.")],
  "tres medios", "La pendiente se lee solo cuando la y está sola. Atajo: menos a sobre be, menos tres sobre menos dos."))

L.append(P("M2", E, "Varianza con tabla de frecuencias", "Libros en vacaciones 📚",
  r"En un grupo de 10 estudiantes, 3 leyeron <b>1 libro</b> en vacaciones, 4 leyeron <b>2</b> y 3 leyeron <b>3</b>. ¿Cuál es la <b>varianza</b> de la cantidad de libros leídos?",
  [r"0,6", "2", r"≈ 0,67", r"≈ 0,77"], ["3/5", "2", "2/3", "sqrt(15)/5"], 0,
  [r"Media: $$\frac{3 \cdot 1 + 4 \cdot 2 + 3 \cdot 3}{10} = 2$$", r"Varianza: $$\frac{3(1-2)^2 + 4 \cdot 0 + 3(3-2)^2}{10} = 0{,}6$$"],
  r"Dar la media (B), dividir por 9 (C), o dar la desviación estándar $\sqrt{0{,}6}$ (D).",
  r"Varianza: promedio de los <b>cuadrados de las distancias</b> a la media, multiplicando cada una por su frecuencia.",
  "datos = [1]*3 + [2]*4 + [3]*3; m = Rational(sum(datos), len(datos)); respuesta = Rational(sum((d - m)**2 for d in datos), len(datos))",
  [(["La media", r"$\bar{x} = \dfrac{20}{10} = 2$"], "En total se leyeron veinte libros entre diez estudiantes: la media es dos."),
   (["Distancias al cuadrado", r"$\dfrac{3 \cdot 1 + 3 \cdot 1}{10} = 0{,}6$"], "Seis estudiantes están a una unidad de la media, y cuatro justo en ella. Seis sobre diez: cero coma seis.")],
  "cero coma seis", "La varianza no es la desviación estándar: la desviación es su raíz. Fíjate cuál te piden."))

L.append(P("M2", E, "Desviación estándar: tiempos de viaje", "¿Qué tan parejo es el viaje? 🚌",
  r"Los tiempos de viaje de Tomás al colegio, en minutos, durante 5 días fueron: <b>6, 8, 10, 12 y 14</b>. ¿Cuál es la <b>desviación estándar</b>?",
  [r"$2\sqrt{2}$ min", "8 min", r"2,4 min", r"$\sqrt{10}$ min"], ["2*sqrt(2)", "8", "12/5", "sqrt(10)"], 0,
  [r"Media: $$\frac{6 + 8 + 10 + 12 + 14}{5} = 10$$", r"Varianza: $$\frac{16 + 4 + 0 + 4 + 16}{5} = 8 \Rightarrow \sigma = \sqrt{8} = 2\sqrt{2}$$"],
  r"Quedarse con la varianza (B), promediar las distancias sin elevar al cuadrado (C), o dividir por 4 (D).",
  r"$\sigma = \sqrt{\dfrac{\sum (x_i - \bar{x})^2}{n}}$: primero la varianza y después su <b>raíz</b>.",
  "datos = [6, 8, 10, 12, 14]; m = Rational(sum(datos), 5); respuesta = sqrt(Rational(sum((d - m)**2 for d in datos), 5))",
  [(["La media", r"$\bar{x} = 10$"], "La media de los cinco tiempos es diez minutos."),
   (["La varianza", r"$\dfrac{16 + 4 + 0 + 4 + 16}{5} = 8$"], "Las distancias al cuadrado suman cuarenta. Divididas por cinco: ocho."),
   (["La raíz", r"$\sigma = \sqrt{8} = 2\sqrt{2}$"], "La desviación estándar es raíz de ocho: dos raíz de dos.")],
  "dos raíz de dos minutos", "No te quedes en la varianza. La desviación estándar es su raíz, y vuelve a estar en minutos."))

L.append(P("M2", E, "Combinaciones: saludos en una reunión", "Todos se saludan 🤝",
  r"En una reunión de apoderados hay <b>12 personas</b>. Si cada una saluda de mano <b>una vez</b> a cada una de las demás, ¿cuántos saludos hay en total?",
  ["66", "132", "144", "11"], ["66", "132", "144", "11"], 0,
  [r"Cada saludo es un par de personas, y el orden no importa.", r"$$\binom{12}{2} = \frac{12 \cdot 11}{2} = 66$$"],
  r"Contar cada saludo dos veces, $12 \cdot 11$ (B), o hacer $12^2$ (C).",
  r"Si se eligen grupos donde el <b>orden no importa</b>, se usa $\dbinom{n}{k}$.",
  "respuesta = binomial(12, 2)",
  [(["Pares sin orden", r"$\dbinom{12}{2}$"], "Un saludo entre Ana y Pedro es el mismo que entre Pedro y Ana: el orden no importa."),
   (["Calculamos", r"$\dfrac{12 \cdot 11}{2} = 66$"], "Doce por once es ciento treinta y dos, pero cada saludo está contado dos veces: sesenta y seis.")],
  "sesenta y seis", "Cuando el orden no importa, divide por las repeticiones. Ciento treinta y dos cuenta cada saludo dos veces."))

L.append(P("M2", E, "Combinaciones con un integrante fijo", "Sofía va sí o sí 🎤",
  r"De <b>10 estudiantes</b> se elegirá un equipo de debate de <b>4 integrantes</b>. Si <b>Sofía</b> debe estar sí o sí en el equipo, ¿cuántos equipos distintos se pueden formar?",
  ["84", "210", "126", "504"], ["84", "210", "126", "504"], 0,
  [r"Sofía ya tiene su cupo: quedan <b>3 cupos</b> para <b>9 estudiantes</b>.", r"$$\binom{9}{3} = \frac{9 \cdot 8 \cdot 7}{3 \cdot 2 \cdot 1} = 84$$"],
  r"Ignorar la condición, $\dbinom{10}{4}$ (B), elegir 4 de los 9 restantes (C), o considerar el orden, $9 \cdot 8 \cdot 7$ (D).",
  r"Si alguien <b>debe</b> estar, se le asigna su lugar y se combinan los cupos que quedan con las personas que quedan.",
  "respuesta = binomial(10 - 1, 4 - 1)",
  [(["Fijamos a Sofía", r"$3 \text{ cupos},\ 9 \text{ personas}$"], "Sofía ya está. Quedan tres cupos para los otros nueve estudiantes."),
   (["Combinamos", r"$\dbinom{9}{3} = 84$"], "Nueve por ocho por siete, dividido por seis: ochenta y cuatro equipos.")],
  "ochenta y cuatro", "Una condición obligatoria se resuelve primero: ubica a quien debe estar y combina el resto."))

L.append(P("M2", E, "Probabilidad sin reposición: dulces", "Dos dulces al azar 🍬",
  r"Una bolsa tiene <b>5 dulces de frutilla</b> y <b>3 de menta</b>. Se sacan <b>2 dulces</b> al azar, uno tras otro y <b>sin devolverlos</b>. ¿Cuál es la probabilidad de que ambos sean de frutilla?",
  [r"$\dfrac{5}{14}$", r"$\dfrac{25}{64}$", r"$\dfrac{5}{16}$", r"$\dfrac{4}{7}$"], ["5/14", "25/64", "5/16", "4/7"], 0,
  [r"Primer dulce de frutilla: $$\frac{5}{8}$$", r"Queda 1 dulce menos de frutilla y 1 menos en total: $$\frac{5}{8} \cdot \frac{4}{7} = \frac{20}{56} = \frac{5}{14}$$"],
  r"Calcular como si se devolviera el dulce, $\left(\dfrac{5}{8}\right)^2$ (B), o no restar el total, $\dfrac{5}{8} \cdot \dfrac{4}{8}$ (C).",
  r"Sin reposición, la segunda extracción cambia: se restan uno del grupo <b>y</b> uno del total.",
  "fr, men = 5, 3; respuesta = Rational(fr, fr + men)*Rational(fr - 1, fr + men - 1)",
  [(["Primera extracción", r"$\dfrac{5}{8}$"], "Al principio hay cinco de frutilla en ocho dulces."),
   (["Segunda, sin devolver", r"$\dfrac{5}{8} \cdot \dfrac{4}{7} = \dfrac{5}{14}$"], "Ahora quedan cuatro de frutilla en siete. Cinco octavos por cuatro séptimos: cinco catorceavos.")],
  "cinco catorceavos", "Si no se devuelve, baja el numerador y también el denominador. Si olvidas uno de los dos, caes en una alternativa trampa."))

L.append(P("M2", E, "Binomial: varianza", "Tiros libres 🏀",
  r"Una basquetbolista acierta cada tiro libre con probabilidad <b>0,7</b>, de forma independiente. Si lanza <b>20 tiros libres</b>, ¿cuál es la <b>varianza</b> de la cantidad de aciertos?",
  [r"4,2", "14", "6", r"0,21"], ["21/5", "14", "6", "21/100"], 0,
  [r"Es binomial con $n = 20$ y $p = 0{,}7$.", r"$$\text{Var} = n \cdot p \cdot (1 - p) = 20 \cdot 0{,}7 \cdot 0{,}3 = 4{,}2$$"],
  r"Dar la esperanza, $20 \cdot 0{,}7$ (B), calcular $20 \cdot 0{,}3$ (C), u olvidar multiplicar por $n$ (D).",
  r"Binomial: esperanza $n p$ y varianza $n p (1 - p)$.",
  "n, p = 20, Rational(7, 10); respuesta = n*p*(1 - p)",
  [(["Modelo binomial", r"$n = 20,\ p = 0{,}7$"], "Son veinte tiros independientes con la misma probabilidad: es una binomial."),
   (["Varianza", r"$20 \cdot 0{,}7 \cdot 0{,}3 = 4{,}2$"], "La varianza es ene por pe por uno menos pe: veinte por cero coma siete por cero coma tres, cuatro coma dos.")],
  "cuatro coma dos", "No confundas: la esperanza es ene por pe, catorce aciertos. La varianza agrega el factor uno menos pe."))

L.append(P("M2", E, "Función de probabilidad con constante", "Encuentra la k 🔎",
  r"Una variable aleatoria $X$ toma los valores 1, 2, 3 y 4, con $P(X = x) = k \cdot x$. ¿Cuál es $P(X \geq 3)$?",
  [r"$\dfrac{7}{10}$", r"$\dfrac{3}{10}$", r"$\dfrac{1}{2}$", "7"], ["7/10", "3/10", "1/2", "7"], 0,
  [r"Las probabilidades suman 1: $$k(1 + 2 + 3 + 4) = 10k = 1 \Rightarrow k = \frac{1}{10}$$", r"$$P(X \geq 3) = \frac{3}{10} + \frac{4}{10} = \frac{7}{10}$$"],
  r"Calcular $P(X \leq 2)$ (B), suponer valores equiprobables (C), u olvidar la $k$ (D).",
  r"En toda función de probabilidad, la <b>suma</b> de todas las probabilidades es 1.",
  "k = symbols('k'); kv = solve(Eq(sum(k*x for x in range(1, 5)), 1), k)[0]; respuesta = kv*3 + kv*4",
  [(["Suma igual a uno", r"$10k = 1 \Rightarrow k = \dfrac{1}{10}$"], "Las cuatro probabilidades deben sumar uno: k más dos k más tres k más cuatro k es diez k. Entonces k es un décimo."),
   (["Tres o cuatro", r"$\dfrac{3}{10} + \dfrac{4}{10} = \dfrac{7}{10}$"], "Mayor o igual a tres es tres décimos más cuatro décimos: siete décimos.")],
  "siete décimos", "Cuando aparece una constante desconocida, usa que todas las probabilidades suman uno."))

def finalizar(p, rnd, destino):
    orden = [i for i in range(4) if i != p["correcta"]]; rnd.shuffle(orden)
    orden.insert(destino, p["correcta"])
    nuevo = {v: k for k, v in enumerate(orden)}
    p["alternativas"] = [p["alternativas"][i] for i in orden]; p["valores"] = [p["valores"][i] for i in orden]
    p["correcta"] = nuevo[p["correcta"]]
    p["trampa"] = re.sub(r"(marcar |marcando |\()([A-D])(\)|\b)", lambda m: m.group(1) + LET[nuevo[LET.index(m.group(2))]] + m.group(3), p["trampa"])
    for k in list(p):
        if isinstance(p[k], str): p[k] = p[k].replace('\\"', '"')
    letra = LET[p["correcta"]]
    p["pizarra"] = {"pasos": [{"lineas": [l.replace("\\tfrac", "\\dfrac") for l in ls], "voz": v} for ls, v in p.pop("_pz")],
                    "cierre": {"voz": f"La respuesta correcta es la {VOZ_LET[letra]}: {p.pop('_resp')}. {p.pop('_clave_voz')} Sigue a math paes punto c, ele."}}
    return p


rnd = random.Random(20261130)
metas = [i % 4 for i in range(len(L))]; rnd.shuffle(metas)
lote = [finalizar(p, rnd, metas[i]) for i, p in enumerate(L)]
json.dump(lote, open(os.path.join(AQUI, "lote_2026-11-30.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(lote), "problemas")
