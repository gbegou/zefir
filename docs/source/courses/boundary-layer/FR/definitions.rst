Définitions et ordres de grandeur
=================================

.. admonition:: Couche limite dynamique
   :class: important

   Région de l'écoulement proche de la paroi dans laquelle les effets d'inertie
   (advection) et les effets visqueux sont **du même ordre de grandeur**. Sa
   hauteur :math:`\delta` est la distance à la paroi qui sépare couche limite et
   écoulement extérieur.

L'équation de Navier-Stokes (voir :doc:`/courses/dynamics/FR/index`) s'écrit

.. math::

   \rho \frac{\partial \vec{v}}{\partial t} + \rho\,\overline{\overline{\mathrm{grad}}}\vec{v}\cdot\vec{v}
     = -\vec{\mathrm{grad}} P + \vec{\mathrm{div}}\,\overline{\overline{\sigma_v}}

Pour comparer l'inertie et la viscosité, on retient un terme représentatif de
chacune.

Ordre de grandeur de l'advection
--------------------------------

Le long d'une plaque de longueur :math:`L`, la vitesse varie d'une quantité de
l'ordre de :math:`U_\infty` sur une distance de l'ordre de :math:`L` :

.. math::

   \frac{\partial u}{\partial x} \propto \frac{\Delta u}{\Delta x} \propto \frac{U_\infty}{L}
   \qquad\Rightarrow\qquad
   \rho u \frac{\partial u}{\partial x} \propto \frac{\rho_\infty U_\infty^2}{L}

Ordre de grandeur de la diffusion
---------------------------------

Dans la direction normale, la vitesse passe de 0 à :math:`U_\infty` sur la
hauteur :math:`\delta`, donc
:math:`\tau_p = \mu \left.\frac{\partial u}{\partial y}\right|_{y=0} \propto \mu_\infty U_\infty / \delta`.
La contrainte :math:`\tau` s'annule en dehors de la couche limite :

.. math::

   \frac{\partial}{\partial y}\left( \mu \frac{\partial u}{\partial y} \right) = \frac{\partial \tau}{\partial y}
     \propto \frac{\tau_p}{\delta} \propto \frac{\mu_\infty U_\infty}{\delta^2}

Hauteur de la couche limite laminaire
-------------------------------------

Les deux effets sont du même ordre de grandeur dans la couche limite :

.. math::

   \frac{\text{advection}}{\text{diffusion}}
     \propto \frac{\rho_\infty U_\infty^2 / L}{\mu_\infty U_\infty / \delta^2}
     \simeq 1

.. admonition:: Hauteur de couche limite laminaire
   :class: important

   .. math::
      :label: cl-delta-ordre

      \delta \simeq \frac{L}{\sqrt{Re_L}},
      \qquad Re_L = \frac{U_\infty L}{\nu}

Expérimentalement on observe :math:`\delta \ll L` : c'est la **distorsion
géométrique**. Le concept de couche limite s'applique donc quand
:math:`Re_L \gg 1`.

.. list-table:: Exemples d'application de :eq:`cl-delta-ordre`
   :header-rows: 1

   * - Cas
     - :math:`U` (m/s)
     - :math:`L` (m)
     - :math:`\rho` (kg/m³)
     - :math:`\mu` (Pa.s)
     - :math:`\delta` (mm)
   * - 1. Air en altitude, :math:`M_\infty = 0{,}7`
     - 210
     - 10
     - 0,45
     - :math:`1{,}47\,10^{-5}`
     - 1,25
   * - 2. Air au sol, 130 km/h
     - 36
     - 5
     - 1,25
     - :math:`1{,}85\,10^{-5}`
     - 1,43
   * - 3. Eau de mer, 37 km/h
     - 10,3
     - 70
     - 1025
     - :math:`1{,}05\,10^{-3}`
     - 2,64
   * - 4. Air au sol, 300 km/h
     - 83
     - 200
     - 1,25
     - :math:`1{,}85\,10^{-5}`
     - 5,97

.. note::

   À ces nombres de Reynolds, la couche limite réelle est turbulente sur presque
   toute la longueur, et bien plus épaisse : voir :doc:`turbulente`.

Ordre de grandeur de la vitesse verticale
-----------------------------------------

On pose des variables adimensionnées, toutes d'ordre 1 :

.. math::
   :label: cl-adim

   &\overline{x} = \frac{x}{L}, \quad
   \overline{y} = \frac{y}{\delta} = \frac{y}{L}\sqrt{Re_L}, \quad
   \overline{u} = \frac{u}{U_\infty} \\
   &\overline{v} = \frac{v}{v_\infty}, \quad
   \overline{t} = t\,\frac{U_\infty}{L}, \quad
   \overline{\rho} = \frac{\rho}{\rho_\infty}

L'équation de continuité devient, après simplification par
:math:`\rho_\infty U_\infty / L` :

.. math::

   \frac{\partial \overline{\rho}}{\partial \overline{t}} + \frac{\partial \overline{\rho}\,\overline{u}}{\partial \overline{x}}
     + \sqrt{Re_L}\,\frac{v_\infty}{U_\infty}\,\frac{\partial \overline{\rho}\,\overline{v}}{\partial \overline{y}} = 0

Pour que cette équation ne soit pas triviale, il faut conserver tous les termes,
donc :math:`\sqrt{Re_L}\, v_\infty / U_\infty \simeq 1` :

.. math::
   :label: cl-v-ordre

   v \propto \frac{U_\infty}{\sqrt{Re_L}}

La vitesse verticale est :math:`\sqrt{Re_L}` fois plus petite que la vitesse
longitudinale : c'est la **distorsion cinématique**.

Analogie dynamique et thermique
-------------------------------

Considérons un fluide entre deux plaques distantes de :math:`\Delta`, en
régime permanent, incompressible, non pesant et invariant selon
:math:`\vec{e}_x` et :math:`\vec{e}_z`. Dans un cas les plaques glissent aux vitesses
:math:`U_1` et :math:`U_2` ; dans l'autre le fluide est au repos et les plaques
sont aux températures :math:`T_1` et :math:`T_2`.

.. list-table::
   :header-rows: 1
   :widths: 24 38 38

   * -
     - Dynamique
     - Thermique
   * - Équation
     - :math:`\mu\, \dfrac{\partial^2 u}{\partial y^2} = 0`
     - :math:`\lambda_c\, \dfrac{\partial^2 T}{\partial y^2} = 0`
   * - Solution
     - :math:`u = U_1 + (U_2 - U_1)\dfrac{y}{\Delta}`
     - :math:`T = T_1 + (T_2 - T_1)\dfrac{y}{\Delta}`
   * - Grandeur à la paroi
     - :math:`\tau_p = \mu \dfrac{U_2 - U_1}{\Delta} = \nu\, \dfrac{\rho U_2 - \rho U_1}{\Delta}`
     - :math:`\Phi_p = -\lambda_c \dfrac{T_2 - T_1}{\Delta} = -a\, \dfrac{\rho h_2 - \rho h_1}{\Delta}`
   * - Quantité transportée
     - quantité de mouvement :math:`\rho u`
     - énergie :math:`\rho h`
   * - Diffusivité
     - :math:`\nu = \dfrac{\mu}{\rho}`
     - :math:`a = \dfrac{\lambda_c}{\rho C_p}`

.. admonition:: Nombre de Prandtl
   :class: important

   Il quantifie la capacité d'un fluide à diffuser la quantité de mouvement par
   rapport à sa capacité à diffuser la chaleur :

   .. math::
      :label: cl-prandtl-nombre

      P_r = \frac{\nu}{a} = \frac{\mu C_p}{\lambda_c}

   Pour l'air, :math:`P_r = 0{,}725 \simeq 1`.

Couche limite thermique
-----------------------

La couche limite thermique est la région proche de la paroi dans laquelle les
effets d'inertie et de diffusion **thermique** sont du même ordre de grandeur.
Le même raisonnement donne

.. math::
   :label: cl-delta-thermique

   \delta_T \simeq \frac{L}{\sqrt{Pe_L}}, \qquad
   Pe_L = \frac{U_\infty L}{a}
   \qquad\Rightarrow\qquad
   \frac{\delta_T}{\delta} \simeq \frac{1}{\sqrt{P_r}}

où :math:`Pe_L` est le nombre de Péclet. Pour l'air, les deux couches limites ont
donc des hauteurs voisines.
