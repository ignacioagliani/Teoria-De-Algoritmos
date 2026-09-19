# Greedy

## Problemas Importantes y su Solución

* *Maximizar Charlas* -> Ordenar por Horario de Fin (no Reversed) e ir colocando las que no se intersequen. Es óptimo y lineal. Podría ser cuadrático si piden horarios circulares.

* *Minimizar Aulas* -> Ordenar por horario de inicio (no Reversed) e ir colocando las que no se intersecan. Es óptimo y lineal.

* *Mochila sin Fraccionar* -> Ordenar por ratio valor/peso e ir colocando mientras haya espacio. No es óptimo y es lineal.

* *Mochila Fraccionable* -> Ordenar por ratio valor/peso y meter hasta que no haya lugar. Es óptimo y lineal.

* *Antenas en Ruta* -> Ordenar por km (no reversed). Una vez detecto la primer casa, me muevo al medio y ahí coloco la antena. Después me muevo a la siguinte casa no cubierta y repito.

* *Cambio* -> Ordenar por monedas (Reversed: mas grandes primero) y dar la moneda mas grande posible. No es óptimo para todos los sistemas monetarios, solo algunos.

* *Bolsa Super* -> Ordenar items por peso (no reversed) e ir armando bolsitas. Cuando un item ya no entre, la cerramos y armamos otra. Nunca es óptimo y es lineal.
