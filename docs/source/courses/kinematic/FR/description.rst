Description d'un fluide en mouvement
====================================

Approches lagrangienne et eulérienne
------------------------------------

**Approche lagrangienne.** On suit une particule fluide identifiée dans son
mouvement : les inconnues sont les positions :math:`\vec{x}(t)` de chaque
particule. C'est le point de vue du bouchon qui descend la rivière.

**Approche eulérienne.** On se place en un point fixe de l'espace et on observe
le fluide qui y défile : les inconnues sont les champs
:math:`\vec{v}(x, y, z, t)`, :math:`P(x, y, z, t)`, etc. C'est le point de vue
du pont sous lequel passe la rivière. C'est la description retenue dans tout ce
cours.

Dérivée particulaire
--------------------

Le passage d'une description à l'autre se fait par la **dérivée particulaire**,
qui mesure la variation d'une grandeur en suivant la particule.

Pour un champ scalaire :math:`f(x, y, z, t)` :

.. math::
   :label: derivee-particulaire-scalaire

   \frac{\mathrm{D}f}{\mathrm{D}t}
     = \underbrace{\frac{\partial f}{\partial t}}_{\text{variation locale}}
     + \underbrace{\vec{\mathrm{grad}}\, f \cdot \vec{v}}_{\text{variation convective}}

Pour un champ vectoriel :math:`\vec{F}(x, y, z, t)` :

.. math::
   :label: derivee-particulaire-vectorielle

   \frac{\mathrm{D}\vec{F}}{\mathrm{D}t}
     = \frac{\partial \vec{F}}{\partial t}
     + \left( \vec{v} \cdot \vec{\mathrm{grad}} \right) \vec{F}

.. note::

   La variation locale est nulle en écoulement **permanent**
   (:math:`\partial/\partial t = 0`). La variation convective, elle, ne l'est
   pas : une particule peut accélérer dans un écoulement permanent simplement
   en se déplaçant vers une région où la vitesse est plus grande — c'est le cas
   dans un convergent.

Lignes de courant, trajectoires, lignes d'émission
--------------------------------------------------

Ligne de courant
^^^^^^^^^^^^^^^^

Une **ligne de courant** (*streamline*) est tangente en chaque point au vecteur
vitesse, à un instant donné :

.. math::
   :label: ligne-de-courant

   \vec{v} \wedge \mathrm{d}\vec{l} = \vec{0}

En cartésien, avec :math:`\mathrm{d}\vec{l} = (\mathrm{d}x, \mathrm{d}y, \mathrm{d}z)` :

.. math::

   v_y\,\mathrm{d}z - v_z\,\mathrm{d}y = 0, \quad
   v_z\,\mathrm{d}x - v_x\,\mathrm{d}z = 0, \quad
   v_x\,\mathrm{d}y - v_y\,\mathrm{d}x = 0

.. figure:: /_static/figures/cinematique/ligne_courant.png
   :width: 80%
   :alt: Définition de la ligne de courant

   Ligne de courant : tangente en chaque point au vecteur vitesse, au même
   instant :math:`t`.

Tube de courant
^^^^^^^^^^^^^^^

Un **tube de courant** est la surface engendrée par l'ensemble des lignes de
courant s'appuyant sur un contour fermé :math:`\mathcal{C}`. Si la section est
infiniment petite, on parle de **filet de courant**.

Une propriété essentielle en découle : le fluide ne traverse pas la paroi d'un
tube de courant, puisque la vitesse y est partout tangente.

.. figure:: /_static/figures/cinematique/tube_courant.png
   :width: 80%
   :alt: Tube de courant

   Tube de courant s'appuyant sur un contour fermé.

Trajectoire
^^^^^^^^^^^

Une **trajectoire** est l'ensemble des positions occupées par une **même**
particule :math:`M` au cours du temps. C'est une notion lagrangienne.

.. figure:: /_static/figures/cinematique/trajectoire.png
   :width: 80%
   :alt: Trajectoire d'une particule fluide

   Trajectoire : positions successives d'une même particule, à des instants
   différents.

Ligne d'émission
^^^^^^^^^^^^^^^^

Une **ligne d'émission** est l'ensemble des positions, à un instant donné, de
toutes les particules passées par un même point. C'est ce que matérialise un
filet de colorant ou de fumée injecté en un point fixe.

.. figure:: /_static/figures/cinematique/ligne_emission.png
   :width: 80%
   :alt: Ligne d'émission

   Ligne d'émission : particules ayant transité par un même point.

.. important::

   Ne pas confondre trajectoire et ligne de courant. **Cas particulier
   fondamental :** en écoulement *permanent*, lignes de courant, lignes
   d'émission et trajectoires sont confondues.

.. figure:: /_static/figures/cinematique/trajectoire_ligne_courant.png
   :width: 100%
   :alt: Comparaison trajectoire et ligne de courant

   Écoulement instationnaire uniforme, dont la direction oscille au cours du
   temps : lignes de courant à l'instant :math:`t`, trajectoire de la première
   particule émise et ligne d'émission. Les trois ne coïncident qu'en régime
   permanent.

Vorticité
---------

La **vorticité** :math:`\vec{\Omega}` est définie par

.. math::
   :label: vorticite

   \vec{\Omega} = \frac{1}{2}\, \vec{\mathrm{rot}}\,(\vec{v})
                = \frac{1}{2}\, \vec{\nabla} \wedge \vec{v}

*Justification du facteur* :math:`1/2`. Soit un cylindre en rotation solide à
la vitesse angulaire :math:`\vec{\Omega} = \omega \vec{e}_z`. Le champ de
vitesse est :math:`\vec{v} = \omega r\, \vec{e}_\theta`, et en coordonnées
cylindriques

.. math::

   \vec{\mathrm{rot}}(\vec{v}) \cdot \vec{e}_z
     = \frac{1}{r}\left( \frac{\partial (r v_\theta)}{\partial r}
     - \frac{\partial v_r}{\partial \theta} \right) = 2\omega

d'où :math:`\vec{\mathrm{rot}}(\vec{v}) = 2\vec{\Omega}`. Le facteur
:math:`1/2` fait donc coïncider la vorticité avec le taux de rotation solide
local de la particule.

Un écoulement tel que :math:`\vec{\Omega} = \vec{0}` partout est dit
**irrotationnel**. C'est l'hypothèse centrale du chapitre
:doc:`potentiel-fonction-courant`.

.. figure:: /_static/figures/cinematique/rotationnel.png
   :width: 90%
   :alt: Rotation solide et tourbillon libre

   Particules qui suivent un cercle : elles tournent sur elles-mêmes dans la
   rotation solide, pas dans le tourbillon libre, irrotationnel en dehors de
   son centre.

Circulation
-----------

La **circulation** du vecteur vitesse le long d'une courbe :math:`\mathcal{C}`
est

.. math::
   :label: circulation

   \Gamma = \oint_{\mathcal{C}} \vec{v} \cdot \mathrm{d}\vec{l}

Par le théorème de Stokes, elle se relie au flux de vorticité à travers toute
surface :math:`S` s'appuyant sur :math:`\mathcal{C}` :

.. math::

   \Gamma = \iint_S \vec{\mathrm{rot}}(\vec{v}) \cdot \vec{n}\, \mathrm{d}S
          = 2 \iint_S \vec{\Omega} \cdot \vec{n}\, \mathrm{d}S

La circulation joue un rôle central dans la portance : elle réapparaît au
chapitre :doc:`cylindre` sous la forme du théorème de Kutta-Joukowski.

.. figure:: /_static/figures/cinematique/circulation.png
   :width: 55%
   :alt: Notion de circulation

   Circulation du vecteur vitesse le long d'un contour fermé.

Types d'écoulements
-------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Qualificatif
     - Définition
   * - permanent (stationnaire)
     - :math:`\partial / \partial t = 0`
   * - incompressible
     - :math:`\rho = \mathrm{cste}`
   * - conservatif
     - :math:`\mathrm{div}\,\vec{v} = 0`
   * - irrotationnel
     - :math:`\vec{\mathrm{rot}}\,\vec{v} = \vec{0}`
   * - parfait
     - viscosité négligée, :math:`\mu = 0`
   * - plan (bidimensionnel)
     - :math:`v_z = 0` et :math:`\partial / \partial z = 0`
