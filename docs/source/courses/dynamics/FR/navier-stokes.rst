Équation de Navier-Stokes
=========================

Principe fondamental de la dynamique
------------------------------------

Le PFD sous la forme :math:`m\vec{a} = \sum \vec{F}_{ext}` n'est pas
directement utilisable ici : la masse d'un domaine ouvert n'est pas constante
et l'accélération n'est pas définie de façon unique en description eulérienne.
On part donc de la forme en quantité de mouvement :

.. math::

   \frac{\mathrm{d}(m\vec{v})}{\mathrm{d}t} = \sum \vec{F}_{ext}

Pour un volume de fluide, :math:`m\vec{v} = \iiint_V \rho \vec{v}\, \mathrm{d}V`,
et on cherche donc à développer

.. math::

   \frac{\mathrm{D}}{\mathrm{D}t} \left( \iiint_V \rho \vec{v}\, \mathrm{d}V \right)
     = \sum \vec{F}_{ext}

Efforts s'appliquant à un volume de fluide
------------------------------------------

**Efforts volumiques.**

.. math::

   \vec{F}_{vol} = \iiint_V \rho\, \vec{f}_{ext}\, \mathrm{d}V

Le cas le plus courant est :math:`\vec{f}_{ext} = \vec{g}` : l'effort exercé
sur le volume est son poids.

**Efforts surfaciques.** Ils s'expriment relativement à la normale, qui
caractérise la surface. Pour la pression :

.. math::

   \vec{F}_p = -\oiint_{\partial V} P \vec{n}\, \mathrm{d}S

Mais tous les efforts surfaciques ne sont pas alignés avec la normale. Les
efforts visqueux font intervenir le **tenseur des contraintes visqueuses**
:math:`\overline{\overline{\sigma_v}}` :

.. math::

   \vec{F}_v = \oiint_{\partial V} \overline{\overline{\sigma_v}} \cdot \vec{n}\, \mathrm{d}S

.. figure:: /_static/figures/dynamique/efforts_volume_fluide.png
   :width: 75%
   :alt: Efforts s'appliquant à un volume de fluide

   Efforts volumiques et surfaciques sur un volume de fluide.

Tenseur des contraintes visqueuses
----------------------------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Cas
     - :math:`\overline{\overline{\sigma_v}}`
   * - fluide **parfait**
     - :math:`\overline{\overline{0}}`
   * - fluide **newtonien incompressible**
     - :math:`2\mu \overline{\overline{D}}`
   * - fluide **newtonien quelconque**
     - :math:`-\frac{2}{3}\mu\, \mathrm{div}(\vec{v})\, \overline{\overline{I}} + 2\mu \overline{\overline{D}}`

où :math:`\overline{\overline{D}}` est le **tenseur des déformations**, qui
quantifie la déformation d'une particule fluide :

.. math::

   \overline{\overline{D}} = \frac{1}{2}
     \left[ \overline{\overline{\mathrm{grad}}}(\vec{v})
     + {}^{T}\overline{\overline{\mathrm{grad}}}(\vec{v}) \right]

:math:`\overline{\overline{D}}` et :math:`\overline{\overline{\sigma_v}}` sont
symétriques.

.. note::

   L'analogie est celle du ressort : l'effort visqueux est proportionnel à la
   déformation, comme l'effort élastique l'est à l'allongement. La constante de
   proportionnalité est la **viscosité dynamique** :math:`\mu`, propriété du
   fluide ; on note :math:`\nu = \mu / \rho` la **viscosité cinématique**.

Forme intégrale — théorème de quantité de mouvement
----------------------------------------------------

En combinant le bilan des efforts et le théorème de transport
:eq:`transport-vectoriel` :

.. math::
   :label: thqdm

   \iiint_V \frac{\partial (\rho \vec{v})}{\partial t}\, \mathrm{d}V
     + \oiint_{\partial V} \rho \vec{v}\, (\vec{v} \cdot \vec{n})\, \mathrm{d}S
     = -\oiint_{\partial V} P \vec{n}\, \mathrm{d}S
     + \oiint_{\partial V} \overline{\overline{\sigma_v}} \cdot \vec{n}\, \mathrm{d}S
     + \iiint_V \rho \vec{f}_{ext}\, \mathrm{d}V

C'est le **théorème de quantité de mouvement** (THQDM), la forme la plus
utilisée en pratique : il ne demande de connaître l'écoulement que sur la
frontière du domaine. C'est lui qu'on applique dans les
:doc:`../../applications/index`.

Établissement de la forme locale
---------------------------------

Chaque terme de :eq:`thqdm` se ramène à une intégrale de volume :

.. math::

   -\oiint_{\partial V} P \vec{n}\, \mathrm{d}S
     &= \iiint_V -\vec{\mathrm{grad}}(P)\, \mathrm{d}V \\
   \oiint_{\partial V} \overline{\overline{\sigma_v}} \cdot \vec{n}\, \mathrm{d}S
     &= \iiint_V \vec{\mathrm{div}}(\overline{\overline{\sigma_v}})\, \mathrm{d}V \\
   \oiint_{\partial V} \rho \vec{v} (\vec{v} \cdot \vec{n})\, \mathrm{d}S
     &= \iiint_V \left[ \mathrm{div}(\rho \vec{v}) \vec{v}
        + \rho \overline{\overline{\mathrm{grad}}}(\vec{v}) \cdot \vec{v} \right] \mathrm{d}V

En regroupant sous une seule intégrale et en invoquant le caractère quelconque
de :math:`V` :

.. math::

   \frac{\partial (\rho \vec{v})}{\partial t}
     + \mathrm{div}(\rho \vec{v}) \vec{v}
     + \rho \overline{\overline{\mathrm{grad}}}(\vec{v}) \cdot \vec{v}
     = -\vec{\mathrm{grad}}(P)
     + \vec{\mathrm{div}}(\overline{\overline{\sigma_v}})
     + \rho \vec{f}_{ext}

Le membre de gauche se simplifie : en développant
:math:`\partial_t(\rho \vec{v}) = \rho\, \partial_t \vec{v} + \vec{v}\, \partial_t \rho`,
les deux premiers termes donnent

.. math::

   \rho \frac{\partial \vec{v}}{\partial t}
     + \underbrace{\left[ \frac{\partial \rho}{\partial t}
       + \mathrm{div}(\rho \vec{v}) \right]}_{= \ 0 \ \text{(continuité)}} \vec{v}

.. admonition:: Équation de Navier-Stokes
   :class: important

   .. math::
      :label: navier-stokes

      \rho \frac{\partial \vec{v}}{\partial t}
        + \rho\, \overline{\overline{\mathrm{grad}}}\, \vec{v} \cdot \vec{v}
        = -\vec{\mathrm{grad}}(P)
        + \vec{\mathrm{div}}(\overline{\overline{\sigma_v}})
        + \rho \vec{f}_{ext}

   ou, sous une forme plus proche du PFD classique,

   .. math::

      \rho \frac{\mathrm{D}\vec{v}}{\mathrm{D}t}
        = -\vec{\mathrm{grad}}(P)
        + \vec{\mathrm{div}}(\overline{\overline{\sigma_v}})
        + \rho \vec{f}_{ext}

   Pour un écoulement **incompressible de fluide newtonien**,
   :math:`\overline{\overline{\sigma_v}} = 2\mu \overline{\overline{D}}` donne
   :math:`\vec{\mathrm{div}}(\overline{\overline{\sigma_v}}) = \mu \vec{\Delta} \vec{v}`,
   d'où la forme usuelle

   .. math::
      :label: navier-stokes-incompressible

      \rho \frac{\partial \vec{v}}{\partial t}
        + \rho\, \overline{\overline{\mathrm{grad}}}\, \vec{v} \cdot \vec{v}
        = -\vec{\mathrm{grad}}(P) + \mu \vec{\Delta} \vec{v} + \rho \vec{f}_{ext}

Condition d'adhérence
---------------------

À la paroi, le fluide visqueux vérifie la **condition d'adhérence** (ou de
non-glissement, *no-slip condition*) :

.. math::

   \vec{v}_{\text{fluide}} = \vec{v}_{\text{paroi}}

.. important::

   C'est cette condition — absente de la théorie potentielle du chapitre
   :doc:`../../kinematic/FR/cylindre` — qui engendre les couches limites, et donc
   la traînée que le paradoxe de d'Alembert ne pouvait pas prédire.
