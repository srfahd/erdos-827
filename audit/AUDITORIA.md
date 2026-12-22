# Auditoría independiente de `erdos-827`

**22 de diciembre de 2026 · rama `feat/auditoria-independiente` · sobre el commit `12069dd` de `feat/circumradii`**

Este informe responde a una pregunta: de lo que afirma el repositorio sobre el
[problema 827 de Erdős](https://www.erdosproblems.com/827), ¿qué está realmente
demostrado? Las notas del repositorio no se han modificado; todo lo añadido está en
`audit/`.

## 1. Conclusión

**No se ha encontrado ningún error en ninguna de las notas auditadas.** Aun así, las
afirmaciones no tienen todas el mismo grado de certeza, y el `README.md` las presenta
todas como teoremas incondicionales. Tras la auditoría quedan en cuatro niveles:

| Nivel | Afirmación | Estado |
|---|---|---|
| A. Verificado | $n_k \ll k^{34/7+\eta}$, $\sum_R m_R^2 \ll n^{169/34+\varepsilon}$, $h(n) \gg n^{35/34-\varepsilon}$ (`incidences.md`) | Tres lecturas independientes sin objeción. Solo usa teoremas publicados. |
| A. Verificado | $n_k \gg k^2\log\log k/\log k$ (`construction.md`) | Demostración completa comprobada; la misma cota está en el trabajo de Ranbaixin. |
| A. Verificado | $n_{16}\ge 65$, $n_{25}\ge 129$, $n_{16}\ge 57$, cotas de la hipérbola ($n_5\ge 13$, …) | Replicado con código independiente en aritmética exacta. |
| B. Verificado, con reservas | $n_k \lesssim k^{1025/212}$, $h(n)\gtrsim n^{212/205}$ (`nested.md`) | Tres lecturas completas sin fallo (dos árbitros y la mía). Solo usa teoremas publicados, pero el argumento es largo (particiones anidadas, lema de caminos, equilibrado de Borsuk–Ulam) y una estimación no tiene holgura. |
| C. Condicional | $n_k \le k^{375/79+o(1)}$, $h(n)\ge n^{79/75-o(1)}$, $k^{1045/217}$, el caso $k=2$ de la Conjetura 5 de Zahl, $N^{15/11+o(1)}$ incidencias | Las deducciones están comprobadas, pero todas dependen del **teorema de comparación de `triples.md`**, una demostración no efectiva por ultraproductos que nadie ha certificado. |
| D. Condicional a fuente externa | constante $0.3089\ldots$ de la cota inferior (`projection.md`) | Depende del capítulo 2 de «Ten Advances» (OpenAI, sin arbitrar). Incondicional dentro del repositorio: $0.30437$ (`angular.md`). |

El problema 827 («determinar $n_k$») **sigue abierto**: entre $k^{2-o(1)}$ y la mejor
cota superior hay un hueco polinómico que ningún argumento del repositorio cierra.

Lo que cambia respecto al estado público (página del problema: $k^5$; foro: $k^5/\log k$)
es, con certeza alta, el exponente $34/7 \approx 4.857$; con certeza algo menor
(tres lecturas sin fallo de un argumento bastante más largo), $1025/212\approx 4.835$;
y, si el teorema de comparación es correcto,
$375/79\approx 4.747$ junto con dos resultados de geometría de incidencias que tendrían
interés propio.

## 2. Qué se hizo

1. **Dos árbitros independientes por unidad** (10 unidades, 20 informes). El primero
   reconstruye la demostración paso a paso, recalcula cada exponente con fracciones
   exactas, comprueba cada cita en la fuente e intenta romper el resultado. El segundo
   recibe el informe del primero, intenta refutar cada incidencia y revisa desde cero
   los pasos de más riesgo. Informes completos en [`unidades/`](unidades/), scripts en
   [`scripts/`](scripts/).
2. **Informe de literatura** con todas las fuentes consultadas en vivo:
   [`literatura.md`](literatura.md).
3. **Lectura propia** de toda la cadena que lleva a la cota principal: completa de
   `incidences.md`, `nested.md` (con los dos argumentos auxiliares que usa:
   `exchange.md` §1 y `filter.md` §1), `triples.md`, `neighbors.md` y `thresholds.md`,
   y de `cutting.md` §§1–2 y `visits.md` §1; y comprobaciones propias: el testigo irreducible de
   `incidences.md` §2, la cota de energía anclada y el recuento exacto en la hipérbola
   (§7 de este informe).
4. **Fase 3** (panel de escépticos sobre `triples.md`): ver §4 y [`fase3/`](fase3/).

Límites: los árbitros son modelos de lenguaje, no una verificación formal; los
teoremas citados (Sharir–Zahl, Guth, Barone–Basu, Hardt…) se comprobaron en su
enunciado e hipótesis, no se volvieron a demostrar; y solo se auditaron las notas de
las que dependen los resultados principales (unas 15 de las ~90 del repositorio).

## 3. Estado por unidad

Veredictos: `correct`, o `c.m.m.f.` = correcto salvo arreglos menores. Entre paréntesis,
la confianza que declara cada árbitro en su propia lectura.

| Unidad | Árbitro 1 | Árbitro 2 | De qué depende |
|---|---|---|---|
| [`incidences`](unidades/incidences.md) | correct (0.85) | correct (0.87) | solo teoremas publicados |
| [`nested`](unidades/nested.md) | c.m.m.f. (0.65) | c.m.m.f. (0.70) | `incidences.md` §2 |
| [`visits`](unidades/visits.md) | correct (0.85) | correct (0.87) | — (el Lema 2) |
| [`triples`](unidades/triples.md) | c.m.m.f. (0.70) | c.m.m.f. (0.70) | — |
| [`cutting`](unidades/cutting.md) | correct (0.88) | correct (0.90) | **`triples.md` Teorema 1** |
| [`curvature`](unidades/curvature.md) | c.m.m.f. (0.70) | c.m.m.f. (0.75) | `triples.md`, `nested.md` §§2–5, `visits.md` §1 |
| [`neighbors`](unidades/neighbors.md) | c.m.m.f. (0.85) | c.m.m.f. (0.87) | `cutting.md`; `visits.md` §1 si $K>1$ |
| [`thresholds`](unidades/thresholds.md) | c.m.m.f. (0.85) | c.m.m.f. (0.87) | `neighbors.md` ($s=5,\dots,8$), `nested.md` §§2–5, `incidences.md` §2 |
| [`lowerbound`](unidades/lowerbound.md) | c.m.m.f. (0.88) | c.m.m.f. (0.90) | orden: nada externo; constante: «Ten Advances» cap. 2 |
| [`finite`](unidades/finite.md) | correct (0.96) | correct (0.97) | — |

Ninguna incidencia se calificó de fatal ni de grave. Cadena de dependencias de la cota
superior:

```
incidences.md (34/7) ──► nested.md (1025/212) ──────────────┐
                                                            ├─► curvature.md (1045/217)
triples.md ──► cutting.md ──► neighbors.md ─────────────────┤
   (comparación)  (k=2 de Zahl)   (N^{15/11})               └─► thresholds.md (375/79)
visits.md §1 ───────────────────────┘
```

Notas sobre cada escalón:

- **`incidences.md`.** Todo comprobado: la tabla de dimensiones 8/6/5 con
  multiplicidades $O(1)/O(r)/O(r^2)$, el testigo irreducible (recalculado tres veces de
  forma independiente), el enunciado exacto de Sharir–Zahl Thm 1.3 y los exponentes.
  Dos familias explícitas están exactamente en la frontera de la tabla sin violarla
  (hipérbolas rectangulares; cúbicas isópticas cuando $|ab|=|cd|$).
- **`nested.md`.** Sin fallo, pero la estimación de «componentes menores» (§6) no
  tiene holgura: si la familia de fibra 0 tuviera dimensión 8 en vez de 7, o una
  multiplicidad fuera una potencia de $u$ peor, el exponente pasaría de 3. Depende por
  tanto de una frase de `incidences.md` §2 («dimensión a lo sumo siete para los grados
  2 a 5»), que es correcta.
  En mi lectura (§§1–7) he rehecho todos los exponentes —la identidad (2), el recuento
  de grupos $qLD^3$, la compatibilidad (5), el pago de fallos (6), la suma final
  $S^{-1/18}\,2^{-5u/12}(P'/S)^{11/108}$, los rangos de validez de (3) y la tabla de
  componentes menores (el corte $n^{0.287}$ frente a $n^{59/205}$)— y he comprobado la
  lógica de cada pieza: la restricción de pivotes por bandas (a lo sumo 30 excepciones
  por Bézout), la construcción de caminos por «disparo» de §4, el equilibrado con el
  Teorema 1.2 de Guth (los sucesos son abiertos y las sumas equivariantes), que cada
  ronda usa un movimiento nuevo sin romper el anidamiento de las listas, y los dos
  argumentos auxiliares (una recta no contiene pivotes admisibles; no hay componente
  circular de radio positivo). No he encontrado ningún paso incorrecto.
- **`cutting.md`, `curvature.md`, `neighbors.md`, `thresholds.md`.** Son reducciones
  correctas. `thresholds.md` no añade geometría nueva: es contabilidad de exponentes
  sobre `neighbors.md` y `nested.md`. Usa el Teorema 1 de `neighbors.md` siempre en su
  rama $K>1$ y también para familias de dimensión 7, 6 y 5 (cónicas, cúbicas,
  cuárticas y quínticas), no solo para séxticas.
  En mi lectura de `neighbors.md` y `thresholds.md` he rehecho todos los pasos y
  exponentes: bloques de tres marcas y pares usados; etiquetas tangentes (dos bloques
  con un par común caen en el mismo sector, por la alternancia de signos en cruces
  simples); el recuento local $O(q+pq^{2/3})$; el balance (4) en las ramas $K=1$ y
  $K>1$; y en `thresholds.md` las dos identidades (2), los tres exponentes
  $769/270$, $214/75$, $3859/1350$ de las componentes menores, los rangos de validez
  y la suma de Hölder $S^{-3/59}2^{-25u/59}(P'/S)^{19/177}$. Todo cuadra. Para
  familias que ya se cortan a lo sumo dos veces (círculos), el núcleo de
  `neighbors.md` reproduce el exponente clásico $r^{6/11}w^{9/11}$ de Aronov–Sharir
  con otra demostración, lo que da confianza en la reducción.
- **Cota inferior.** El orden $k^2\log\log k/\log k$ está demostrado de forma completa
  en `construction.md`. La constante $0.3089$ necesita, además de «Ten Advances», una
  fórmula cerrada de factores isoescalares (Kravchuk/Gould) para un número arbitrario
  de filas que ninguna de las fuentes citadas demuestra; los árbitros la comprobaron
  por fuerza bruta hasta $r\le 3$ (con $r\le3$ la constante es $0.3089079$).

## 4. El eslabón crítico: el teorema de comparación (`triples.md`)

**Enunciado.** Para todo $D,k$ existe $C(D,k)$ tal que, para todo polinomio real
$H(x,y,y',y'')$ de grado $\le k$, cada rama regular $y=f(x)$ de una curva de grado
$\le D$ se puede cortar en a lo sumo $C(D,k)$ puntos (que dependen solo de $f$ y $H$)
de modo que en cada trozo el 2-jet queda en una componente conexa de $\{H\ne0\}$ o
dentro de $\{H=0\}$, y dos trozos con tres puntos comunes tienen la misma etiqueta.

**Por qué importa.** De él salen `cutting.md` (caso $k=2$ de la
[Conjetura 5 de Zahl](https://arxiv.org/abs/1807.06580), abierta en la literatura para
todo $k\ge2$), `neighbors.md` ($N^{15/11+o(1)}$ para curvas de cualquier grado fijo,
que mejoraría Sharir–Zahl para $s\ge4$) y, con ello, $375/79$. Es un resultado mucho
más fuerte que el propio avance en el problema 827.

**Qué se ha comprobado.**

- Dos árbitros reconstruyeron la demostración línea a línea, incluidas las partes más
  densas (lema del camino de §4 y §6 completo), y no hallaron ningún hueco que exija
  una idea nueva; solo cuestiones de exposición.
- Lectura propia completa de `triples.md` (§§1–6) y de `cutting.md` (§§1–2),
  reconstruyendo cada paso: la reducción por compacidad, el tipo común del primer jet,
  la función separadora $R$, los dos hechos de §2 y la dicotomía aditivo/multiplicativo,
  la comparación de perfiles de §3, el lema del camino y la linealización (2), los dos
  tests, los casos de perfiles constantes, centros comunes (raíces reales, complejas y
  doble) y todo §6 (relaciones (3)–(6), estimaciones de la secante y los tres corchetes
  de Riccati). No he encontrado ningún paso incorrecto. La deducción de `cutting.md`
  a partir del teorema (lema de la pared con la perturbación $f\pm eq$ y recursión con
  exponente $b^{4-3\alpha}$) también es correcta. Sigue siendo una lectura, no una
  certificación: las cuestiones de uniformidad (infinitesimales puntuales frente a
  uniformes) las he aceptado donde los árbitros indican cómo completarlas.
- El enunciado es coherente con lo conocido: el análogo de primer jet reproduce el
  $N^{3/2}$ de Sharir–Zahl y respeta la cota inferior $\Omega(N^{4/3})$; para
  $H=y''+y$, para paredes lineales y para paredes que dependen solo de $(y',y'')$ el
  enunciado se demuestra a mano; ninguna construcción reticular supera las cotas de
  incidencias que se deducen.

**Riesgo residual.** La demostración es un esbozo no estándar de unas 600 líneas, no
efectivo (no da ninguna cota para $C(D,k)$), escrito y revisado solo por sistemas de
IA. Los propios árbitros, que no encontraron fallos, cifran en torno a 0.2–0.3 su
confianza en que los teoremas que dependen de él estén realmente demostrados. Mi
estimación tras reconstruirlo entero es bastante más alta (el mecanismo es coherente y
cada paso que he rehecho cierra), pero un argumento de este tipo no debe darse por
establecido sin que lo revise un especialista o se formalice.

**Fase 3 (panel de escépticos).** Cinco lecturas hostiles de `triples.md`, cada una
con una lente distinta: lógica e higiene no estándar; linealización y casos de la misma
escala (§§4–5); escalas y §6; cazador de contraejemplos (enunciados primero); y
demostración estándar, sin ultraproductos, de casos modelo. Informes en
[`fase3/`](fase3/).

- *Demostración estándar de casos modelo* ([`fase3/estandar.md`](fase3/estandar.md)):
  terminada, **sin fallo** (credencia 0.82 en el enunciado, 0.70 en la demostración
  escrita). Demuestra el enunciado por análisis ordinario, con reglas de corte
  explícitas, para todas las paredes lineales homogéneas (cortes en los ceros de $f$ y
  de $H(j^2f)$; vale para funciones $C^2$ cualesquiera), coeficientes constantes,
  paredes de Euler, paredes autónomas, paredes independientes de $y$ y paredes
  $y''+\omega^2y=c(x)$ sin solución algebraica (cortes en $\operatorname{Re}\rho+j/\omega$).
  Este último caso es el régimen «solución aproximada a todos los órdenes», el más
  delicado, y la demostración estándar usa exactamente el mecanismo del Test 2 de la
  nota. No completó las paredes no lineales no autónomas ni los coeficientes
  polinómicos generales. Conclusión de la comparación: en ningún régimen hizo falta un
  corte que no fuera definible a partir de una sola gráfica y de $H$. He comprobado a
  mano sus lemas de Sturm y los Teoremas A, B y D, y he vuelto a ejecutar sus scripts.
  Observaciones nuevas, todas menores: la demostración prueba algo más fuerte que el
  enunciado (los 2-jets de dos trozos con tres puntos comunes tienen el mismo tipo
  sobre el cuerpo de parámetros; $H$ solo sirve para definir etiquetas); y la constante
  $C(D,k)$ que sale del mecanismo es al menos superexponencial en el grado (el umbral
  cuantitativo del Test 2 es $\le 1/m!$), así que nada apoya una cota polinómica.
- *Las otras cuatro lentes y los dos complementos* se interrumpieron por un corte de
  red tras unos 45 minutos y se han relanzado partiendo de sus notas. Lo que dejaron
  escrito antes del corte: la lente lógica había verificado sus cinco puntos
  (argumento de compacidad escrito por completo, uso exclusivo de parámetros propios
  de cada gráfica, objetos internos frente a externos, definibilidad de etiquetas,
  coincidencia entre lo demostrado y lo usado en `cutting.md`) con el resultado «sin
  fallo»; la de linealización había verificado el lema del camino, los dos tests y
  toda la §5. _Sus informes finales, y los de escalas y del cazador, se añadirán aquí._

**Recomendación.** Mientras no haya una verificación experta o formal de `triples.md`,
enunciar como condicionales todos los resultados del nivel C y presentar $34/7$ (y,
con la salvedad indicada, $1025/212$) como las cotas establecidas.

## 5. Literatura

Detalle en [`literatura.md`](literatura.md). Lo esencial:

- **Todas las referencias de arXiv del repositorio existen** (32 identificadores,
  incluidos los `2611.*` y `2612.*`) y dicen lo que se les atribuye. Dos excepciones:
  `2612.02192` no es de arXiv sino de hexagonmath.org (preprint de Gu, generado por IA
  y sin revisar; en arXiv ese identificador es otro artículo); y `1401.4851` es
  Henning–Löwenstein, citado como si fuera el teorema de Chvátal–McDiarmid.
- **Estado público del 827:** la página principal registra $k^5$; el foro,
  $k^5/\log k$ (arXiv 1505.05170, con demostración solo esbozada y no publicada) y
  $n_4=7$; la cota inferior $k^2\log\log k/\log k$ es de Ranbaixin (GitHub, 16-12-2026).
  La demostración publicada de $n_5\le 37$ tiene un hueco real, señalado también por
  terceros; el repositorio no la usa.
- **Conjetura 5 de Zahl:** sin ningún caso demostrado con $k\ge2$. Novedades de
  diciembre de 2026 (Chan–Zheng, Suk–Zhou) tratan círculos, parábolas y
  pseudo-círculos con $k=1$.

## 6. Cambios recomendados antes de publicar o enviar

Por orden de importancia:

1. **`README.md`, `SUBMISSION.md`, `thresholds.md`, `neighbors.md`, `curvature.md`,
   `cutting.md`:** enunciar los teoremas como condicionales al Teorema 1 de
   `triples.md` (o a una hipótesis de corte $C(\alpha)$: «$N$ curvas se cortan en
   $N^{\alpha+\varepsilon}$ puntos en arcos que se cortan a lo sumo dos veces»; con
   $\alpha=3/2$, incondicional, `neighbors.md` devuelve exactamente Sharir–Zahl).
2. **`neighbors.md`:** separar el núcleo incondicional (familias que ya se cortan a lo
   sumo dos veces: $I\lesssim r+w+(rw)^{2/3}+r^{6/11}w^{9/11}$) de lo condicional.
3. **`thresholds.md`:** decir que el Teorema 1 de `neighbors.md` se usa en la rama
   $K>1$ y para $s=5,6,7$ además de $s=8$.
4. **`triples.md`:** escribir el lema del camino (§4) como enunciado aparte con
   demostración completa; dar la definición interna de $a,b$; justificar la cota
   uniforme $c_p$ de §6 (el script solo comprueba una desigualdad más débil); añadir el
   caso $r=1$; citar una fuente para cuerpos reales cerrados (las notas de Coste solo
   tratan $\mathbb R$) o decir que se trabaja en una ultrapotencia de $\mathbb R$;
   enunciar lo que realmente se demuestra (igualdad de tipos del 2-jet sobre $A$, con
   $R$ una función definible cualquiera, no necesariamente raíz de $H$); y en el Test 2
   usar una ventana unilateral dentro del lóbulo, que evita las ampliaciones de $I$.
5. **`projection.md`:** enunciar la constante $0.3089$ como condicional a los
   enunciados concretos de «Ten Advances» (incluidos Prop. 6.1, Lema 7.1 y Lema A.1) o
   dar la constante por niveles: $0.30437$ (elemental), $0.30760$ (una fila), …
6. **`nested.md` §6 y `curvature.md` §4:** citar explícitamente el enunciado de
   `incidences.md` §2 del que dependen (dimensión 7) y corregir la tabla de
   `visits.md` §3, que lista $(8,0)$.
7. **Citas:** enlazar `erdosproblems.com/827` en lugar del rastreador de terceros;
   citar Guth Thm 0.3 (o AAEZ Prop. 2.5) donde hace falta «corta» en vez de «cruza»;
   corregir `2612.02192` y `1401.4851`; añadir atribuciones (Moreno Ruiz para los
   valores $k=6..10$ de la hipérbola; sallerk para los cubos proyectados).
8. **Scripts:** describir `experiments/*.py` de las notas C como comprobaciones
   aritméticas, no como verificación de los teoremas; en `moreno.py` usar OR bit a bit.
9. **`overview.md`** todavía anuncia $34/7$ mientras el `README.md` anuncia $375/79$.

La lista completa, con ubicación y texto sugerido para cada punto, está en los informes
por unidad.

## 7. Observaciones adicionales

Detalle en [`energia-anclada.md`](energia-anclada.md).

- **Energía anclada.** Con $m_\rho(x)$ el número de pares $\{a,b\}$ con
  $R(xab)=\rho$, se tiene $\sum_x\sum_\rho m_\rho(x)^2 \ll n^{4-1/34+\varepsilon}$.
  Se deduce ya de `pivots.md` (Teorema 1 con $u=n^{5/17}$ y los recuentos de curvas
  ricas de `incidences.md` §3); aquí se da una demostración más directa: cada clase de
  radio en cada pivote ocupa a lo sumo
  $O(D^3)$ productos de celdas, sin radios excepcionales ni factor logarítmico. En
  consecuencia los conflictos de cinco puntos son $\ll n^{4-1/34+\varepsilon}$ y al
  menos la mitad de los puntos ven $\gg n^{35/34-\varepsilon}$ radios distintos.
- **Cota inferior para conflictos de cinco puntos.** El conjunto
  $\{\pm(2^k,2^{-k}) : 1\le k\le n/2\}$ está en posición general y tiene exactamente
  $n(n-2)(n-4)/4$ conflictos de cinco puntos (comprobado por fuerza bruta exacta para
  $n\le16$ y con dos huellas modulares hasta $n=400$). El orden real está, pues, entre
  $n^3$ y $n^{4-1/34}$; todos los experimentos apuntan a $n^{3+o(1)}$.
- **Un solo pivote.** La inversión en $x$ convierte $R(xab)$ en
  $1/(2\,\mathrm{dist}(x,\text{recta }a^*b^*))$: los radios anclados son distancias de
  un punto a las rectas generadas por un conjunto. La cota trivial se alcanza en cuanto
  se elimina cualquiera de las dos condiciones de posición general, así que ningún
  argumento ciego a ellas puede mejorarla.
- **Límite del método.** Con este esquema de celdas, ni siquiera una cota de
  incidencias de tipo Szemerédi–Trotter bajaría la energía anclada de $n^{15/4}$.
