Plaque plane laminaire : solution de Blasius
============================================

Hypothèses
----------

La couche limite de plaque plane laminaire incompressible correspond au cas
:math:`\rho = cte` et :math:`dP/dx = 0`, donc :math:`u_e = cte` d'après
:eq:`cl-euler-exterieur`. Les équations de Prandtl deviennent

.. math::
   :label: cl-blasius-systeme

   \frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} = 0, \qquad
   u\frac{\partial u}{\partial x} + v\frac{\partial u}{\partial y} = \nu\frac{\partial^2 u}{\partial y^2}

soit un système à deux inconnues (:math:`u` et :math:`v`) et deux variables
(:math:`x` et :math:`y`).

Changement de variables
-----------------------

**De deux inconnues à une.** La fonction de courant :math:`\psi`, telle que
:math:`u = \frac{\partial \psi}{\partial y}` et :math:`v = -\frac{\partial \psi}{\partial x}`, vérifie automatiquement
l'équation de continuité.

**De deux variables à une.** On pose

.. math::
   :label: cl-blasius-variables

   \eta = \frac{y}{\Delta(x)}, \qquad
   \Delta(x) = \frac{\sqrt 2\,x}{\sqrt{Re_x}}, \qquad
   f(\eta) = \frac{\psi}{u_e\,\Delta(x)}

.. admonition:: Équation de Blasius
   :class: important

   .. math::
      :label: cl-blasius

      f''' + f f'' = 0, \qquad
      f(0) = 0, \quad f'(0) = 0, \quad f'(\eta_{max}) = 1

   avec

   .. math::

      \frac{u}{u_e} = f', \qquad
      \frac{v}{u_e}\sqrt{Re_x} = \frac{1}{\sqrt 2}\left(\eta f' - f\right)

.. admonition:: Démonstration
   :collapsible: closed

   Les dérivées de :math:`\eta` et :math:`\Delta` sont

   .. math::

      \frac{\partial \eta}{\partial y} = \frac{1}{\Delta}, \qquad
      \frac{\partial \eta}{\partial x} = -\eta\frac{\Delta'}{\Delta}, \qquad
      \Delta\Delta' = \frac{\nu}{u_e}

   Les vitesses s'en déduisent :

   .. math::

      u = \frac{\partial}{\partial y}(u_e\Delta f) = u_e f', \qquad
      v = -\frac{\partial}{\partial x}(u_e\Delta f) = u_e\Delta'\left(\eta f' - f\right)

   puis les trois termes de l'équation de quantité de mouvement :

   .. math::

      u\frac{\partial u}{\partial x} &= -u_e^2\,\eta\frac{\Delta'}{\Delta} f' f'' \\
      v\frac{\partial u}{\partial y} &= u_e^2\,\eta\frac{\Delta'}{\Delta} f' f''
                   - u_e^2\frac{\Delta'}{\Delta} f f'' \\
      \nu\frac{\partial^2 u}{\partial y^2} &= \frac{\nu u_e}{\Delta^2} f'''

   En les rassemblant, :math:`f''' + \dfrac{u_e}{\nu}\Delta\Delta' f f'' = 0`,
   soit :math:`f''' + f f'' = 0`.

Les conditions aux limites viennent de l'adhérence (:math:`u = v = 0` à la paroi)
et du raccord à l'écoulement extérieur (:math:`u = u_e`).

Résolution numérique
--------------------

On sait intégrer un système d'équations différentielles d'ordre 1 à partir de
conditions **initiales** (Euler, Runge-Kutta). Deux obstacles se présentent.

1. L'équation est d'ordre 3. On la remplace par trois équations d'ordre 1 :

   .. math::

      F = \begin{bmatrix} f \\ f' \\ f'' \end{bmatrix}
      \quad\Rightarrow\quad
      F' = \begin{bmatrix} f' \\ f'' \\ -f f'' \end{bmatrix}

2. Une des conditions est donnée en :math:`\eta_{max}` et non à la paroi. On
   suppose :math:`f''(0)` connue, on intègre jusqu'à :math:`\eta_{max}`, puis on
   corrige :math:`f''(0)` jusqu'à obtenir :math:`f'(\eta_{max}) = 1`. C'est la
   **méthode de tir**.

Les deux méthodes sont détaillées en annexe : :doc:`resolution-numerique`.

.. literalinclude:: blasius.py
   :language: python
   :caption: blasius.py

Le programme affiche :

.. code-block:: text

   f''(0) = 0.4696  eta_delta = 3.66
   I1 = 1.217  I_theta = 0.4696

Grandeurs caractéristiques
--------------------------

On note :math:`\eta_\delta` la valeur de :math:`\eta` à la frontière, ici définie
par :math:`u/u_e = 0{,}994`, et

.. math::

   I_1 = \int_0^{\eta_\delta} (1 - f')\,d\eta = 1{,}217, \qquad
   I_\theta = \int_0^{\eta_\delta} f'(1 - f')\,d\eta = 0{,}4696

Les grandeurs de couche limite s'en déduisent avec :math:`dy = \Delta\,d\eta` :

.. math::

   \tau_p &= \mu u_e \frac{\partial \eta}{\partial y} f''(0)
     = \mu u_e \frac{\sqrt{Re_x}}{\sqrt 2\,x} f''(0) \\
   C_f &= \frac{\sqrt 2\,f''(0)}{\sqrt{Re_x}}, \qquad
   \delta = \eta_\delta\,\Delta, \qquad
   \delta_1 = I_1\,\Delta, \qquad
   \theta = I_\theta\,\Delta

.. admonition:: Plaque plane laminaire incompressible
   :class: important

   .. math::
      :label: cl-plaque-laminaire

      \delta = 5{,}2\,\frac{x}{\sqrt{Re_x}}, \quad
      \delta_1 = 1{,}72\,\frac{x}{\sqrt{Re_x}}, \quad
      \theta = 0{,}664\,\frac{x}{\sqrt{Re_x}}, \quad
      C_f = \frac{0{,}664}{\sqrt{Re_x}}

.. note::

   Le coefficient de :math:`\delta` dépend du critère choisi sur
   :math:`u/u_e` : :math:`\delta_{0{,}99} = 4{,}91\,x/\sqrt{Re_x}`,
   :math:`\delta_{0{,}995} = 5{,}27\,x/\sqrt{Re_x}`,
   :math:`\delta_{0{,}999} = 6{,}01\,x/\sqrt{Re_x}`.

Comme :math:`\eta` est proportionnel à :math:`y/\delta`, le profil
:math:`u/u_e` ne dépend que de :math:`y/\delta` : les profils de vitesse sont
**auto-similaires**.
