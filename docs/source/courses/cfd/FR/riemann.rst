Problème de Riemann et solveurs
===============================

Lien avec un calcul réel
------------------------

Chaque maille porte un état moyen : de part et d'autre d'une face, il y a deux états
constants différents, :math:`W_L = (\rho_L, u_L, p_L)` et
:math:`W_R = (\rho_R, u_R, p_R)`, où :math:`u` est la vitesse selon la normale à la face.
**Une face du maillage est un tube à choc local.**

Le flux à la face est tiré de la solution de ce problème 1D. Un calcul complet comporte
autant de tubes à choc que de faces, résolus à chaque itération.

Tube à choc
-----------

Le problème de Riemann décrit l'évolution d'un écoulement non visqueux quand deux parties
d'un domaine 1D sont séparées par une discontinuité. Le système à résoudre est non
linéaire et couplé, ce sont les équations d'Euler 1D instationnaires :

.. math::
   :label: cfd-euler-1d

   &\frac{\partial \rho}{\partial t} + \frac{\partial (\rho u)}{\partial x} = 0 \\
   &\frac{\partial (\rho u)}{\partial t} + \frac{\partial (\rho u^2)}{\partial x} + \frac{\partial p}{\partial x} = 0 \\
   &\frac{\partial (\rho E)}{\partial t} + \frac{\partial (\rho u h_i)}{\partial x} = 0

où :math:`h_i` est l'enthalpie totale. Ce problème admet une solution exacte, ce qui en
fait un cas de référence pour comparer les schémas.

.. figure:: /_static/figures/cfd/tube_choc_0.png
   :width: 100%
   :alt: État initial du tube à choc

   État initial : :math:`\rho_L = 1` kg/m³, :math:`p_L = 10^5` Pa ;
   :math:`\rho_R = 0{,}125` kg/m³, :math:`p_R = 10^4` Pa ; fluide au repos.

.. figure:: /_static/figures/cfd/tube_choc_2.png
   :width: 100%
   :alt: Solution exacte du tube à choc

   Solution exacte : vitesse, pression et masse volumique.

Trois ondes se propagent :

- une **onde de détente** vers la gauche ;
- une **discontinuité de contact** vers la droite : seule la masse volumique varie ;
- un **choc** vers la droite.

.. raw:: html

   <video controls muted playsinline style="width: 100%"
          poster="../../../_static/figures/cfd/tube_a_choc.png"
          src="../../../_static/figures/cfd/tube_a_choc.mp4"></video>

*Tube à choc de 0 à 10 ms : solution exacte et schéma de Godunov.*

`Tube à choc avec curseurs <../../../_static/notebooks/shock_tube/index.html>`_ : rapports de
pression et de masse volumique, flux, ordre, maillage et CFL au choix. Le calcul se fait
dans le navigateur, l'ouverture prend quelques dizaines de secondes.

L'information se propage donc dans les deux sens. Un décentrement selon le seul signe de la
vitesse ne suffit plus : il faut séparer les ondes.

Schéma de Godunov
-----------------

Le schéma de Godunov (1959) applique directement cette idée :

1. à l'instant :math:`t^n`, la solution est constante dans chaque maille ;
2. le problème de Riemann est résolu exactement à chaque interface pendant
   :math:`\Delta t` ;
3. la solution est moyennée sur chaque maille :

   .. math::

      \overline{u}_i^{\,n+1} = \frac{1}{\Delta x}
        \int_{x_{i-1/2}}^{x_{i+1/2}} u(x)\,dx

Les ondes issues d'une interface ne doivent pas atteindre l'interface voisine pendant
:math:`\Delta t`, d'où :math:`CFL \leq 1`. Le flux numérique de Godunov est le flux de la
solution exacte à l'interface.

Familles de solveurs
--------------------

.. list-table::
   :header-rows: 1
   :widths: 22 42 36

   * - Famille
     - Principe
     - Exemples
   * - Godunov
     - problème de Riemann résolu exactement à chaque interface
     - Godunov (1959)
   * - *Flux Difference Splitting* (FDS)
     - problème de Riemann approché (linéarisé), moins coûteux
     - Roe (1981), Osher (1982)
   * - *Flux Vector Splitting* (FVS)
     - flux séparé en ondes allant vers la droite et vers la gauche, schéma FOU sur
       chacune
     - Steger et Warming (1981), Van Leer (1982), AUSM (Liou et Steffen, 1993)

Pour les méthodes FVS, l'idée s'écrit sur un scalaire :

.. math::

   \frac{d\overline{u}_i}{dt} = -\frac{1}{\Delta x}\left[
     a^+\left( \overline{u}_i - \overline{u}_{i-1} \right)
     + a^-\left( \overline{u}_{i+1} - \overline{u}_i \right) \right]

où :math:`a^+ \geq 0` et :math:`a^- \leq 0` sont calculées à partir des propriétés
physiques des équations d'Euler.

Ces schémas sont d'ordre 1 en espace : l'ordre 2 vient de la reconstruction MUSCL
:eq:`cfd-muscl`.

Comparaison
-----------

.. figure:: /_static/figures/cfd/comparaison_schemas.png
   :width: 80%
   :alt: Masse volumique dans le tube à choc pour trois schémas

   Tube à choc, 100 mailles, masse volumique à :math:`t = 10` ms.

- **Lax-Friedrichs** (ordre 1) : robuste, mais très diffusif. Le choc et le contact sont
  étalés.
- **Godunov** (ordre 1) : discontinuités mieux capturées, encore diffusif.
- **Godunov et MUSCL limité** (ordre 2) : proche de la solution exacte, sans oscillation.

Le maillage et le pas de temps sont les mêmes : le solveur de Riemann et l'ordre de la
reconstruction fixent la diffusion numérique.

Le calcul se refait avec le package ``zefir`` :

.. code-block:: python

   from zefir.compressible import SOD_LEFT, SOD_RIGHT, exact_riemann, shock_tube

   calcul = shock_tube(SOD_LEFT, SOD_RIGHT, t=0.010, n=100, domain=(-5, 10), x0=0,
                       flux="godunov", muscl=True)
   exact = exact_riemann(SOD_LEFT, SOD_RIGHT, calcul.x / 0.010)
   rho, u, p = calcul.w.T

Les flux disponibles sont ``"lax-friedrichs"``, ``"van-leer"`` et ``"godunov"``.

Bilan
-----

.. admonition:: Calcul du résidu
   :class: important

   1. **Reconstruction** : des moyennes :math:`\overline{W}_i` aux états :math:`W_L` et
      :math:`W_R` à chaque face (MUSCL et limiteur).
   2. **Solveur de Riemann** : flux :math:`F^\star(W_L, W_R)` (Roe, AUSM, Van Leer).
   3. **Bilan** : :math:`R_i = -\dfrac{1}{\Omega_i}\sum \vec{F}^\star\cdot\vec{n}\,S`.

Dans Fluent, *First Order Upwind* correspond à l'absence de reconstruction (robuste mais
diffusif) et *Second Order Upwind* à une reconstruction linéaire avec limiteur. Le choix du
solveur de Riemann (*Flux Type* : Roe-FDS, AUSM) n'existe qu'avec le solveur
*density-based*.
