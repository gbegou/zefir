Équation d'Euler et théorèmes de Bernoulli
==========================================

Équation d'Euler
----------------

On part de Navier-Stokes :eq:`navier-stokes` et on se place dans le cas d'un
**fluide parfait**, :math:`\overline{\overline{\sigma_v}} = \overline{\overline{0}}` :

.. math::
   :label: euler

   \rho \frac{\partial \vec{v}}{\partial t}
     + \rho\, \overline{\overline{\mathrm{grad}}}\, \vec{v} \cdot \vec{v}
     = -\vec{\mathrm{grad}}(P) + \rho \vec{f}_{ext}

Théorème de Bernoulli
---------------------

La démonstration procède en cinq étapes, chacune ajoutant une hypothèse.

1. **Fluide parfait et permanent** — on annule :math:`\rho\, \partial_t \vec{v}`
   dans :eq:`euler` :

   .. math::

      \rho\, \overline{\overline{\mathrm{grad}}}\, \vec{v} \cdot \vec{v}
        = -\vec{\mathrm{grad}}(P) + \rho \vec{f}_{ext}

2. **Effort volumique dérivant d'un potentiel**,
   :math:`\vec{f}_{ext} = -\vec{\mathrm{grad}}(U)` — la pesanteur dérive du
   potentiel :math:`U = gz` :

   .. math::

      \rho\, \overline{\overline{\mathrm{grad}}}\, \vec{v} \cdot \vec{v}
        = -\vec{\mathrm{grad}}(P) - \rho \vec{\mathrm{grad}}(U)

3. **Identité d'analyse vectorielle**

   .. math::

      \overline{\overline{\mathrm{grad}}}\, \vec{v} \cdot \vec{v}
        = \frac{1}{2} \vec{\mathrm{grad}}(\|\vec{v}\|^2)
        - \vec{v} \wedge \vec{\mathrm{rot}}(\vec{v})

4. **Écoulement incompressible** — on regroupe sous un seul gradient :

   .. math::

      \vec{\mathrm{grad}}\left( \frac{1}{2}\rho \|\vec{v}\|^2 + P + \rho U \right)
        - \rho \vec{v} \wedge \vec{\mathrm{rot}}(\vec{v}) = \vec{0}

5. **Projection sur une ligne de courant**, de vecteur tangent
   :math:`\mathrm{d}\vec{l}` colinéaire à :math:`\vec{v}` par définition. Le
   terme :math:`(\rho \vec{v} \wedge \vec{\mathrm{rot}}(\vec{v})) \cdot \mathrm{d}\vec{l}`
   est alors nul.

.. admonition:: Théorème de Bernoulli
   :class: important

   .. math::
      :label: bernoulli

      \frac{1}{2}\rho \|\vec{v}\|^2 + P + \rho U = \mathrm{cste}

   le long d'une ligne de courant, en écoulement permanent, incompressible, de
   fluide parfait, avec effort volumique dérivant d'un potentiel.

Théorème de Bernoulli généralisé (Cotton-Fortier)
--------------------------------------------------

Navier-Stokes est un bilan d'**efforts**. Pour obtenir une équation sur
l'**énergie**, on la multiplie scalairement par :math:`\vec{v}` :

.. math::

   \rho \frac{\partial \vec{v}}{\partial t} \cdot \vec{v}
     + \left( \rho \overline{\overline{\mathrm{grad}}}\, \vec{v} \cdot \vec{v} \right) \cdot \vec{v}
     = -\vec{\mathrm{grad}}(P) \cdot \vec{v}
     + \vec{\mathrm{div}}(\overline{\overline{\sigma_v}}) \cdot \vec{v}
     + \rho \vec{f}_{ext} \cdot \vec{v}

Le but est d'intégrer sur un volume : on cherche donc à écrire un maximum de
termes sous forme de divergence, pour appliquer Green-Ostrogradski. Les deux
identités utiles sont

.. math::

   \mathrm{div}(a\vec{b}) &= \vec{\mathrm{grad}}(a) \cdot \vec{b} + a\, \mathrm{div}(\vec{b}) \\
   \mathrm{div}(\overline{\overline{A}} \cdot \vec{b})
     &= \vec{\mathrm{div}}(\overline{\overline{A}}) \cdot \vec{b}
      + \overline{\overline{A}} : \overline{\overline{\mathrm{grad}}}(\vec{b})

Traitement terme à terme
^^^^^^^^^^^^^^^^^^^^^^^^

Les deux termes de gauche se regroupent, le terme de continuité s'annulant :

.. math::

   \rho \frac{\partial \vec{v}}{\partial t} \cdot \vec{v}
     + \left( \rho \overline{\overline{\mathrm{grad}}}\, \vec{v} \cdot \vec{v} \right) \cdot \vec{v}
     = \frac{\partial}{\partial t}\left( \frac{1}{2}\rho v^2 \right)
     + \mathrm{div}\left( \frac{1}{2}\rho v^2 \vec{v} \right)

Pour la pression :

.. math::

   -\vec{\mathrm{grad}}(P) \cdot \vec{v} = -\mathrm{div}(P\vec{v}) + P\, \mathrm{div}(\vec{v})

Pour les efforts visqueux :

.. math::

   \vec{\mathrm{div}}(\overline{\overline{\sigma_v}}) \cdot \vec{v}
     = \mathrm{div}(\overline{\overline{\sigma_v}} \cdot \vec{v}) - \Phi_v

où :math:`\Phi_v = \overline{\overline{\sigma_v}} : \overline{\overline{\mathrm{grad}}}(\vec{v})`
est la **fonction de dissipation**.

Forme intégrale
^^^^^^^^^^^^^^^

Après intégration sur un volume et application de Green-Ostrogradski :

.. math::

   \underbrace{\iiint_V \frac{\partial}{\partial t}\left( \frac{1}{2}\rho v^2 \right) \mathrm{d}V
     + \oiint_{\partial V} \frac{1}{2}\rho v^2 (\vec{v} \cdot \vec{n})\, \mathrm{d}S}_{\text{variation d'énergie cinétique}}
   = \underbrace{\iiint_V \rho \vec{f}_{ext} \cdot \vec{v}\, \mathrm{d}V}_{\text{eff. volumiques}}
   \underbrace{- \oiint_{\partial V} P (\vec{v} \cdot \vec{n})\, \mathrm{d}S
     + \oiint_{\partial V} (\overline{\overline{\sigma_v}} \cdot \vec{v}) \cdot \vec{n}\, \mathrm{d}S}_{\text{eff. surfaciques}}
   + \underbrace{\iiint_V P\, \mathrm{div}(\vec{v})\, \mathrm{d}V - \iiint_V \Phi_v\, \mathrm{d}V}_{\text{puissance interne}}

Cas d'un effort volumique dérivant d'un potentiel
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Avec :math:`\vec{f}_{ext} = -\vec{\mathrm{grad}}(U)` et
:math:`\partial U / \partial t = 0`, en réutilisant l'équation de continuité :

.. math::

   \iiint_V \rho \vec{f}_{ext} \cdot \vec{v}\, \mathrm{d}V
     = -\iiint_V \frac{\partial \rho U}{\partial t}\, \mathrm{d}V
       - \oiint_{\partial V} \rho U (\vec{v} \cdot \vec{n})\, \mathrm{d}S

On note enfin la **puissance dissipée par viscosité**

.. math::

   \mathcal{P}_\mu = -\left[
     \oiint_{\partial V} (\overline{\overline{\sigma_v}} \cdot \vec{v}) \cdot \vec{n}\, \mathrm{d}S
     - \iiint_V \Phi_v\, \mathrm{d}V \right]

Forme finale
^^^^^^^^^^^^

.. admonition:: Théorème de l'énergie cinétique / théorème de Cotton-Fortier
   :class: important

   .. math::
      :label: cotton-fortier

      \iiint_V \frac{\partial}{\partial t}\left( \frac{1}{2}\rho v^2 + \rho U \right) \mathrm{d}V
        + \oiint_{\partial V} \left[ \frac{1}{2}\rho v^2 + P + \rho U \right] (\vec{v} \cdot \vec{n})\, \mathrm{d}S
        = \iiint_V P\, \mathrm{div}(\vec{v})\, \mathrm{d}V - \mathcal{P}_\mu + \mathcal{P}_m

où :math:`\mathcal{P}_m` est la puissance apportée par d'éventuelles parois
mobiles.

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Terme
     - Signification
   * - :math:`\mathcal{P}_m > 0`
     - le fluide **reçoit** de la puissance : pompe, hélice d'avion ou de ventilateur, compresseur
   * - :math:`\mathcal{P}_m < 0`
     - le fluide **fournit** de la puissance : turbine, hélice d'éolienne
   * - :math:`\mathcal{P}_\mu`
     - puissance dissipée par viscosité, transformation d'énergie cinétique en chaleur

.. important::

   :math:`\mathcal{P}_\mu` est le terme que tout le chapitre
   :doc:`../03-pertes-de-charge/index` cherche à modéliser. On retrouve bien
   Bernoulli :eq:`bernoulli` dans le cas :math:`\mathcal{P}_\mu = 0`.
