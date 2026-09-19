# Surtido de Ejercicio

## División y Conquista

1. Recordamos que la secuencia de Fibonacci está definida como $F (0) = F (1) = 1 y F (n) = F (n − 1) + F (n − 2)$ en otro caso. Ahora bien, existe la siguiente equivalencia (por fuera de los casos base), con $k = ⌊ \frac{n}{2} ⌋$ (parte entera de la mitad de n):

$F (n) = F (k) · (2F (k + 1) − F (k))$ si n es par,

$F (n) = F (k + 1) + F (k)$ si n es impar.
Usando esto, implementar un algoritmo que, utilizando división y conquista permita obtener el n-ésimo número de la secuencia de
Fibonacci en O(log n). Justificar adecuadamente la complejidad del algoritmo implementado.
Ayudas:
Considerá hacer que la función recursiva devuelva tanto F (n) como F (n + 1).
Recordá que si n es par, entonces el valor de k es igual tanto para n como para n + 1, y que si n es impar, entonces el valor de k es
igual tanto para n como para n − 1, y que la definición de la secuencia de Fibonacci sigue valiendo (F (i) = F (i − 1) + F (i − 2)).

2. Tenemos un grafo representado con una matriz de adyacencia A. Dicha matriz tiene únicamente unos y ceros (según si dos vértices
son adyacentes, o no). Implementar un algoritmo de división y conquista que, dada la matriz A y un valor k, devuelva la cantidad
de caminos de longitud k que hay en el grafo correspondiente. Analizar y justificar detalladamente la complejidad del algoritmo
implementado. Tener mucho cuidado al analizar la complejidad; es probable que no puedas aplicar el teorema maestro. En dicho
caso, como parte del análisis de la complejidad, explicar por qué no es aplicable el teorema (nuevamente, es probable que no puedas
aplicarlo).
Recomendamos recordar que:
$A^{m} [i] [j]$ nos dice la cantidad de caminos de longitud m que hay entre i y j.


Que la multiplicación de matrices se puede considerar como una operación que consume O nlog2 7 , siendo n la dimensión de
la matriz (cuadrada). Si bien este algoritmo es de división y conquista, no se pide ni es de interés que implementen nada al
respecto de esto. Suponé que está disponible la función multiplicar_matrices(A, B).

3. Supongamos que contamos con un árbol binario completo. Cada nodo del árbol tiene un valor xi . Todos los xi son valores diferentes.
Definimos que un nodo v es mínimo local del árbol si su valor es menor al valor de los nodos a los que se conecta (es decir, los hijos
que tenga y su padre, si tiene). Implementar un algoritmo por división y conquista que obtenga algún mínimo local del árbol en
O(log n). Justificar apropiadamente la complejidad del algoritmo implementado.

Considerar que el árbol tiene en su estructura el nombre del nodo, su valor, y las referencias a sus hijos izquierdo y derecho.

4. Implementar una función que, dado un arreglo ordenado y sin repetidos de valores enteros no negativos, obtenga el mínimo valor que no se encuentre en el arreglo. Indicar y justificar adecuadamente la complejidad del algoritmo.

Por ejemplo:
```python
minimoExcluido([0, 1, 5]) --> 2
minimoExcluido([1, 3, 5]) --> 0
minimoExcluido([0, 1, 2, 3, 4, 5]) --> 6
minimoExcluido([0, 1, 2, 3, 4, 5, 1234567]) --> 6
```

5. Dado un arreglo de enteros ordenado, un elemento y un valor entero k, implementar una función que, usando división
y conquista, encuentre los k valores del arreglo más cercanos al elemento en cuestión (que bien podría estar en el
arreglo, o no). La complejidad de la función implementada debe ser menor a O(n), suponiendo que k < n. Justificar
adecuadamente la complejidad del algoritmo implementado.

6. Resolver el problema de Osvaldo (ejercicio 7 PD) pero por división y conquista. Indicar y justificar adecuadamente la
complejidad del algoritmo implementado. Es probable que la complejidad de ambas soluciones no quede igual, no te
estreses por ello.

7. Contamos con una lista de n coordenadas satelitales (latitud-longitud) que conforman un polígono convexo, ordenadas
en sentido antihorario. Queremos mostrar toda el área interior del polígono con el mayor tamaño posible en nuestra
pantalla rectangular de la computadora. El programa que muestra el mapa acepta como parámetros 2 coordenadas para
construir el rectángulo a mostrar: los correspondientes a los límites inferior izquierdo y superior derecho, tal que toda
la imagen quede dentro de los límites. Implementar un algoritmo que resuelva el problema con complejidad O(log n).
Justificar adecuadamente la complejidad del algoritmo implementado.

8. Implementar un algoritmo potencia(b, n) que nos devuelva el resultado de bn en tiempo O(log n). Justificar
adecuadamente la complejidad del algoritmo implementado. Ayuda: recordar propiedades matemáticas de la potencia.
Por ejemplo, que $a^h · a^k = a^{h+k}$ .

9. Un algoritmo sencillo para multiplicar matrices de n × n demora O(n3 ). El algoritmo de Strassen (que utiliza División y
Conquista) lo hace en O(nlog2 7 ). La profesora Manterola quiere implementar un algoritmo de División y Conquista que
sea aún más veloz, donde divida al problema en A subproblemas de tamaño de n8 , y que juntar las soluciones parciales
sea O(n2 ). ¿Cuál es el máximo A para que el orden del algoritmo sea menor que el del algoritmo de Strassen? Justificar.

10. Implementar un algoritmo que, por división y conquista, dado un arreglo de n números enteros devuelva true o false
según si existe algún elemento que aparezca más de dos tercios de las veces. El algoritmo debe ser O(n). Justificar la
complejidad del algoritmo implementado.

11. Todos los años la asociación de Tiro con Arco profesional realiza una preclasificación de los n jugadores que terminaron
en las mejores posiciones del ranking para un evento exclusivo. En la tarjeta de invitación quieren adjuntar el número de
posición en la que está actualmente y a cuántos rivales invitados logró superar en el ranking, en comparación al ranking
del año pasado. Contamos con un listado que tiene el nombre del jugador y la posición del ranking del año pasado
ordenado por el ranking actual. Implementar un algoritmo que dada la lista mencionada, devuelva (por ejemplo, en un
diccionario) a cuántos rivales ha superado cada uno de los invitados. Para realizar esto de forma eficiente, recomendamos
utilizar División y Conquista.

Ejemplo: LISTA: [(A, 3), (B, 4), (C, 2), (D, 8), (E, 6), (F, 5)]. Se puede ver que el jugador A pasó del
3er lugar al 1er lugar, superando al jugador C. El jugador B llegó al segundo lugar y superó al jugador C. El jugador C
no logró superar a ninguno de los invitados (si bien se encuentra en la tercera posición, ya tenía el año anterior mejor
clasificación que el resto de invitados, por tanto no logró superar a ninguno), etc. . .

12. 16 de PD con D&C.

## Greedy

1. Planteamos otra variante del problema de interval scheduling. Tenemos una secuencia de charlas a dar con horario de inicio y fin
(fin > inicio). En este caso, queremos dar todas las charlas, por lo que necesitaremos más de un auditorio/aula para darlas, y que
no hayan solapamientos. Nos interesa minimizar cantidad de aulas que necesitamos para dar todas las charlas, de tal forma que en
una misma aula no hayan dos charlas que se solapen entre sí. Implementar un algoritmo que devuelva la conformación de estas aulas.
Este problema puede resolverse de forma óptima, y se espera que así se resuelva. ¿El algoritmo da siempre la solución óptima? Si lo
hace, justificar. Si no lo es, dar un contraejemplo. Justificar por qué es un algoritmo Greedy. Indicar y justificar la complejidad.

2. Analicemos la siguiente variante del problema de scheduling que vimos en clase. Tenemos un procesador que puede operar 24 horas
al día, todos los días. Tenemos diferentes tareas, donde cada una tiene un horario de inicio y fin fijos. Si se decide realizar una
determinada tarea, esta se realiza todos los días. Considerar que algunos trabajos pueden empezar antes de la medianoche y terminar
luego de medianoche, y he aquí la diferencia con el problema de scheduling que vimos en clase.
Dada una lista de n tareas, implementar un algoritmo greedy que nos devuelva el listado de mayor cantidad de tareas que se
puedan realizar, considerando que el procesador solo puede ejecutar una tarea en un determinado momento. Indicar y justificar
la complejidad del algoritmo. Justificar por qué es un algoritmo Greedy. ¿El algoritmo da siempre la solución óptima? Si lo hace,
justificar, si no dar un contraejemplo.
Por ejemplo, si tenemos las tareas definidas por los siguientes intervalos:
(6 P.M., 6 A.M.), (9 P.M., 4 A.M.), (3 A.M., 2 P.M.), (1 P.M., 7 P.M.)
La solución óptima sería elegir el trabajo de (9 P.M., 4 A.M.) y el de (1P.M., 7 P.M.).

3. El explorador Roberto se embarcó en una misión para encontrar el legendario Templo de los Vientos. En el vasto desierto, hay oasis
donde puede recoger provisiones esenciales como agua y comida. Cada oasis tiene recursos limitados. Sin suficientes provisiones,
Roberto no podrá cruzar el desierto. Sólo vamos a considerar el hecho de tener k cantidad de provisiones (no si son una cosa u otra).
Implementar un algoritmo greedy que permita a Roberto llegar al templo con la menor cantidad de paradas posibles en los oasis.
Indicar y justificar la complejidad del algoritmo. Justificar por qué es un algoritmo Greedy. ¿El algoritmo da siempre la solución
óptima? Si lo hace, justificar, si no dar un contraejemplo. Datos que se reciben:
* Una lista de n elementos que nos indica cuántas provisiones (en cantidad) se pueden conseguir en cada uno de los n oasis.
* Una lista con las distancias del inicio de la travesía al primer oasis, del primero al segundo, del segundo al tercero, y así hasta el
final de la travesía (la lista tiene n + 2 elementos).
* La cantidad de provisiones iniciales de Roberto.
* Una constante KM_PROVISION que indica cuántas provisiones se debe consumir para caminar un KM.

4. El famoso ladrón Francesco Rizzoli (hermano del “árbitro” de la final del 2014), ha decidido hacer un atraco a un laboratorio farmacéutico. Allí puede robarse diferentes fármacos que se están estudiando (en formato líquido). Tiene un catálogo del valor de cada fármaco, que puede vender en el mercado negro. De cada fármaco hay una diferente cantidad disponible (medible en ml). Rizzoli sólo tiene posibilidad en su equipo de llevarse como máximo L ml en fármacos. Lo bueno es que sabe que puede fraccionar y poner proporciones de los fármacos; y en ese caso lo vendería en su valor proporcional.

Implementar un algoritmo greedy que obtenga los fármacos (y cantidades) que Rizzoli debe robarse para obtener la máxima ganancia posible (el algoritmo debe ser óptimo, en esta familia no se aceptan los robos a medias). Justificar por qué el algoritmo propuesto es Greedy y por qué es, en efecto, óptimo. Indicar y justificar la complejidad del algoritmo implementado.

5. Dado un grafo sin ciclos (un bosque, el cual es necesariamente bipartito), implementar un algoritmo greedy que obtenga el
matching máximo. Es decir, el subconjunto máximo de aristas tal que ninguna arista comparta vértice entre sí.

Indicar y justificar la complejidad del algoritmo. El análisis de la complejidad debe estar completo. Justificar por qué es un
algoritmo Greedy. ¿El algoritmo da siempre la solución óptima? Si lo hace, justificar, si no dar un contraejemplo.

6. Dada una expresión representada por una cadena con aperturas y cierres de paréntesis, es sencillo implementar un
algoritmo que, utilizando una pila, determine si la expresión se encuentra balanceada, o no (esto es un algoritmo sencillo
de la materia anterior). Por ejemplo, la secuencia ()(), se encuentra balanceada, así como (()) también lo está, pero
((), no lo está, ni )()(. Implementar un algoritmo greedy que reciba una cadena y determine el largo del prefijo
balanceado más largo (es decir, el largo de la subsecuencia balanceada más larga que sí o sí comienza en el inicio de
la cadena). Indicar y justificar la complejidad del algoritmo. Indicar por qué se trata, en efecto, de un algoritmo greedy.
El algoritmo, ¿es óptimo? si lo es, justificar brevemente, sino dar un contraejemplo.

Ejemplo: para ()())(())()((), la respuesta es 4.

7. Imaginá que estamos organizando un torneo de guardias en un castillo. El castillo tiene un suelo dividido en una
cuadrícula de tamaño n x m, y cada celda puede estar ocupada por un guardia o estar vacía. Los guardias tienen la
habilidad de vigilar todas las celdas adyacentes a su posición, incluidas las diagonales, es decir, pueden ver las celdas
vecinas que están justo al lado, arriba, abajo, a la izquierda, a la derecha o en las esquinas.

Se nos pide colocar la mayor cantidad posible de guardias en el castillo sin que ninguno pueda vigilar a otro. Esto
significa que no podemos colocar dos guardias en celdas adyacentes, ya que estarían vigilándose mutuamente.

Implementar un algoritmo **greedy** que permita colocar el mayor número posible de guardias en el castillo sin que se
vigilen entre sí. Indicar y justificar la complejidad del algoritmo. Indicar por qué se trata, en efecto, de un algoritmo
greedy. El algorimto, ¿es óptimo? si lo es, justificar brevemente, sino dar un contraejemplo.

8. Tati empezó a trabajar en un laboratorio químico, donde trabaja con compuestos que se vaporizan o subliman muy
rápidamente, por lo que suelen estar almacenados en congeladores. ¿El problema? Su predecesora, Nerea, tenía un
único trabajo y lo hizo mal: en vez de almacenar todos los compuestos en un único congelador, guardó cada compuesto
en un congelador por separado.
La empresa no puede sostener un costo tan elevado, y deben deshacerse de todos los congeladores (salvo 1). Esto se
resuelve tan simple como pasar todos los compuestos a un único congelador, pero desde el momento que uno de estos se
abre, se empieza a perder contenido de los compuestos que lleva dentro porque se vuelven gas, y desean minimizar las
pérdidas que esto produzca. Lo que se puede hacer es, en una unidad de tiempo, abrir dos congeladores A y B, y mover
todo lo que haya en el congelador A al B. Se perderá en el medio el equivalente de lo que pierde cada componente por
unidad de tiempo (dato conocido para cada uno). Se puede seleccionar cualquier par de congeladores para hacer lo
antes mencionado. Ejemplo: si tengo el congelador A con el compuesto c1 que pierde 5 por unidad de tiempo, y el
congelador B con el compuesto c2 que pierde 3 por unidad de tiempo, mover lo del congelado A al B nos implica una
pérdida de 5 + 3 = 8. Si ahora movemos lo que hay en el congelador B al congelador C (que tiene los componentes c3 ,
c4 y c5 con pérdidas de 7, 4 y 1 respectivamente), el costo de ese movimiento será 5 + 3 + 7 + 4 + 1 = 20, lo cual se
suma, obviamente, a cualquier otra pérdida anterior antes incurrida.

Implementar un algoritmo **greedy** que obtenga el mínimo de pérdida que se puede lograr para terminar con un único
congelador. A fines del parcial no es necesario indicar cómo es este proceso, sólo el valor final. Indicar y justificar la
complejidad del algoritmo. Justificar por qué el algoritmo implementado es, en efecto, un algoritmo greedy. ¿Es el
algoritmo implementado óptimo? Si es, dar una breve explicación, si no lo es dar un contraejemplo.

9. Implementar un algoritmo greedy que permita obtener el mínimo del problema del viajante: dado un Grafo pesado G y
un vértice de inicio v, obtener el camino de menor costo que lleve a un viajante desde v hacia cada uno de los vértices
del grafo, pasando por cada uno de ellos una única vez, y volviendo nuevamente al origen. Se puede asumir que el grafo
es completo. Indicar y justificar la complejidad del algoritmo implementado.

¿El algoritmo obtiene siempre la solución óptima? Si es así, justificar detalladamente, sino dar un contraejemplo. Indicar
y justificar la complejidad del algoritmo implementado. Justificar por qué se trata de un algoritmo greedy.

10. Implementar un algoritmo greedy que permita obtener el Independent Set máximo (es decir, que contenga la mayor
cantidad de vértices) para el caso de un árbol (en el contexto de teoría de grafos, no un árbol binario). Indicar y
justificar la complejidad del algoritmo implementado. Justificar por qué se trata de un algoritmo greedy. Indicar si el
algoritmo siempre da solución óptima. Si lo es, explicar detalladamente, sino dar un contraejemplo.

11. Tenemos un listado de proyectos a realizar, que tienen tiempo de inicio y tiempo de finalización. Contamos además con K equipos que
pueden realizar los proyectos. Cada proyecto puede estar asignado a un único equipo (o ninguno, si no se realiza). No hay distinción
entre los equipos (todos pueden realizar todos los proyectos). Un mismo equipo no puede estar trabajando en dos proyectos a la
vez, aunque varios equipos pueden estar trabajando en proyectos diferentes en simultáneo sin problemas. Implementar un algoritmo
greedy que determine la asignación de proyectos a los diferentes equipos, de tal manera que se maximice la cantidad de proyectos a
realizar. Indicar y justificar la complejidad del algoritmo implementado. Indicar por qué se trata, en efecto, de un algoritmo greedy.

El algoritmo, ¿es óptimo? si lo es, justificar brevemente, sino dar un contraejemplo (es muy probable que el algoritmo NO sea óptimo,
así que pensar bien por un contraejemplo antes de decir que lo es).

12. Implementar un algoritmo Greedy que busque aproximar la solución óptima al problema del mínimo Vertex Cover:
dado un grafo, obtener el mínimo Vertex Cover del mismo. Indicar la complejidad del algoritmo implementado, dar un
contraejemplo para el algoritmo implementado y justificar por qué el algoritmo implementado es un algoritmo **greedy**.

13. Implementar un algoritmo **greedy** que permita obtener el Dominating Set mínimo (es decir, que contenga la menor
cantidad de vértices) para el caso de un árbol (en el contexto de teoría de grafos, no un árbol binario). Indicar y
justificar la complejidad del algoritmo implementado. Justificar por qué se trata de un algoritmo greedy. Indicar si el
algoritmo siempre da solución óptima. Si lo es, explicar detalladamente, sino dar un contraejemplo.

14. El K-core de un grafo es el subgrafo del mismo en el cuál todos los vértices tienen grados mayor o igual a K. Implementar
un algoritmo greedy que dado un grafo y un valor K devuelva el K-core del grafo (es decir, el subgrafo en el cuál todos
los vértices involucrados tienen grado mayor o igual a K, en dicho subgrafo). Indicar y justificar la complejidad del
algoritmo implementado. Justificar por qué se trata de un algoritmo **greedy**.

## Backtracking

1. Implementar un algoritmo que, dado un grafo no dirigido, obtenga el clique de mayor tamaño dentro del mismo (utilizando backtracking).

2. Recordamos el problema de Interval Scheduling: Dado un conjunto de charlas a dar, con un horario de inicio y fin cada una, determinar
la máxima cantidad de charlas a dar de tal forma que no haya solapamiento de horarios entre ninguna de las elegidas (devolviendo
las charlas que logran esto). Resolver el problema de Interval Scheduling utilizando backtracking.

3. El problema conocido como Feedback Edge Set (FES) (cómo problema de optimización) indica: Dado un grafo dirigido, obtener la
menor cantidad de aristas a eliminar de dicho grafo de tal manera que el grafo quede acíclico.

Implementar un algoritmo que, por backtracking, resuelva el problema. Podés considerar que existe una función tiene_ciclo(grafo,
vértices) que devuelve true si el grafo tiene algún ciclo en la componente débilmente conexa definida por los vértices pasados por
parámetro, y también la función componentes_debilmente_conexas(grafo, vertices) que devuelve una lista de listas, cada una
con una componente débilmente conexa del grafo entre los vértices definidos por parámetro.

4. Un PathSelection de un grafo dirigido G y un conjunto de caminos P1 , P2 , ..., Pc , es un subconjunto de dichos caminos tal que
ninguno de ellos compartan ningún nodo entre sí. Implementar un algoritmo que dado obtenga el P athSelection más grande
posible de un Grafo y un conjunto de caminos dado. Obviamente, implementarlo con un algoritmo por bactracking (si te sale
hacerlo polinomial con otra técnica, te aseguramos el 10 en la materia, pero no te prometemos darte nada del millón de dólares).

5. Resolver, utilizando backtracking, el problema de la mochila con cantidades mínimas. Este tiene el mismo planteo al
original pero además cuenta con un parámetro K, donde además de las condiciones impuestas para el problema original,
se deben utilizar al menos K elementos. Es decir, el planteo completo es: Dados n elementos de valores v1 , v2 , ..., vn
con pesos p1 , p2 , ..., pn , y valores W y K, encontrar el subconjunto de al menos K elementos, cuya suma de valor sea
máxima y cuyo peso no exceda el valor de W .

6. Implementar un algoritmo que, utilizando backtracking, resuelva el problema del cambio (obtener la forma de dar
cambio en la mínima cantidad de monedas) con una nueva restricción: no se tiene una cantidad indefinida de cada
moneda, sino una cantidad específica (y esto hace que pueda no haber solución). Suponer que la función a invocar
es cambio(n, monedas, cantidad_x_monedas), donde n sea el valor a devolver en cambio, monedas sea una lista
ordenada de los valores de las monedas, y cantidad_x_monedas un diccionario.

7. Implementar un algoritmo que dado un grafo no dirigido y conexo, un vértice v y otro w, determine la cantidad
máxima de caminos disjuntos, y cómo son, que conectan a v con w. Indicar y justificar la complejidad del algoritmo
implementado.

8. Implementar un algoritmo que reciba un Grafo y un número k y devuelva un dominating set de dicho grafo de a lo
sumo k vértices (si existe).

9. Resolver 11 de greedy con BT.

10. Implementar un algoritmo que (por backtracking) dado un grafo no dirigido en el que sus vértices tienen valores positivos,
permita obtener el Dominating Set de suma mínima. Es decir, aquel dominating set en el cual la suma de todos los
valores de los vértices sea mínima (no es importante que la cantidad de vértices del set sea mínima). Por simplicidad,
considerar que el grafo es conexo.

11. Resolver, utilizando backtracking, el problema de la mochila con cantidades mínimas. Este tiene el mismo planteo al
original pero además cuenta con un parámetro K, donde además de las condiciones impuestas para el problema original,
se deben utilizar al menos K elementos. Es decir, el planteo completo es: Dados n elementos de valores v1 , v2 , ..., vn
con pesos p1 , p2 , ..., pn , y valores W y K, encontrar el subconjunto de al menos K elementos, cuya suma de valor sea
máxima y cuyo peso no exceda el valor de W .

## Programación Dinámica

1. Patricio es el hermano de Juan (sí, el vago), y tiene una filosofía muy parecida a la de él. El problema es que la lleva a un extremo: no le interesa en lo más mínimo el dinero. Si fuera por Patricio, no agarraría la pala ningún día de su vida pero, por mala suerte, la vida no es tan sencilla. Su jefe ya le ha llamado la atención, por lo que sabe que no puede estar dos días seguidos sin trabajar. Tiene
un arreglo de n valores, donde el elemento i indica el esfuerzo de trabajar el día i (cada día demanda un esfuerzo diferente). Patricio
puede elegir trabajar un día, o no trabajar.
Implementar un algoritmo que, por programación dinámica, obtenga el mínimo esfuerzo total (suma de esfuerzos) a trabajar en el
período de n días, con la restricción que Patricio no puede estar dos días seguidos sin trabajar. También escribir el algoritmo que
permita reconstruir la solución. Indicar y justificar la complejidad del algoritmo implementado (el de programación dinámica, y
también el de la reconstrucción).

2. Implementar un algoritmo que, por programación dinámica, dado un grafo no dirigido y pesado, dos vértices s y t, y un número k, determine el costo del camino mínimo entre s y t que utilice exactamente k aristas. El camino puede repetir vértices (es decir, el camino puede no ser simple). También escribir el algoritmo que permita reconstruir la solución. Indicar y justificar la complejidad del algoritmo implementado (el de programación dinámica, y también el de la reconstrucción).

3. Laura está de viaje por Japón y entró a un Centro Pokemon, a comprar merchandising. Va a tratar de llevarse todo lo más valioso
(para ella) que pueda y que entre en su mochila. Tiene 2 limitaciones. La primera: no puede guardar más peso que lo que permita su
mochila (tiene límite hasta W ). La segunda: como sabe que puede entrar en un estado de locura e inconciencia temporal, se puso
un límite que no comprará por más de P precio en total (es decir, la suma de todo lo comprado). Cada producto tiene 3 valores
asociados: su valor (vi , que Laura definió en base a su subjetividad), su precio (pi ) y su peso (wi ).
Implementar un algoritmo que, utilizando programación dinámica, permita determinar qué productos debe comprar Laura tal
que no superen el peso máximo que puede llevar y el precio máximo dispuesto a pagar, y que logre maximizar el valor obtenido
(dados por la suma de los elementos comprados). También escribir el algoritmo que permita reconstruir la solución.
Indicar y justificar la complejidad del algoritmo implementado.

4. Sea G un grafo dirigido “camino” (las aristas son de la forma (vi , vi+1 )). Cada vertice tiene un valor (positivo). Implementar un algoritmo que, utilizando programación dinámica, obtenga el Set Independiente de suma máxima dentro de un grafo de dichas características. También escribir el algoritmo que permita reconstruir la solución. Indicar y justificar la complejidad del algoritmo implementado (el de programación dinámica, y también el de la reconstrucción).

5. Dado un arreglo de números positivos, donde cada elemento representa el máximo número de pasos que podemos dar desde esa
posición, implementar un algoritmo que, utilizando programación dinámica determine la menor cantidad de saltos a realizar
para llegar al final del arreglo (comenzamos en la posición 0). También escribir el algoritmo que permita reconstruir la solución.
Indicar y justificar la complejidad del algoritmo implementado.

Por ejemplo, si el arreglo es [2, 3, 1, 1, 4], la solución óptima es ir desde la posición 0 a la posición 1 (saltando 1 lugar, teniendo máximo 2 desde el inicio), y de allí a la posición 4 (saltando 3 lugares, que es el máximo desde dicha posición), logrando llegar al final en 2 saltos.

6. Resolver el problema anterior, pero esta vez para encontrar el largo de la subsecuencia balanceada más larga de
una expresión (en este caso, no necesariamente comenzando en el inicio). Para esto, utilizar programación dinámica. La
solución a este problema no dista mucho al planteo de la parte 2 del TP. Escribir y describir la ecuación de recurrencia
de la solución, e indicar y justificar la complejidad del algoritmo implementado.

Para el ejemplo anterior, la respuesta es 6 (comenzando en la posición 5).

7. Osvaldo es un empleado de una inescrupulosa empresa inmobiliaria, y está buscando un ascenso. Está viendo cómo se
predice que evolucionará el precio de un inmueble (el cual no poseen, pero pueden comprar). Tiene la información de
estas predicciones en el arreglo p, para todo día i = 1, 2, ..., n. Osvaldo quiere determinar un día j en el cuál comprar la
casa, y un día k en el cual venderla (k > j), suponiendo que eso sucederá sin lugar a dudas. El objetivo, por supuesto,
es la de maximizar la ganancia dada por p[k] − p[j].
Implementar un algoritmo de programación dinámica que permita resolver el problema de Osvaldo. Indicar y
justificar la complejidad del algoritmo implementado.

8. Dado un Grafo dirigido, acíclico y pesado, y dos vértices s y t, implementar un algoritmo que, por programación
dinámica, permita encontrar el camino de peso máximo. Indicar y justificar la complejidad del algoritmo implementado.
Escribir y describir la ecuación de recurrencia de la solución, y la complejidad del algoritmo implementado. Implementar
el algoritmo de reconstrucción de la solución, indicando su complejidad.

9. Implementar un algoritmo que, por **programación dinámica**, resuelva el problema de la mochila con una variante:
ahora se puede poner una cantidad ilimitada de un mismo elemento (es decir, se puede repetir), siempre y cuando
aún haya lugar. Por ejemplo, si yo tengo un elemento de tamaño 3 y una mochila de tamaño 10, yo podría guardar
3 veces dicho elemento, si así lo quisiera (también menos cantidad). Escribir y describir la ecuación de recurrencia
de la solución, y la complejidad del algoritmo implementado. Implementar o explicar (la que prefieran) cómo sería el
algoritmo de reconstrucción de la solución, indicando su complejidad.

10. Dado un número n, mostrar la cantidad más económica (con menos términos) de escribirlo como una suma de cuadrados,
utilizando **programación dinámica**. Indicar y justificar la complejidad del algoritmo implementado (cuidado con esto, es
fácil tentarse a dar una cota más alta de lo correcto). Implementar un algoritmo que permita reconstruir la solución.

*Aclaración:* siempre es posible escribir a n como suma de n términos de la forma $1^2$ , por lo que siempre existe solución.
Sin embargo, la expresión $10 = 3^2 + 1^2$ es una manera más económica de escribirlo para n = 10, pues sólo tiene dos
términos.

11. Definimos a un grafo ordenado como un grafo dirigido con vértices v1 , · · · , vn en el que todos los vértices, salvo vn
tienen al menos una arista que sale del vértice, y cada arista va de un vértice de menor índice a uno de mayor índice (es
decir, las aristas tienen la forma (vi , vj ) con i < j). Implementar un algoritmo de programación dinámica que dado
un grafo ordenado (y, si les resulta útil, una lista con los vértices en orden) determine cuál es la longitud del camino más
largo. Dar la ecuación de recurrencia correspondiente. Dar también el algoritmo de recontrucción de la solución. Indicar
y justificar la complejidad del algoritmo implementado.

12. Queremos determinar si un texto ininteligible, sin espacios, es en realidad un texto de un idioma, al que se le borraron los espacios
(por ejemplo, "holaquehaces"). Contamos con un conjunto de las k palabras (muy cortas) del idioma en cuestión.
Implementar un algoritmo que, utilizando **programación dinámica**, reciba el texto, y el conjunto de palabras del idioma, y determine si,
en efecto, se trata de un texto del idioma, sin los espacios. Por ejemplo, para "argentinacampeon" debe devolver true, mientras que
para "awanteboke" debe devolver false. La resolución de este ejercicio puede ser similar a la resolución del TP2 (curso regular)/Parte
II (cursos anual y asincrónico). El ejercicio puede resolverse incluso de una forma mejor (que a algunos puede resultarles más simple).

Indicar y justificar la complejidad del algoritmo implementado.

13. El papá de Pepe le dió n monedas para repartir entre él y su hermanito. El padre puso las monedas formando una
única fila. Cada moneda tiene con diferente valor vi . El padre de Pepe le dice que primero debe elegir una para él,
y que sólo puede elegir la primera o la última de la fila. Luego, debe elegir una para su hermano menor siguiendo la
misma regla, luego otra para él, y así.
Implementar un algoritmo que, utilizando **programación dinámica**, obtenga el valor máximo que pueda quedarse Pepe
dadas estas condiciones (asumamos que usará parte de sus ganancias para comprarle un chocolate a su hermano).

Importante: antes de escribir código, plantear y explicar la ecuación de recurrencia correspondiente.

14. Sea G un grafo dirigido “camino” (las aristas son de la forma (vi , vi−1 )). Cada vertice tiene un valor (positivo).
Implementar un algoritmo que, utilizando programación dinámica, obtenga el Dominating Set de suma mínima
dentro de un grafo de dichas características. Dar la ecuación de recurrencia correspondiente al problema. Indicar
y justificar la complejidad del algoritmo implementado. Indicar y justificar la complejidad espacial del algoritmo
implementado, y si hay una optimización que permita consumir menos espacio.

15. Se tiene una matriz de n × m casilleros, en la cual empezamos en la posición (0, 0) (arriba a la izquierda) y queremos
llegar a la posición (n − 1, m − 1) (abajo a la derecha), pero solamente nos podemos mover hacia abajo o hacia la
derecha, y comenzamos con una vida inicial V . Cada casillero puede estar vacío, o tener una trampa. En los casilleros
que hay trampas se nos reduce la vida en una cantidad Ti conocida (dependiente de cada casillero).
Diseñar un algoritmo de **programación dinámica** que dados todos los datos necesarios, permita determinar la cantidad
de vida máxima con la que podemos llegar a (n − 1, m − 1). Implementar también una forma de poder reconstruir dicho
camino. Indicar la complejidad del algoritmo propuesto, en tiempo y espacio.

16. Osvaldo es un empleado de una inescrupulosa empresa inmobiliaria, y está buscando un ascenso. Está viendo cómo se
predice que evolucionará el precio de un inmueble (el cual no poseen, pero pueden comprar). Tiene la información de
estas predicciones en el arreglo p, para todo día i = 1, 2, ..., n. Osvaldo quiere determinar un día j en el cuál comprar la
casa, y un día k en el cual venderla (k > j), suponiendo que eso sucederá sin lugar a dudas. El objetivo, por supuesto,
es la de maximizar la ganancia dada por p[k] − p[j].

Implementar un algoritmo de **programación dinámica** que permita resolver el problema de Osvaldo. Indicar y
justificar la complejidad del algoritmo implementado.