Schéma spatial
==============

Le schéma spatial calcule le flux numérique :math:`F^\star` à chaque face à partir des
mailles voisines. On l'étudie sur l'équation la plus simple.

Advection linéaire 1D
---------------------

.. math::
   :label: cfd-advection

   \frac{\partial \phi}{\partial t} + \frac{\partial F}{\partial x} = 0, \qquad F = a\phi, \quad a > 0

La solution exacte est un transport sans déformation à la vitesse :math:`a`. Sur des
mailles de taille :math:`\Delta x`, la forme semi-discrète :eq:`cfd-semi-discrete`
devient

.. math::

   \Delta x\,\frac{d\overline{\phi}_i}{dt} = F^\star_{i-1/2} - F^\star_{i+1/2}

Tout le problème est de choisir :math:`F^\star_{i+1/2}`.

**Schéma décentré amont d'ordre 1** (FOU, *First Order Upwind*). On prend la valeur de la
maille située en amont :

.. math::

   F^\star_{i+1/2} = a\,\overline{\phi}_i
   \quad\Rightarrow\quad
   \frac{d\overline{\phi}_i}{dt} = -\frac{a}{\Delta x}\left( \overline{\phi}_i - \overline{\phi}_{i-1} \right)

**Schéma centré d'ordre 2** (SOC, *Second Order Centered*). On prend la moyenne des deux
mailles adjacentes :

.. math::

   F^\star_{i+1/2} = \frac{a}{2}\left( \overline{\phi}_i + \overline{\phi}_{i+1} \right)
   \quad\Rightarrow\quad
   \frac{d\overline{\phi}_i}{dt} = -\frac{a}{2\Delta x}\left( \overline{\phi}_{i+1} - \overline{\phi}_{i-1} \right)

On retrouve les schémas de différences finies décentré d'ordre 1 et centré d'ordre 2. Le
nombre :math:`a\Delta t/\Delta x` est appelé **CFL** (Courant-Friedrichs-Lewy). Il
conditionne la stabilité de l'intégration temporelle (:doc:`integration-temporelle`).

Diffusion numérique
-------------------

Avec le schéma FOU, Euler explicite et :math:`CFL = 0{,}5`, la nouvelle valeur d'une maille
est la moyenne de sa valeur et de celle de la maille amont. Un créneau advecté vers la
droite devient :

.. list-table::
   :stub-columns: 1

   * - pas 0
     - 0
     - 0
     - 1
     - 1
     - 1
     - 0
     - 0
     - 0
     - 0
   * - pas 1
     - 0
     - 0
     - 0,5
     - 1
     - 1
     - 0,5
     - 0
     - 0
     - 0
   * - pas 2
     - 0
     - 0
     - 0,25
     - 0,75
     - 1
     - 0,75
     - 0,25
     - 0
     - 0
   * - pas 3
     - 0
     - 0
     - 0,125
     - 0,5
     - 0,875
     - 0,875
     - 0,5
     - 0,125
     - 0

Le créneau s'arrondit et s'aplatit à chaque pas, alors que l'équation ne contient pas de
diffusion : c'est la **diffusion numérique**. Raffiner le maillage la réduit sans la
supprimer.

Le schéma centré utilise aussi la maille aval, d'où l'information ne vient pas : il crée
des oscillations.

.. raw:: html

   <video controls muted playsinline style="width: 100%"
          poster="../../../_static/figures/cfd/advection.png"
          src="../../../_static/figures/cfd/advection.mp4"></video>

*Advection d'un créneau et d'une gaussienne sur un tour complet (100 mailles).*

.. list-table::
   :header-rows: 1

   * - Schéma
     - Avantage
     - Inconvénient
   * - Ordre 1 (FOU)
     - stable
     - très diffusif : le créneau s'étale
   * - Ordre 2 centré
     - plus précis
     - oscillations non physiques
   * - Ordre 2 avec limiteur
     - précis et sans oscillation
     - schéma non linéaire

Limiteur de pente
-----------------

.. admonition:: Théorème de Godunov (1959)
   :class: important

   Un schéma linéaire qui ne crée pas d'oscillation est au mieux d'ordre 1.

Pour monter en ordre sans osciller, le schéma doit donc être **non linéaire**, c'est-à-dire
s'adapter localement à la solution. C'est le rôle du limiteur de pente :

- là où la solution est régulière, une pente est reconstruite dans la maille : ordre 2 ;
- près d'un extremum ou d'un choc, la pente est écrêtée : retour local à l'ordre 1.

Par exemple, avec :math:`a` et :math:`b` les pentes à gauche et à droite de la maille :

.. math::
   :label: cfd-minmod

   \mathrm{minmod}(a, b) = \begin{cases}
     0 & \text{si } ab \leq 0 \\
     \mathrm{signe}(a)\,\min(|a|, |b|) & \text{sinon}
   \end{cases}

Reconstruction MUSCL
--------------------

Dans la méthode MUSCL (Van Leer, 1979), la valeur constante dans chaque maille est
remplacée par une droite de pente limitée. On obtient **deux états** à la face
:math:`i + 1/2` :

.. math::
   :label: cfd-muscl

   u^L_{i+1/2} &= \overline{u}_i + \frac{1}{2}\,\mathrm{minmod}
     \left( \overline{u}_i - \overline{u}_{i-1},\; \overline{u}_{i+1} - \overline{u}_i \right) \\
   u^R_{i+1/2} &= \overline{u}_{i+1} - \frac{1}{2}\,\mathrm{minmod}
     \left( \overline{u}_{i+1} - \overline{u}_i,\; \overline{u}_{i+2} - \overline{u}_{i+1} \right)

.. figure:: /_static/figures/cfd/muscl.png
   :width: 75%
   :alt: Reconstruction des états gauche et droit à la face

   Reconstruction des états gauche et droit.

Le schéma FOU correspond à une reconstruction constante : :math:`u^L = \overline{u}_i` et
:math:`u^R = \overline{u}_{i+1}`. Avec MUSCL, le stencil passe à 4 mailles pour le flux à une
face.

L'écart :math:`u^R - u^L` est faible si la solution est régulière, fort dans un choc.
Chaque face porte donc une discontinuité entre deux états : c'est un petit tube à choc,
et le flux s'obtient en résolvant un **problème de Riemann** (:doc:`riemann`).
