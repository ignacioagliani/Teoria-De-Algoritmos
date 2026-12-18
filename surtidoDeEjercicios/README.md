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

1. Planteamos otra variante del problema de interval scheduling. Tenemos una secuencia de charlas a dar con horario de inicio y fin (fin > inicio). En este caso, queremos dar todas las charlas, por lo que necesitaremos más de un auditorio/aula para darlas, y que no hayan solapamientos. Nos interesa minimizar cantidad de aulas que necesitamos para dar todas las charlas, de tal forma que en una misma aula no hayan dos charlas que se solapen entre sí. Implementar un algoritmo que devuelva la conformación de estas aulas.

Este problema puede resolverse de forma óptima, y se espera que así se resuelva. ¿El algoritmo da siempre la solución óptima? Si lo hace, justificar. Si no lo es, dar un contraejemplo. Justificar por qué es un algoritmo Greedy. Indicar y justificar la complejidad.

2. Analicemos la siguiente variante del problema de scheduling que vimos en clase. Tenemos un procesador que puede operar 24 horas al día, todos los días. Tenemos diferentes tareas, donde cada una tiene un horario de inicio y fin fijos. Si se decide realizar una determinada tarea, esta se realiza todos los días. Considerar que algunos trabajos pueden empezar antes de la medianoche y terminar luego de medianoche, y he aquí la diferencia con el problema de scheduling que vimos en clase.

Dada una lista de n tareas, implementar un algoritmo greedy que nos devuelva el listado de mayor cantidad de tareas que se puedan realizar, considerando que el procesador solo puede ejecutar una tarea en un determinado momento. Indicar y justificar la complejidad del algoritmo. Justificar por qué es un algoritmo Greedy. ¿El algoritmo da siempre la solución óptima? Si lo hace, justificar, si no dar un contraejemplo.

Por ejemplo, si tenemos las tareas definidas por los siguientes intervalos:

(6 P.M., 6 A.M.), (9 P.M., 4 A.M.), (3 A.M., 2 P.M.), (1 P.M., 7 P.M.)

La solución óptima sería elegir el trabajo de (9 P.M., 4 A.M.) y el de (1P.M., 7 P.M.).

3. El explorador Roberto se embarcó en una misión para encontrar el legendario Templo de los Vientos. En el vasto desierto, hay oasis donde puede recoger provisiones esenciales como agua y comida. Cada oasis tiene recursos limitados. Sin suficientes provisiones, Roberto no podrá cruzar el desierto. Sólo vamos a considerar el hecho de tener k cantidad de provisiones (no si son una cosa u otra).

Implementar un algoritmo greedy que permita a Roberto llegar al templo con la menor cantidad de paradas posibles en los oasis.

Indicar y justificar la complejidad del algoritmo. Justificar por qué es un algoritmo Greedy. ¿El algoritmo da siempre la solución óptima? Si lo hace, justificar, si no dar un contraejemplo. Datos que se reciben:

* Una lista de n elementos que nos indica cuántas provisiones (en cantidad) se pueden conseguir en cada uno de los n oasis.
* Una lista con las distancias del inicio de la travesía al primer oasis, del primero al segundo, del segundo al tercero, y así hasta el final de la travesía (la lista tiene n + 2 elementos).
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

10. Implementar un algoritmo greedy que permita obtener el Independent Set máximo (es decir, que contenga la  mayorcantidad de vértices) para el caso de un árbol (en el contexto de teoría de grafos, no un árbol binario).

Indicar y justificar la complejidad del algoritmo implementado. Justificar por qué se trata de un algoritmo greedy. Indicar si el algoritmo siempre da solución óptima. Si lo es, explicar detalladamente, sino dar un contraejemplo.

11. Tenemos un listado de proyectos a realizar, que tienen tiempo de inicio y tiempo de finalización. Contamos además con K equipos que pueden realizar los proyectos. Cada proyecto puede estar asignado a un único equipo (o ninguno, si no se realiza). No hay distinción entre los equipos (todos pueden realizar todos los proyectos). Un mismo equipo no puede estar trabajando en dos proyectos a la vez, aunque varios equipos pueden estar trabajando en proyectos diferentes en simultáneo sin problemas. Implementar un algoritmo greedy que determine la asignación de proyectos a los diferentes equipos, de tal manera que se maximice la cantidad de proyectos a realizar. Indicar y justificar la complejidad del algoritmo implementado. Indicar por qué se trata, en efecto, de un algoritmo greedy.

El algoritmo, ¿es óptimo? si lo es, justificar brevemente, sino dar un contraejemplo (es muy probable que el algoritmo NO sea óptimo, así que pensar bien por un contraejemplo antes de decir que lo es).

12. Implementar un algoritmo Greedy que busque aproximar la solución óptima al problema del mínimo Vertex Cover: dado un grafo, obtener el mínimo Vertex Cover del mismo. Indicar la complejidad del algoritmo implementado, dar un contraejemplo para el algoritmo implementado y justificar por qué el algoritmo implementado es un algoritmo **greedy**.

13. Implementar un algoritmo **greedy** que permita obtener el Dominating Set mínimo (es decir, que contenga la menor
cantidad de vértices) para el caso de un árbol (en el contexto de teoría de grafos, no un árbol binario). Indicar y
justificar la complejidad del algoritmo implementado. Justificar por qué se trata de un algoritmo greedy. Indicar si el
algoritmo siempre da solución óptima. Si lo es, explicar detalladamente, sino dar un contraejemplo.

14. El K-core de un grafo es el subgrafo del mismo en el cuál todos los vértices tienen grados mayor o igual a K.

Implementar un algoritmo greedy que dado un grafo y un valor K devuelva el K-core del grafo (es decir, el subgrafo en el cuál todos los vértices involucrados tienen grado mayor o igual a K, en dicho subgrafo). Indicar y justificar la complejidad del algoritmo implementado. Justificar por qué se trata de un algoritmo **greedy**.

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

## Programación Lineal

1. Recordamos el problema de Interval Scheduling: Dado un conjunto de charlas a dar, con un horario de inicio y fin cada una, determinar
la máxima cantidad de charlas a dar de tal forma que no haya solapamiento de horarios entre ninguna de las elegidas.

Implementar un modelo de programación lineal que resuelva el problema de Interval Scheduling. Indicar la cantidad de
inecuaciones definidas en el modelo. Pueden asumir que hay una función solapamientos(intervalo), que da todos los intervalos que
se solapan con el intervalo, y la pueden usar en el modelo.

2. Se está formando una nueva comisión de actividades culturales de un pueblo. Cada habitante es miembro de 0 o más clubes, y de
exactamente 1 partido político. Cada uno de los n clubes debe nombrar a un representante ante la nueva comisión de actividades
culturales, con las siguientes restricciones: cada partido político no puede tener más de n2 simpatizantes en la comisión, y además
queremos minimizar la cantidad simpatizantes a un mismo partido político; cada persona puede representar a solo un club, cada club
debe estar representado por un miembro.

Implementar un modelo de programación lineal que dada la información de los habitantes (a qué clubes son miembros, a qué
partido pertenecen), nos permita obtener los representantes válidos, que además minimicen la cantidad de simpatizantes a un mismo
partido político. Indicar la cantidad de inecuaciones definidas en el modelo.

3. Manejamos un negocio que atiende clientes en Atenas y en Roma. Nos interesa cada mes decidir si operar en una u otra ciudad.
Los costos de operación para cada mes pueden variar y son dados por 2 arreglos: A y R, con valores para todos los meses hasta n.
Naturalmente, si en un mes operamos en una ciudad, y al siguiente en una distinta, habrá un costo fijo C por la mudanza. Dados los
arreglos de costos de operación en Atenas (A) y Roma (R), implementar un modelo de programación lineal que determine qué
meses se operará desde Atenas, y en cuáles desde Roma, de forma de minimizar el costo total. Indicar la cantidad de inecuaciones.

4. El 2-Partition Problem como problema de optimización se describe tal que: Dado un conjunto de n números positivos T =
{T1 , T2 , . . . , Tn }, se particionan los números en dos subconjuntos S1 y S2 (con intersección vacía y unión = T) de forma de minimizar
la sumatoria de cualquiera de los subconjuntos (mı́n máx(S1 , S2 )).

Implementar un modelo de programación lineal que dados los valores de los Ti nos permita obtener la asignación óptima para S1
y S2 . Indicar la cantidad de inecuaciones definidas en el modelo.

5. El problema de Hitting Set Relajado es el mismo problema que Hitting Set, pero en el cual se permite que hayan hasta K conjuntos
que no hayan sido “hitteados” (es decir, que ninguno de sus elementos sea parte del Hitting Set). Implementar un modelo de
programación lineal que permita obtener un Hitting Set Relajado de tamaño mínimo (el valor de K pueden asumir que está
definido en algún lado como una constante). Indicar la cantidad de inecuaciones definidas.

6. El problema de Bin-Packing es el siguiente: dados n elementos de diferentes pesos pi se quiere ubicar a cada elemento en algún
contenedor, donde cada contenedor tiene capacidad máxima M (todos los contenedores tienen la misma capacidad). Suponer que
todos los pi son menores o iguales a M .

Implementar un modelo de programación lineal que permita determinar en qué contenedor va cada elemento, de forma de minimizar
la cantidad de contenedores utilizados. Considerar que, como máximo, vas a usar n contenedores (es imposible tener que usar más).
Indicar la cantidad de inecuaciones definidas.

7. Osvaldo es un empleado de una inescrupulosa empresa inmobiliaria, y está buscando un ascenso. Está viendo cómo se
predice que evolucionará el precio de un inmueble (el cual no poseen, pero pueden comprar). Tiene la información de
estas predicciones en el arreglo p, para todo día i = 1, 2, ..., n. Osvaldo quiere determinar un día j en el cuál comprar la
casa, y un día k en el cual venderla (k > j), suponiendo que eso sucederá sin lugar a dudas. El objetivo, por supuesto,
es el de maximizar la ganancia dada por p[k] − p[j].

Implementar un modelo de programación lineal que determine el día de compra y el día de venta del inmueble.
Indicar la cantidad de restricciones implementadas para esto.

8. Realizar un modelo de programación lineal que obtenga el mínimo Dominating Set de un Grafo no dirigido. En dicho
grafo, cada vértice tiene un valor (positivo), y se quiere que dicho Dominating Set sea el de mínima suma de dichos
valores.

9. Implementar un algoritmo que resuelva el problema de 3-SAT: determinar si, dado un grupo de cláusulas de 3 términos
(pudiendo ser complementos de variables), existe alguna asignación de valores de las variables tal que la disyunción de
todas las cláusulas (que son todas conjunciones) evalúan a true.

10. Juan es ambicioso pero también algo vago. Dispone de varias ofertas de trabajo diarias, pero no quiere trabajar
tres días seguidos. Se tiene la información de la ganancia del día i (Gi ), para cada día. Implementar un modelo de
programación lineal que maximice el monto a ganar por Juan, sabiendo que no aceptará trabajar tres días seguidos.

11. Implementar un modelo de programación lineal que permita determinar el clique de tamaño máximo dentro de un
grafo. Indicar la cantidad de restricciones generadas en función de la cantidad de vértices y aristas.

12. [Ejercicio 3] Dado un arreglo de enteros ordenado, un elemento y un valor entero k, implementar una función que, usando división
y conquista, encuentre los k valores del arreglo más cercanos al elemento en cuestión (que bien podría estar en el
arreglo, o no). La complejidad de la función implementada debe ser menor a O(n), suponiendo que k < n. Justificar
adecuadamente la complejidad del algoritmo implementado.

Realizar un modelo de programación lineal que resuelva el problema planteado en el ejercicio 3. OJO nos interesa
que sean cercanos al elemento, y eso se ve con el valor absoluto de la diferencia, y el operador módulo no es un
operador lineal. Si se incluye el operador módulo como parte del Modelo, el ejercicio estará Mal. Indicar la cantidad
de restricciones definidas.

## Redes de Flujo

1. Tenemos un grafo no dirigido que representa una grilla de n × n. Definimos que un vértice en la fila i y columna j es el vértice (i, j).
Todos los vértices tienen exactamente 4 adyacentes, salvo los de los bordes, es decir los de la primera y última fila o columna.

Implementar una función que dado el grafo y m puntos iniciales distintos en la grilla (i1 , j1 ), · · · , (im , jm ), determine si existen m
caminos disjuntos (de vértices) donde cada uno comience en un punto inicial, y termine en m puntos diferentes del borde. En los
ejemplos del dorso, el de la izquierda tiene solución (la cuál se muestra) mientras que el de la derecha no tiene solución. Utilizar
redes de flujo para resolver este problema. Indicar y justificar la complejidad del algoritmo implementado. Ejemplo en dorso de examen2025-c1-2.

2. Alan y Bárbara están conviviendo en conjunto con n − 2 amigos (es decir, son n personas conviviendo). Deben organizar quién cocinará cada una de las próximas n cenas (una persona debe cocinar sí o sí cada día, obviamente no tiene que ser siempre la misma). Hay que considerar que cada persona desea cocinar a lo sumo 2 noches de estas n, y que cada uno de ellos tiene planes que pueden hacer que algunas noches no puedan encargarse de la cena. Contando con la información de quién puede cada noche, ¿es posible asignar un encargado/a de la cocina para cada una de las noches, sin que nadie cocine más de 2 de estas? ¿Cómo? Implementar un algoritmo que, utilizando redes de flujo resuelva el problema (determine si se puede hacer una asignación, y si es así que nos indique tal asignación). Indicar y justificar la complejidad del algoritmo implementado en las variables del problema.

3. Para poder cortar con el juego del rival, Scaloni cuenta con información precisa minuto a minuto. En un momento dado, tiene la información perfecta de qué jugador puede darle un pase a cuál otro (independientemente de quién tenga la pelota) o marcar un gol.

Scaloni quiere saber a qué jugador, o jugadores, es indispensable marcar para evitar que nos marquen un gol. Suponiendo que una jugada arranca en el arquero contrario, y que se tiene la información de qué jugador de ese equipo puede pasarle la pelota a cuál/es otro/s (incluyendo al arquero), considerando que esto no es necesariamente recíproco (no todos los jugadores pueden hacer los mismos pases o goles, ¿o vos podés dar los mismos pases que Messi?), y cuáles jugadores podrían marcar un gol en ese momento, indicar cuáles son los mínimos jugadores contrarios a marcar de tal forma que no sea posible que nos marquen un gol (no podemos marcar al arquero).

Resolver este problema utilizando redes de flujo. Pueden suponer que la función flujo(red, s, t) les devuelve tanto la asignación de flujo a cada arista, como también la Red Residual resultante de aplicar el algoritmo de Ford-Fulkerson. Indicar y justificar la complejidad del algoritmo planteado. Para todo el problema, considerar que, si bien hay un único arquero, podrían haber n jugadores de campo (simplemente para no quedarse con que son 10 nada más).

4. Tito trabaja para la mafia. Debe llevar en camiones de caudales el dinero recaudado por la organización a modo de devolver favores adiferentes estaciones de p olicía. Entre diferentes rutas puede tener que cambiar de camión (para no ser fácilmente detectado), donde cada camión puede tener diferente capacidad. Además, en algunos puntos (escondites de la mafia) puede recoger más dinero.

Tito entonces cuenta con un grafo dirigido con las diferentes rutas, y puntos donde pueda tener que ir cambiando de camión según como cambie de ruta. El grafo es pesado y las aristas tienen como peso la capacidad del camión de caudales a usar por esa ruta. En cada vértice tenemos un punto donde podría (o no) poder recoger dinero o tener que dejar un agradecimiento, lo cual está modelado con un valor w(v) (si es positivo, al pasar por allí podemos recoger dinero, si es negativo es que debemos dejar un agradecimiento, si es 0, es simplemente un punto de cambio de camión y nada más). Tito puede comenzar cada recorrido desde donde desee, si bien tiene sentido ir empezando desde algún escondite. Usando redes de flujo, implementar un algoritmo que reciba dicho grafo y determine si es posible pagar todos los agradecimientos correspondientes. No es necesario indicar cómo serían los recorridos. Indicar y justificar la complejidad del algoritmo implementado. El análisis de la complejidad debe ser completo.

5. Un plan de piso consiste de n interruptores y n luces con sus ubicaciones. Además, un diseño de iluminación es una asignación de interruptores y luces (qué luces controla cada interruptor). Un plan de piso es ergonómico si para él existe al menos un diseño de iluminación ergonómico. Que un diseño sea ergonómico significa que, para cada interruptor de luz que haya, este maneje una única luz (lámpara, lamparita, etc.), y esa luz sea además visible desde el lugar donde está el interruptor. En los ejemplos del dorso de este enunciado, el ejemplo de la izquierda es ergonómico, pero el de la derecha no. Implementar, utilizando redes de flujo, un algoritmo ergonomicidad(interruptores, luces) que permita determinar si el plan es ergonómico, o no. En caso que lo sea, devolver las asignaciones de (interuptor, luz) que correspondan. Suponer que existe una función visible(interruptor, luz) que determina si la luz es visible desde el interruptor, y que dicha función ejecuta en tiempo constante. Indicar y justificar la complejidad del algoritmo implementado. El análisis de la complejidad debe ser completo.

6. Shane Hollander e Ilya Rozanov, las dos máximas estrellas y eternos rivales de la liga de hockey sobre hielo, deben organizar durante los playoffs la distribución de equipamiento oficial entre las distintas arenas donde se juegan los partidos. Cuentan con un grafo dirigido y pesado donde las aristas representan rutas terrestres y su peso indica la capacidad (en bolsos) del camión asignado a ese tramo. En cada vértice tenemos un valor w(v) que implica: si es positivo, se trata de un depósito desde el cual se pueden cargar hasta esa cantidad de bolsos; si es negativo, se trata de una arena que necesita recibir esa cantidad de bolsos para que se pueda disputar el partido; si es 0, es simplemente un punto de trasbordo donde se puede cambiar de camión.

Usando redes de flujo, implementar un algoritmo que reciba dicho grafo y determine si es posible cumplir con los requisitos de todas las arenas. No es necesario indicar cómo serían los traslados. Indicar y justificar la complejidad del algoritmo implementado. El análisis de la complejidad debe ser completo.

7. Realizar el seguimiento del algoritmo de Ford-Fulkerson para obtener el flujo máximo en el grafo del dorso. Final 2023-c1-2.

8. Dado un flujo máximo de un grafo, implementar un algoritmo que, si se le aumenta la capacidad a una artista, permita obtener el nuevo flujo máximo en tiempo lineal en vértices y aristas. Indicar y justificar la complejidad del algoritmo implementado.

9. Realizar el seguimiento de aplicar el algoritmo de Ford-Fulkerson a la red del dorso, explicando (en caso de ser necesario) cuáles
son las modificaciones previas a realizarle. Luego de realizar dicho seguimiento, suponer que se agrega una arista del vértice v2 al
vértice v3 , de capacidad 9. Trabajando sobre la red residual resultante del seguimiento previo, continuar el seguimiento con este
agregado. Dar el resultado final del flujo, considerando la red original (incluyendo el agregado de la arista mencionada, pero sin las
modificaciones que hayas hecho inicialmente). 2do Recu Parcial - 2C2024.

10. Indicar si las siguientes afirmaciones sobre Redes de Flujo son verdaderas o falsas, justificando detalladamente.

a. Si aumentamos la capacidad de todas las aristas por una constante K, implicará que el flujo máximo aumente en
[K × min (grado_salida[fuente], grado_entrada[sumidero])] unidades.

b. En el caso del flujo máximo de la red, aumentarle la capacidad a una arista cuya capacidad no fue consumida no
tienen ningún efecto sobre el flujo máximo.

c. Eliminar una arista al azar del grafo puede no afectar el flujo máximo, pero si eliminamos una arista que es parte
del corte mínimo, entonces obligatoriamente sí afectará al flujo máximo.

11. La Cruz Roja cuenta con n ambulancias, de las cuáles conoce la ubicación de cada una. En un momento dado llegan p pedidos de ambulancias para socorrer personas. Debido a diferentes reglas que tienen, una ambulancia no debe trasladarse más de k kilómetros. Se quiere saber si se puede hacer una asignación de ambulancias a los pedidos, asignando cada una a como máximo 1 pedido. Implementar un algoritmo que resuelva este problema, utilizando redes de flujo. Indicar y justificar la complejidad del algoritmo implementado para el problema planteado.

## Reducciones y Clases de Complejidad

1. El problema de Camino Hamiltoniano con inicio y fin es el siguiente: Dado un grafo, un vértice de inicio y otro de fin, ¿existe un
camino Hamiltoniano dentro del grafo que empiece en el vértice de inicio y termine en el vértice de fin?

Demostrar que el problema de Camino Hamiltoniano con inicio y fin es un problema NP-Completo. Recomendamos recordar que el
problema de Camino Hamiltoniano es un problema NP-Completo.

2. El problema conocido como Feedback Vertex Set (FVS) indica: Dado un grafo (dirigido, o no) y un número entero k, ¿existe un
subset de vértices del grafo de tamaño a lo sumo k, tal que si eliminamos dichos vértices del grafo, este queda acíclico?

Demostrar que FVS es un problema NP-Completo. Para esto, recomendamos recordar que el problema de Vertex Cover es un
problema NP-Completo. También, recomendamos recordar cómo fue que demostramos en clase que Dominating Set es un problema
NP-Completo, también a través de Vertex Cover

3. El problema conocido como Feedback Edge Set (FES) indica: Dado un grafo dirigido y un número entero k, ¿existe un subset de
aristas del grafo, de tamaño a lo sumo k, tal que si eliminamos dichas aristas del grafo, este queda acíclico?

Demostrar que FES es un problema NP-Completo. Recomendamos utilizar Vertex-Cover, partiendo desde un grafo no dirigido.
También recomendamos pensar un poco en cómo demostramos en clase que Camino Hamiltoniano era NP-Completo a partir de
Ciclo Hamiltoniano (o también similar a algo que seguramente debas pensar para el ejercicio 2).

4. El problema de Coloreo de Boquita se enuncia como: Dado un Grafo donde cada vértice tiene un peso w(v) positivo, se desea pintar
cada vértice de un color diferente de entre 4 posibilidades: Azul, Amarillo, Rojo o Blanco. Ningún vértice puede tener el mismo color
de un adyacente. Aquellos vértices pintados con Rojo o Blanco nos dan como penalidad el peso de dicho vértice (los pintados de Azul
o Amarillo no nos dan ninguna penalidad). Si excedemos un valor K en penalidad, nos vamos a la B. Dado un grafo y un valor K, ¿es
posible pintar a los vértice, tal que ningún par de adyacentes compartan color (entre los 4 colores disponibles), y que la suma de las
penalidades obtenidas sea a lo sumo K, de forma de no irnos a la B?

Demostrar que el problema de Coloreo de Boquita es un problema NP-Completo. Recomendamos recordar que 4-Coloreo es un
problema NP-Completo.

5. El problema del Subgrafo K-J Completo (SKJC) se define como: Dado un grafo y dos valores K y J, ¿existe un subgrafo dentro de
dicho grafo, de a lo sumo K vértices donde todos los vértices se conecten con al menos J de los demás vértices del subgrafo?

Demostrar que el problema del Subgrafo K-J Completo es un problema NP-Completo. Recomendamos recordar que el problema de
K-Clique es un problema NP-Completo. Leer atentamente en la definición del problema los “a lo sumo” y “al menos”.

6. El problema de La mochila con bolsillos se define como: Dado un valor V , un conjunto de n elementos con pesos p1 , p2 , ..., pn cada uno
y valores v1 , v2 , ..., vn , una mochila con k diferentes compartimientos, donde en cada uno de estos compartimientos tiene capacidad
para hasta Wj de peso (para j = 1, 2, ..., k), ¿Es posible definir elementos para cada uno de los comportamientos (sin repetir elementos)
tal que ningun compartimiento vea su capacidad sobrepasada, y que la suma total de valores de elementos guardados sea al menos V ?

Demostrar que el problema de La mochila con bolsillos es un problema NP-Completo.

7. En el reino de Gondor ha incrementado enormemente la delincuencia luego de su urbanización. El rey Aragorn no
quiere que todo su esfuerzo en construir calles resulte en vano, por lo que quiere poner guardianes a vigilar las calles por
las noches. El problema es que cuesta mucho dinero entrenar a dichos guardianes, por lo que quiere reducir al mínimo
la cantidad que sean necesarios entrenar. Sabe que cada guardian puede estar vigilando desde una esquina, y desde allí
tener visibilidad hasta cualquier otra esquina directa. Necesita determinar la cantidad mínima de guardianes que son
necesarios para cubrir todas las calles de su reino. Como primera medida, consulta con el oráculo Alumnus Teorius
Algoritmus (es decir, quien lee esta consigna), para determinar si esto es conseguible en corto tiempo (el oráculo le
pregunó algo sobre tiempo polinomial, que Aragorn no entendió y le dijo “si, eso”).

Tenemos que explicarle a Aragorn que este pedido no es realizable (y debe armarse de paciencia, o no buscar el mínimo
exacto), porque el problema de Guardianes de Gondor es, en realidad, un problema NP-Completo (en su versión de
problema de decisión: “¿Se pueden vigilar todas las calles con esta topología con máximo K guardianes?”).

8. El problema de elección de caminos (Path Selection) pregunta: dado un grafo dirigido G y un set de pedidos P1 , P2 , ..., Pc
de caminos dentro de dicho grafo y un número k, ¿es posible seleccionar al menos k de esos caminos tales que ningún
par de ellos compartan ningún nodo?
Demostrar que Path Selection es un problema NP-Completo. Ayuda: este problema tiene mucha semejanza con
Independent Set. Recomandamos reducir dicho problema a Path Selection.

9. Antonina está a punto de casarse y tiene un problema: no sabe cómo armar las mesas de invitados de la fiesta, de tal
manera que todos pasen un buen rato. Desea armar mesas donde todos se lleven bien con todos. Empieza a armar e
intentar, pero siempre llega a algún problema, considerando que sólo cuenta con K mesas. Antonina le cuenta de la
situación a su futuro esposo, quien tal vez podría ser útil para resolver el problema. . . Pero no. Él decide explicarle que,
en efecto, este es un problema muy difícil. Antonina, resignada a que se está casando con un nerd, decide preguntar
algo de lo que luego se arrepentiría: “¿en serio? ¿por qué?” a lo que, muy alegremente, su futuro esposo le responde:
“Porque este problema es NP-Completo, mirá, te lo demuestro. . . ”.

El problema del casamiento de Antonina puede enunciarse como: Dado un conjunto de invitados, un listado donde en
cada entrada tiene 2 personas que se llevan bien entre sí, y un número K, ¿existe una forma de armar hasta K mesas
para la fiesta del casamiento de tal forma que todos los integrantes de una mesa se lleven bien?

Demostrar que el problema del casamiento de Antonina es un problema NP-Completo. Tal vez quieras recordar que,
después del primer examen, sabemos que el problema de Separación en R cliques es un problema NP-Completo. Sino,
otro problema que podés utilizar es el de coloreo.

10. Grace, docente de un primer grado de un colegio primario, tiene como tarea armar la fila del acto del 9 de julio. Como no quiere que
los chicos se distraigan, quiere que cada alumno quede entre dos personas de las cuales no es amigo. El problema de la fila del primario
(en versión de problema de decisión) puede formularse como: “Dado un listado de alumnos, y un diccionario que indica qué
alumnos son amigos de cuál, ¿existe una forma de poner en fila a los alumnos para que no haya ningún par de amigos consecutivos?”

Demostrar que El problema de la fila del primario es un problema NP-Completo. Para esto, recomendamos recordar que el problema
de Camino Hamiltoniano es un problema NP-Completo. También, recomendamos recordar cómo fue que demostramos en clase que
K-Clique es un problema NP-Completo (con la ayuda de Independent Set).

11. Un set dominante (Dominating Set) de un grafo G es un subconjunto D de vértices de G, tal que todo vértice de G
pertenece a D o es adyacente a un vértice en D. El problema de decisión del set dominante implica, dado un grafo G y
un número k, determinar si existe un set dominante de a lo sumo tamaño k.

Demostrar que el Dominating Set Problem es un problema NP-Completo. Ayuda: recomendamos recordar Vertex Cover,
que puede ser útil para esto.

12. El problema de selección de caminos (Path Selection) pregunta: dado un grafo dirigido G y un set de pedidos P1 , P2 , ..., Pc
de caminos dentro de dicho grafo y un número k, ¿es posible seleccionar al menos k de esos caminos tales que ningún
par de ellos compartan ningún nodo?

Path Selection es un problema NP-Completo. Ahora bien, queremos demostrar nuevamente (pero de otra forma a la
vista en clase) que Independent Set es un problema NP-Completo. Demostrar que Independent Set es un problema
NP-Completo, utilizando Path Selection para esto.

13. En su tiempo libre, Carlitos colecciona figuritas del mundial. Incluso a casi un año de la coronación de gloria, hay
mucho entusiasmo por estas. Llegó a coleccionar tantas que ahora se dedica a revenderlas (para sacar unos pesos extra
de su trabajo principal como publicista). Tiene tantas figuritas que ya no revende al público directamente, sino a otros
revendedores y cadenas de kioscos. En general, cuando le piden, le piden figuritas “por una cantidad de dinero”. Cada
tipo de figurita tiene un valor diferente (es decir, la de Messi no vale lo mismo que la del Bobo Weghorst). Podemos
decir que absolutamente todos los tipos de figuritas tienen valores diferentes, todos valores enteros, y que Carlitos cuenta
con una cantidad ridículamente alta de cada una de ellas. Por un análisis que hizo, sabe que si le piden figuritas por un
determinado monto, le conviene dar la menor cantidad de figuritas posibles (siempre cumpliendo con el monto exacto
pedido), incluso repitiendo figuritas en caso de ser necesario. El problema de las figuritas de Carlitos dice: dados los
valores de los diferentes tipos de figuritas y un monto al que llegar, determinar cuáles figuritas debe dar Carlitos para
cumplir exactamente con dicho monto dando la mínima cantidad de figuritas para ello.

¿Cuál problema de Carlitos sería el más difícil, el problema de las figuritas o el de su agencia publicitaria? Realizar una
reducción polinomial de uno al otro para definir esto (redefinir como problemas de decisión como primer paso).

14. El Hitting Set Problem es: Dado un conjunto de elemento A de n elementos, m subconjuntos B1 , B2 , ..., Bm de A
(Bi ⊆ A∀i), y un número k, ¿existe un subconjunto C ⊆ A con |C| ≤ k tal que C tenga al menos un elemento de cada
Bi (es decir, C ∩ Bi 6= ∅)?
Dominating Set es un problema NP-Completo. Demostrar que Hitting Set Problem es un problema NP-Completo,
utilizando Dominating-Set para esto.

15. El Hitting Set Problem es: Dado un conjunto de elemento A de n elementos, m subconjuntos B1 , B2 , ..., Bm de A
(Bi ⊆ A∀i), y un número k, ¿existe un subconjunto C ⊆ A con |C| ≤ k tal que C tenga al menos un elemento de cada
Bi (es decir, C ∩ Bi 6= ∅)?
Dominating Set es un problema NP-Completo. Demostrar que Hitting Set Problem es un problema NP-Completo,
utilizando Dominating-Set para esto.

16. Coty cumplió años ayer y está organizando su festejo. En dicho festejo, va a dar unos regalos. Son regalos geniales,
que van a dar que hablar luego del festejo. Eso es justamente lo que desea ella: que todos aquellos invitados que se
conozcan entre sí, luego de terminado el evento hablen del regalo que recibió uno, o bien el otro. ¿El problema? Coty
está invitando a n personas, pero no tiene presupuesto para comprar n regalos, sino tan sólo k.

El problema del cumpleaños de Coty puede enunciarse como: Dada la lista de n invitados al cumpleaños de Coty, un
número k, y conociendo quién se conocen con quién (ej: una lista con los pares de conocidos), ¿existe una forma de
asignar a lo sumo k personas para dar los regalos, de tal forma que todos los invitados, al hablar luego con quienes se
conozcan, puedan hablar del regalo que obtuvo uno o bien el otro?

Demostrar que el problema del cumpleaños de Coty es un problema NP-Completo.

17. El problema de Subgrafo Isomórfico es el siguiente: Dado un grafo G1 y otro grafo G2 , ¿existe un subgrafo de G1 que
sea isomorfo a G2 ? En el ejemplo del dorso, G2 es isomorfo al subgrafo de G1 que contiene a v0 , v1 , v2 ; G3 es isomorfo
al subgrafo de G1 que contiene a v1 , v2 , v3 ; mientras que G4 no es isomorfo a ningún subgrafo de G1 .
Demostrar que el problema de Subgrafo Isomórfico es un problema NP-Completo. Recomendación: Recordar que el
problema de K-Clique es un problema NP-Completo.

18. El problema de Separación en R Cliques (SRC) se enuncia como: Dado un grafo, y un valor entero R, ¿se pueden
separar todos los vértices del gráfo en a lo sumo R cliques? (cada clique puede tener una cantidad diferente de vértices).
De una manera
más formal, se puede enunciar: ¿existen S1 , S1 , ..., Sk , subconjuntos disjuntos del conjunto de vértices
S
V tal que i Si = V , k ≤ R, y que que cada subgrafo correspondiente a los Si sea un clique (subgrafo completo)?
Demostrar que el problema de Separación en R Cliques es un problema NP-Completo. Para esto, recomendamos
recordar que el problema de coloreo es un problema NP-Completo. También, recomendamos recordar cómo fue que
demostramos en clase que K-Clique es un problema NP-Completo (fue con la ayuda de Independent Set).

Se ve como el orto. Ir al parcial 2024c2-0 para ver mejor los simbolos matematicos.

19. Podemos definir al problema de K-ciclo como: “Dado un grafo y un valor natural K, ¿existe un ciclo dentro del grafo
de al menos K vértices?”.

Demostrar que el problema de K-ciclo es un problema NP-Completo. Para esto, recomendamos utilizar el problema de
ciclo Hamiltoniano.

20. El problema de Hamiltonian Completition enuncia lo siguiente: Dado un Grafo G y un número K, ¿es posible hacer que
el grafo G tenga un Ciclo Hamiltoniano agregándosele a lo sumo K aristas?

Demostrar que el problema de Hamiltonian Completition es un problema NP-Completo. Valga la redundancia, recordar
que el problema de Ciclo Hamiltoniano es un problema NP-Completo.