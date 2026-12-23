Équations de Navier-Stokes
==========================

Théorème de transport de Reynolds
---------------------------------

Soit :math:`V(t)` le volume d'une particule fluide en mouvement à la vitesse
:math:`\vec{v}`. Pour un champ scalaire :math:`\Phi` :

.. admonition:: Théorème de transport de Reynolds
   :class: important

   .. math::
      :label: cfd-reynolds

      \frac{D}{Dt}\left( \iiint_V \Phi\,dV \right)
        = \iiint_V \frac{\partial \Phi}{\partial t}\,dV + \oiint_{\partial V} \Phi\,(\vec{v}\cdot\vec{n})\,dS

   La même relation s'applique à un champ vectoriel :math:`\vec{A}`.

**Volume d'une particule fluide.** Avec :math:`\Phi = 1` et le théorème de
Green-Ostrogradski :

.. math::

   \frac{DV}{Dt} = \oiint_{\partial V} (\vec{v}\cdot\vec{n})\,dS
     = \iiint_V \mathrm{div}\,\vec{v}\,dV

La variation de volume d'une particule fluide est quantifiée par
:math:`\mathrm{div}\,\vec{v}`. Si le volume ne varie pas, :math:`\mathrm{div}\,\vec{v} = 0`.

**Conservation de la masse.** Dans un écoulement conservatif, la masse d'une
particule fluide se conserve. Avec :math:`\Phi = \rho` :

.. math::

   \frac{Dm}{Dt} = \iiint_V \left( \frac{\partial \rho}{\partial t} + \mathrm{div}(\rho\vec{v}) \right) dV = 0

Cette relation est vraie quel que soit :math:`V`, d'où l'équation de continuité :

.. math::
   :label: cfd-continuite

   \frac{\partial \rho}{\partial t} + \mathrm{div}(\rho\vec{v}) = 0

Principe fondamental de la dynamique
------------------------------------

On part de :math:`m\vec{a} = \sum\vec{F}_{ext}`. La masse contenue dans un volume
quelconque pouvant varier, on l'écrit sous la forme
:math:`\dfrac{d(m\vec{v})}{dt} = \sum\vec{F}_{ext}`. Pour un volume de fluide,
:math:`m\vec{v} = \iiint\rho\vec{v}\,dV` et la dérivée devient la dérivée particulaire :

.. math::

   \frac{D}{Dt}\left( \iiint_V \rho\vec{v}\,dV \right) = \sum\vec{F}_{ext}

Efforts s'appliquant à un volume de fluide
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Efforts volumiques** : :math:`\vec{F}_{vol} = \iiint_V \rho\vec{f}_{ext}\,dV`. Le cas
  le plus courant est le poids, :math:`\vec{f}_{ext} = \vec{g}`.
- **Pression** : effort surfacique porté par la normale,
  :math:`\vec{F}_p = -\oiint_{\partial V} P\,\vec{n}\,dS`.
- **Efforts visqueux** : effort surfacique qui n'est pas aligné avec la normale. Il
  faut un tenseur pour l'exprimer :
  :math:`\vec{F}_v = \oiint_{\partial V} \overline{\overline{\sigma_v}}\cdot\vec{n}\,dS`.

.. figure:: /_static/figures/cfd/surface_normales.png
   :width: 50%
   :alt: Surface et ses vecteurs normaux

   Une surface est caractérisée en chaque point par sa normale.

Tenseur des contraintes visqueuses
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Comme l'effort d'un ressort est proportionnel à son allongement, la contrainte
visqueuse d'un fluide newtonien est proportionnelle à la **déformation** des
particules fluides, quantifiée par le tenseur

.. math::

   \overline{\overline{D}} = \frac{1}{2}\left[ \overline{\overline{\mathrm{grad}}}\,\vec{v} + \left(\overline{\overline{\mathrm{grad}}}\,\vec{v}\right)^T \right]

.. admonition:: Tenseur des contraintes visqueuses
   :class: important

   .. math::
      :label: cfd-newton

      \overline{\overline{\sigma_v}} = -\frac{2}{3}\mu\,\mathrm{div}(\vec{v})\,\overline{\overline{I}} + 2\mu\overline{\overline{D}}

   :math:`\mu` est la viscosité dynamique, une propriété du fluide, et
   :math:`\nu = \mu/\rho` la viscosité cinématique. Cas particuliers :
   :math:`\overline{\overline{\sigma_v}} = 2\mu\overline{\overline{D}}` en incompressible, et :math:`\overline{\overline{\sigma_v}} = \overline{\overline{0}}`
   pour un fluide parfait.

Par exemple :math:`\sigma_{v,xx} = -\frac{2}{3}\mu\,\mathrm{div}\,\vec{v} + 2\mu\frac{\partial v_x}{\partial x}` et
:math:`\sigma_{v,xy} = \mu\left(\frac{\partial v_x}{\partial y} + \frac{\partial v_y}{\partial x}\right)`. Le tenseur est
symétrique.

Forme intégrale et forme locale
-------------------------------

En combinant :eq:`cfd-reynolds` et les efforts, on obtient le **théorème de quantité
de mouvement** :

.. math::
   :label: cfd-qdm-integrale

   &\iiint_V \frac{\partial (\rho\vec{v})}{\partial t}\,dV + \oiint_{\partial V} \rho\vec{v}\,(\vec{v}\cdot\vec{n})\,dS = \\
   &\quad -\oiint_{\partial V} P\,\vec{n}\,dS
       + \oiint_{\partial V} \overline{\overline{\sigma_v}}\cdot\vec{n}\,dS
       + \iiint_V \rho\vec{f}_{ext}\,dV

.. admonition:: Équation de Navier-Stokes
   :class: important

   .. math::
      :label: cfd-navier-stokes

      \rho\frac{\partial \vec{v}}{\partial t} + \rho\,\overline{\overline{\mathrm{grad}}}\,\vec{v}\cdot\vec{v}
        = -\vec{\mathrm{grad}} P + \vec{\mathrm{div}}\,\overline{\overline{\sigma_v}} + \rho\vec{f}_{ext}

   En incompressible newtonien, :math:`\vec{\mathrm{div}}\,\overline{\overline{\sigma_v}} = \mu\vec{\Delta}\vec{v}`.

.. admonition:: Démonstration
   :collapsible: closed

   Le théorème de Green-Ostrogradski transforme chaque intégrale de surface :

   .. math::

      -\oiint P\,\vec{n}\,dS &= \iiint -\vec{\mathrm{grad}} P\,dV \\
      \oiint \overline{\overline{\sigma_v}}\cdot\vec{n}\,dS &= \iiint \vec{\mathrm{div}}\,\overline{\overline{\sigma_v}}\,dV \\
      \oiint \rho\vec{v}\,(\vec{v}\cdot\vec{n})\,dS
        &= \iiint \vec{\mathrm{div}}(\rho\vec{v}\otimes\vec{v})\,dV \\
        &= \iiint \left[ \mathrm{div}(\rho\vec{v})\,\vec{v} + \rho\,\overline{\overline{\mathrm{grad}}}\,\vec{v}\cdot\vec{v} \right] dV

   On regroupe sous la même intégrale. L'égalité est vraie quel que soit
   :math:`V` :

   .. math::

      \frac{\partial (\rho\vec{v})}{\partial t} + \mathrm{div}(\rho\vec{v})\,\vec{v} + \rho\,\overline{\overline{\mathrm{grad}}}\,\vec{v}\cdot\vec{v}
        = -\vec{\mathrm{grad}} P + \vec{\mathrm{div}}\,\overline{\overline{\sigma_v}} + \rho\vec{f}_{ext}

   Enfin

   .. math::

      \frac{\partial (\rho\vec{v})}{\partial t} + \mathrm{div}(\rho\vec{v})\,\vec{v}
        = \rho\frac{\partial \vec{v}}{\partial t} + \left[ \frac{\partial \rho}{\partial t} + \mathrm{div}(\rho\vec{v}) \right]\vec{v}

   où le crochet est nul d'après l'équation de continuité :eq:`cfd-continuite`.

Système complet
---------------

.. admonition:: Équations de Navier-Stokes sous forme intégrale
   :class: important

   .. math::
      :label: cfd-systeme

      &\iiint \frac{\partial \rho}{\partial t}\,dV + \oiint \rho\,(\vec{v}\cdot\vec{n})\,dS = 0 \\
      &\iiint \frac{\partial (\rho\vec{v})}{\partial t}\,dV + \oiint \rho\vec{v}\,(\vec{v}\cdot\vec{n})\,dS = \\
      &\qquad -\oiint P\,\vec{n}\,dS + \oiint \overline{\overline{\sigma_v}}\cdot\vec{n}\,dS
          + \iiint \rho\vec{f}_{ext}\,dV \\
      &\iiint \frac{\partial (\rho E)}{\partial t}\,dV + \oiint \rho E\,(\vec{v}\cdot\vec{n})\,dS = \\
      &\qquad \oiint \lambda_c\,\vec{\mathrm{grad}} T\cdot\vec{n}\,dS - \oiint P\,\vec{v}\cdot\vec{n}\,dS \\
      &\qquad + \oiint \left(\overline{\overline{\sigma_v}}\cdot\vec{v}\right)\cdot\vec{n}\,dS
          + \iiint \left( \rho\vec{f}_{ext}\cdot\vec{v} + q_h \right) dV

   où :math:`E` est l'énergie totale massique et :math:`q_h` une source de chaleur
   volumique.

La forme intégrale est **naturellement conservative** : c'est celle qu'utilisent les
volumes finis (:doc:`volumes-finis`). Pour fermer ce système il faut une loi d'état
et une loi de viscosité, puis un modèle de turbulence.
