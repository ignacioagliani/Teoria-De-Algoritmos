# Programación Dinámica

## Problemas Importantes y su Ecuación de Recurrencia

* Problema de la Mochila: 

* Problema de la Mochila (variante con precios): 

* Problema Escalones: 

* Problema del Cambio: 

* Schedulling con Pesos: $OPT(i) = \max \left(v_i + OPT(UCC), OPT(i - 1) \right)$. $UCC$: Ultima Charla Compatible.

* Juan el Vago: $OPT(i) = \max \left(v_i + OPT(i - 2), OPT(i - 1) \right)$. Casos Base: 0, 1 o 2 días de trabajo.

* Escalones (# de formas de subir $n$ escaleras con $j$ pasos): $OPT(i) = \sum\limits_{r = 1}^{j} OPT(i - r)$.
