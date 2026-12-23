Annexe — Résolution numérique de l'équation de Blasius
======================================================

Cette annexe détaille les deux méthodes utilisées par le programme du chapitre
:doc:`plaque-plane`.

Intégration d'une équation différentielle ordinaire
---------------------------------------------------

On connaît la fonction :math:`y'(t, y)` et la valeur initiale :math:`y_0`, et on
avance de :math:`t_n` à :math:`t_{n+1} = t_n + dt`. La variable :math:`y` peut être
un vecteur.

**Méthode d'Euler.** La pente est évaluée au début du pas :

.. math::

   k_1 = y'(t_n, y_n)\,dt, \qquad y_{n+1} = y_n + k_1

**Runge-Kutta d'ordre 2.** On utilise la pente au milieu du pas, estimée à partir
de :math:`k_1` :

.. math::

   k_2 = y'\left(t_n + \frac{dt}{2},\, y_n + \frac{k_1}{2}\right)dt,
   \qquad y_{n+1} = y_n + k_2

**Runge-Kutta d'ordre 4.** La pente est une moyenne pondérée de quatre
évaluations :

.. math::

   k_1 &= y'(t_n, y_n)\,dt \\
   k_2 &= y'\left(t_n + \tfrac{dt}{2},\, y_n + \tfrac{k_1}{2}\right)dt \\
   k_3 &= y'\left(t_n + \tfrac{dt}{2},\, y_n + \tfrac{k_2}{2}\right)dt \\
   k_4 &= y'(t_n + dt,\, y_n + k_3)\,dt \\
   y_{n+1} &= y_n + \frac{1}{6}\left(k_1 + 2k_2 + 2k_3 + k_4\right)

Méthode de Newton-Raphson
-------------------------

On cherche :math:`x` tel que :math:`f(x) = 0`. À chaque itération, on remplace la
fonction par sa tangente en :math:`x_i` et on prend la racine de cette droite :

.. math::
   :label: cl-newton

   0 = f(x_i) + f'(x_i)(x_{i+1} - x_i)
   \quad\Rightarrow\quad
   x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}

On s'arrête quand :math:`x_i` n'évolue plus
(:math:`|x_{i+1} - x_i| < \varepsilon_x`), quand :math:`f(x_i)` est assez proche de
0 (:math:`|f(x_i)| < \varepsilon_f`), ou quand un nombre maximal d'itérations est
atteint.

**Méthode de la sécante.** Si :math:`f'` n'est pas connue, on la remplace par la
pente de la droite passant par les deux derniers points calculés :

.. math::

   f'(x_i) \simeq \frac{f(x_i) - f(x_{i-1})}{x_i - x_{i-1}}

**Méthode de Halley.** Si :math:`f'` et :math:`f''` sont connues, on approche la
fonction par un polynôme de degré 2 :

.. math::

   x_{i+1} = x_i - \frac{2 f(x_i) f'(x_i)}{2 f'(x_i)^2 - f(x_i) f''(x_i)}

Application à l'équation de Blasius
-----------------------------------

Pour une valeur donnée de :math:`f''(0)`, l'intégration de l'équation fournit
:math:`f'(\eta_{max})`. On définit donc

.. math::

   g_{NR} : f''(0) \mapsto f'(\eta_{max}) - 1

dont on cherche la racine. Sa dérivée n'est pas connue : on utilise la méthode de
la sécante.

Avec le package ``zefir``
-------------------------

Les profils du cours se recalculent avec ``zefir.boundary_layer`` :

.. code-block:: python

   from zefir.boundary_layer import falkner_skan, flat_plate, turbulent_profile

   plaque = flat_plate()
   plaque.wall_shear          # f''(0) = 0,4696
   plaque.velocity([1, 2, 3]) # u/u_e pour trois valeurs de eta

   profils = falkner_skan(attached=[0.5, 0, -0.16], reversed_flow=[-0.16])
   profils["attached", -0.16].velocity(2.0)

   turbulent = turbulent_profile(re_theta=1e4)
   turbulent.y, turbulent.u   # y+ et u+
