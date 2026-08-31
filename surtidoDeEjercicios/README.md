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

## Backtracking

Implementar un algoritmo que, dado un grafo no dirigido, obtenga el clique de mayor tamaño dentro del mismo (utilizando backtracking).

## Programación Dinámica

Patricio es el hermano de Juan (sí, el vago), y tiene una filosofía muy parecida a la de él. El problema es que la lleva a un extremo: no le interesa en lo más mínimo el dinero. Si fuera por Patricio, no agarraría la pala ningún día de su vida pero, por mala suerte, la vida no es tan sencilla. Su jefe ya le ha llamado la atención, por lo que sabe que no puede estar dos días seguidos sin trabajar. Tiene
un arreglo de n valores, donde el elemento i indica el esfuerzo de trabajar el día i (cada día demanda un esfuerzo diferente). Patricio
puede elegir trabajar un día, o no trabajar.
Implementar un algoritmo que, por programación dinámica, obtenga el mínimo esfuerzo total (suma de esfuerzos) a trabajar en el
período de n días, con la restricción que Patricio no puede estar dos días seguidos sin trabajar. También escribir el algoritmo que
permita reconstruir la solución. Indicar y justificar la complejidad del algoritmo implementado (el de programación dinámica, y
también el de la reconstrucción).

2. Implementar un algoritmo que, por programación dinámica, dado un grafo no dirigido y pesado, dos vértices s y t, y un número k, determine el costo del camino mínimo entre s y t que utilice exactamente k aristas. El camino puede repetir vértices (es decir, el camino puede no ser simple). También escribir el algoritmo que permita reconstruir la solución. Indicar y justificar la complejidad del algoritmo implementado (el de programación dinámica, y también el de la reconstrucción).
