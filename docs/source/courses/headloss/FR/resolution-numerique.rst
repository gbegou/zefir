Résolution numérique des formes implicites
==========================================

Position du problème
--------------------

La formule de Colebrook-White :eq:`colebrook` est implicite :

.. math::

   \frac{1}{\sqrt{\Lambda}} = -2\log\left[
     \frac{\varepsilon/D}{3{,}71} + \frac{2{,}51}{Re\sqrt{\Lambda}} \right]
   \qquad (Re > 4000)

qu'on réécrit comme la recherche d'un zéro :

.. math::
   :label: colebrook-zero

   \frac{1}{\sqrt{\Lambda}} + 2 \log_{10}\left[
     \frac{\varepsilon/D}{3{,}71} + \frac{2{,}51}{Re\sqrt{\Lambda}} \right] = 0

Pour :math:`\varepsilon/D` et :math:`Re` donnés, on cherche donc le zéro d'une
fonction de :math:`\Lambda`.

Méthode de Newton-Raphson
-------------------------

On approche :math:`f` au voisinage de :math:`x_i` par sa tangente

.. math::

   y_i(x) = f(x_i) + f'(x_i)(x - x_i)

et :math:`x_{i+1}` est choisi tel que :math:`y_i(x_{i+1}) = 0`, d'où

.. admonition:: Itération de Newton-Raphson
   :class: important

   .. math::
      :label: newton

      x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}

.. figure:: /_static/figures/pertes-de-charge/newton_raphson.png
   :width: 70%
   :alt: Méthode de Newton-Raphson

   Construction géométrique des itérés de Newton-Raphson.

On itère jusqu'à l'un des trois critères d'arrêt :

- nombre d'itérations maximal ``itemax`` atteint ;
- pas d'évolution de :math:`x_i` : :math:`|x_i - x_{i+1}| < \varepsilon_x` ;
- :math:`f(x_i)` assez proche de zéro : :math:`|f(x_i)| < \varepsilon_f`.

Variantes
---------

**Méthode de la sécante** — si :math:`f'` est inconnue, on la remplace par le
coefficient directeur entre les deux derniers points évalués :

.. math::

   f'(x_i) \simeq \frac{f(x_i) - f(x_{i-1})}{x_i - x_{i-1}}

.. figure:: /_static/figures/pertes-de-charge/secante.png
   :width: 70%
   :alt: Méthode de la sécante

   Variante de la sécante.

**Méthode de Halley** — si :math:`f'` *et* :math:`f''` sont connues, on approche
:math:`f` par un polynôme de degré 2 :

.. math::

   x_{i+1} = x_i - \frac{2 f(x_i) f'(x_i)}{2 [f'(x_i)]^2 - f(x_i) f''(x_i)}

Mise en œuvre en Python
-----------------------

Mise en place du problème
^^^^^^^^^^^^^^^^^^^^^^^^^

Haaland :eq:`haaland` fournit un excellent point de départ pour l'itération.

.. code-block:: python

   import numpy as np

   eps_d = 1e-1
   rey = 0.5e6


   def haaland(eps_d, rey):
       return 1. / (1.8 * np.log10((eps_d / 3.7)**1.1 + 6.9 / rey))**2


   def fun(x):
       return 1. / np.sqrt(x) + 2 * np.log10(eps_d / 3.71
                                             + 2.51 / (rey * np.sqrt(x)))


   def dfun(x):
       deltax = 1e-5
       return (fun(x + deltax) - fun(x)) / deltax

Méthode de Newton « à la main »
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

   itemax = 100
   eps_x = 1e-3
   eps_f = 1e-5

   x_i = haaland(eps_d, rey)
   for i in range(itemax):
       f_i = fun(x_i)
       if abs(f_i) < eps_f:
           print(f'f close enough to zero {f_i}')
           break
       df_i = dfun(x_i)
       dx = -f_i / df_i
       if abs(dx) < eps_x:
           print(f'dx too low {dx}')
           break
       x_i += dx
   f_i = fun(x_i)

Méthode de Newton de scipy
^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

   import scipy.optimize as sco

   x_i = haaland(eps_d, rey)
   out = sco.newton(fun, x_i, tol=eps_x, maxiter=itemax)
   print(out)

Voir https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.newton.html

.. note::

   ``dfun`` approche la dérivée par différence finie décentrée. C'est donc en
   pratique une méthode de la sécante à pas fixe plutôt qu'un Newton exact —
   suffisant ici, la convergence restant très rapide depuis l'initialisation de
   Haaland.
