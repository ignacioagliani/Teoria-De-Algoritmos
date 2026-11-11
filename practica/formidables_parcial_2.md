# Primero leer.Nuevos
  
## PL

1. N-Reinas

El problema de las N-Reinas consiste en ubicar N reinas en un tablero de ajedrez de N×N, de forma tal que ninguna reina ataque a otra (dos reinas se atacan si comparten fila, columna o diagonal).

Implementar un modelo de programación lineal (de factibilidad, sin función objetivo) que determine si existe una ubicación válida de las N reinas, y en tal caso indique en qué celda se ubica cada una. Indicar la cantidad de inecuaciones definidas en el modelo.

2. Matching Máximo Ponderado

Dado un grafo no dirigido G, donde cada arista (u,v) tiene asociado un peso $w_{u,v} > 0$, se desea seleccionar un subconjunto de aristas tal que ningún vértice sea incidente a más de una arista seleccionada (es decir, un matching), de forma de maximizar la suma de los pesos de las aristas elegidas.

Implementar un modelo de programación lineal que resuelva este problema. Indicar la cantidad de inecuaciones definidas en el modelo.

6. Turnos de Guardia con Cobertura Horaria

Un hospital necesita cubrir guardias durante las 24 horas del día, divididas en n franjas horarias. Existen m turnos predefinidos, cada uno cubriendo un subconjunto específico y conocido de franjas consecutivas. Asignar un turno tiene un costo fijo asociado. Para cada franja horaria i se conoce la cantidad mínima de guardias $d_i$ que deben cubrirla.

Implementar un modelo de programación lineal que determine cuántas veces asignar cada turno posible, cubriendo la demanda mínima en cada franja horaria, minimizando el costo total. Indicar la cantidad de inecuaciones definidas en el modelo.

## Reducciones

1. El problema conocido como Feedback Edge Set (FES) indica: Dado un grafo dirigido y un número entero k, ¿existe un subset de aristas del grafo, de tamaño a lo sumo k, tal que si eliminamos dichas aristas del grafo, este queda acíclico?

Demostrar que FES es un problema NP-Completo. Recomendamos utilizar Vertex-Cover, partiendo desde un grafo no dirigido. También recomendamos pensar un poco en cómo demostramos en clase que Camino Hamiltoniano era NP-Completo a partir de
Ciclo Hamiltoniano. 

2. Bin-Packing -> Subset Sum.

3. El problema de Hamiltonian Completition enuncia lo siguiente: Dado un Grafo G y un número K, ¿es posible hacer que el grafo G tenga un Ciclo Hamiltoniano agregándosele a lo sumo K aristas?
Demostrar que el problema de Hamiltonian Completition es un problema NP-Completo. Valga la redundancia, recordar que el problema de Ciclo Hamiltoniano es un problema NP-Completo.



# Programación Lineal

1. Implementar un algoritmo que resuelva el problema de 3-SAT: determinar si, dado un grupo de cláusulas de 3 términos (pudiendo ser complementos de variables), existe alguna asignación de valores de las variables tal que la disyunción de todas las cláusulas (que son todas conjunciones) evalúan a true.

2. Realizar un modelo de programación lineal que obtenga el mínimo Dominating Set de un Grafo no dirigido. En dicho grafo, cada vértice tiene un valor (positivo), y se quiere que dicho Dominating Set sea el de mínima suma de dichos valores.

3. El problema de Bin-Packing es el siguiente: dados n elementos de diferentes pesos pi se quiere ubicar a cada elemento en algún contenedor, donde cada contenedor tiene capacidad máxima M (todos los contenedores tienen la misma capacidad). Suponer que todos los pi son menores o iguales a M .

Implementar un modelo de programación lineal que permita determinar en qué contenedor va cada elemento, de forma de minimizar la cantidad de contenedores utilizados. Considerar que, como máximo, vas a usar n contenedores (es imposible tener que usar más). Indicar la cantidad de inecuaciones definidas.

4. El problema de Hitting Set Relajado es el mismo problema que Hitting Set, pero en el cual se permite que hayan hasta K conjuntos que no hayan sido “hitteados” (es decir, que ninguno de sus elementos sea parte del Hitting Set). 

Implementar un modelo de programación lineal que permita obtener un Hitting Set Relajado de tamaño mínimo (el valor de K pueden asumir que está definido en algún lado como una constante). Indicar la cantidad de inecuaciones definidas.

5. Manejamos un negocio que atiende clientes en Atenas y en Roma. Nos interesa cada mes decidir si operar en una u otra ciudad. Los costos de operación para cada mes pueden variar y son dados por 2 arreglos: A y R, con valores para todos los meses hasta n. Naturalmente, si en un mes operamos en una ciudad, y al siguiente en una distinta, habrá un costo fijo C por la mudanza. Dados los arreglos de costos de operación en Atenas (A) y Roma (R), implementar un modelo de programación lineal que determine qué meses se operará desde Atenas, y en cuáles desde Roma, de forma de minimizar el costo total. Indicar la cantidad de inecuaciones.

6. Recordamos el problema de Interval Scheduling: Dado un conjunto de charlas a dar, con un horario de inicio y fin cada una, determinar la máxima cantidad de charlas a dar de tal forma que no haya solapamiento de horarios entre ninguna de las elegidas.

Implementar un modelo de programación lineal que resuelva el problema de Interval Scheduling. Indicar la cantidad de inecuaciones definidas en el modelo. Pueden asumir que hay una función solapamientos(intervalo), que da todos los intervalos que se solapan con el intervalo, y la pueden usar en el modelo.

7. Se está formando una nueva comisión de actividades culturales de un pueblo. Cada habitante es miembro de 0 o más clubes, y de exactamente 1 partido político. Cada uno de los n clubes debe nombrar a un representante ante la nueva comisión de actividades culturales, con las siguientes restricciones: cada partido político no puede tener más de n2 simpatizantes en la comisión, y además queremos minimizar la cantidad simpatizantes a un mismo partido político; cada persona puede representar a solo un club, cada club debe estar representado por un miembro.

Implementar un modelo de programación lineal que dada la información de los habitantes (a qué clubes son miembros, a qué partido pertenecen), nos permita obtener los representantes válidos, que además minimicen la cantidad de simpatizantes a un mismo partido político. Indicar la cantidad de inecuaciones definidas en el modelo.

8. IS y VC minimo.

# Redes de Transporte

1. Codear FF

2. Seguimiento

3. Corte minimo

Para poder cortar con el juego del rival, Scaloni cuenta con información precisa minuto a minuto. En un momento dado, tiene la información perfecta de qué jugador puede darle un pase a cuál otro (independientemente de quién tenga la pelota) o marcar un gol. Scaloni quiere saber a qué jugador, o jugadores, es indispensable marcar para evitar que nos marquen un gol. Suponiendo que una jugada arranca en el arquero contrario, y que se tiene la información de qué jugador de ese equipo puede pasarle la pelota a cuál/es otro/s (incluyendo al arquero), considerando que esto no es necesariamente recíproco (no todos los jugadores pueden hacer los mismos pases o goles, ¿o vos podés dar los mismos pases que Messi?), y cuáles jugadores podrían marcar un gol en ese momento, indicar cuáles son los mínimos jugadores contrarios a marcar de tal forma que no sea posible que nos marquen un gol (no podemos marcar al arquero).

Resolver este problema utilizando redes de flujo. Pueden suponer que la función flujo(red, s, t) les devuelve tanto la asignación de flujo a cada arista, como también la Red Residual resultante de aplicar el algoritmo de Ford-Fulkerson. Indicar y justificar la complejidad del algoritmo planteado. Para todo el problema, considerar que, si bien hay un único arquero, podrían haber n jugadores de campo (simplemente para no quedarse con que son 10 nada más).

4. Bipartite Matching

Un plan de piso consiste de n interruptores y n luces con sus ubicaciones. Además, un diseño de iluminación es una asignación de interruptores y luces (qué luces controla cada interruptor). Un plan de piso es ergonómico si para él existe al menos un diseño de iluminación ergonómico. Que un diseño sea ergonómico significa que, para cada interruptor de luz que haya, este maneje una única luz (lámpara, lamparita, etc.), y esa luz sea además visible desde el lugar donde está el interruptor. En los ejemplos del dorso de este enunciado, el ejemplo de la izquierda es ergonómico, pero el de la derecha no. Implementar, utilizando redes de flujo, un algoritmo ergonomicidad(interruptores, luces) que permita determinar si el plan es ergonómico, o no. En caso que lo sea, devolver las asignaciones de (interuptor, luz) que correspondan. Suponer que existe una función visible(interruptor, luz) que determina si la luz es visible desde el interruptor, y que dicha función ejecuta en tiempo constante. Indicar y justificar la complejidad del algoritmo implementado. El análisis de la complejidad debe ser completo.

5. Caminos Disjuntos

Tenemos un grafo no dirigido que representa una grilla de n × n. Definimos que un vértice en la fila i y columna j es el vértice (i, j). Todos los vértices tienen exactamente 4 adyacentes, salvo los de los bordes, es decir los de la primera y última fila o columna.

Implementar una función que dado el grafo y m puntos iniciales distintos en la grilla (i1 , j1 ), · · · , (im , jm ), determine si existen m caminos disjuntos (de vértices) donde cada uno comience en un punto inicial, y termine en m puntos diferentes del borde. En los ejemplos del dorso, el de la izquierda tiene solución (la cuál se muestra) mientras que el de la derecha no tiene solución. Utilizar redes de flujo para resolver este problema. Indicar y justificar la complejidad del algoritmo implementado. Ejemplo en dorso de examen2025-c1-2.

6. Circulaciones con Demanda

Shane Hollander e Ilya Rozanov, las dos máximas estrellas y eternos rivales de la liga de hockey sobre hielo, deben organizar durante los playoffs la distribución de equipamiento oficial entre las distintas arenas donde se juegan los partidos. Cuentan con un grafo dirigido y pesado donde las aristas representan rutas terrestres y su peso indica la capacidad (en bolsos) del camión asignado a ese tramo. En cada vértice tenemos un valor w(v) que implica: si es positivo, se trata de un depósito desde el cual se pueden cargar hasta esa cantidad de bolsos; si es negativo, se trata de una arena que necesita recibir esa cantidad de bolsos para que se pueda disputar el partido; si es 0, es simplemente un punto de trasbordo donde se puede cambiar de camión.

Usando redes de flujo, implementar un algoritmo que reciba dicho grafo y determine si es posible cumplir con los requisitos de todas las arenas. No es necesario indicar cómo serían los traslados. Indicar y justificar la complejidad del algoritmo implementado. El análisis de la complejidad debe ser completo.


7. Circulaciones con Demanda y Cotas Mínimas

Suponer que tenemos una empresa que vende k productos y tenemos el historial de compras de cada cliente. Queremos enviar encuestas a n clientes para averiguar cuáles son los productos que más les gustan. 
Consideraciones: 

- Cada cliente será consultado por un subset de productos (y siempre que él/ella hayan comprado). 
- La cantidad de preguntas a un cliente i debe estar entre Ci y Ci'. 
- Para cada producto j deben haber entre Pj y Pj' consultas. 

# Reducciones

1. Bin-Packing es NP-Completo usando Subset Sum.
