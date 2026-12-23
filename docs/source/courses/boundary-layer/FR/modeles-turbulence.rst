Annexe — Modèles de turbulence
==============================

Hypothèse de Boussinesq
-----------------------

La turbulence a des effets comparables à ceux de la viscosité. Boussinesq (1877)
propose donc de calquer :math:`\overline{\overline{R}}` sur l'expression du tenseur des contraintes
visqueuses, :math:`\overline{\overline{\overline{\sigma}_v}} = 2\mu\overline{\overline{D}}` :

.. admonition:: Hypothèse de Boussinesq
   :class: important

   .. math::
      :label: cl-boussinesq

      \overline{\overline{R}} = 2\mu_t\overline{\overline{D}} - \frac{2}{3}\rho k_t\overline{\overline{I}}, \qquad
      \overline{\overline{D}} = \frac{1}{2}\left( \overline{\overline{\mathrm{grad}}}\,\vec{\overline{V}}
        + \left(\overline{\overline{\mathrm{grad}}}\,\vec{\overline{V}}\right)^T \right)

   :math:`\mu_t(x, y, z)` est une « viscosité » turbulente. C'est une propriété de
   l'écoulement, alors que :math:`\mu` est une propriété du fluide.

Le terme :math:`-\frac{2}{3}\rho k_t\overline{\overline{I}}` assure la cohérence des traces : en
incompressible :math:`\mathrm{tr}(\overline{\overline{D}}) = \mathrm{div}\,\vec{\overline{V}} = 0`, alors que
:math:`\mathrm{tr}(\overline{\overline{R}}) = -2\rho k_t`. Il est parfois ignoré, quand le modèle ne
fournit pas :math:`k_t`.

Familles de modèles
-------------------

- **Modèles d'ordre 1** (*Eddy Viscosity Models*) : on modélise :math:`\overline{\overline{R}}` par
  une viscosité turbulente.

  - modèles algébriques, sans équation de transport (Baldwin-Lomax) ;
  - modèles à une équation (Spalart-Allmaras) ;
  - modèles à deux équations (:math:`k-\varepsilon`, :math:`k-\omega`,
    :math:`k-\omega` SST).

- **Modèles d'ordre 2** (*Reynolds Stress Models*) : on résout des équations pour
  les :math:`\overline{u_i'u_j'}` et on modélise les termes inconnus qui y apparaissent.

Modèle de Spalart-Allmaras
--------------------------

Spalart et Allmaras (1994) écrivent une équation de transport pour la viscosité
turbulente :math:`\nu_t = \mu_t/\rho` :

.. math::

   \frac{D\nu_t}{Dt} = P + D - \varepsilon

- **Production** : plus il y a de turbulence et plus il y a de déformation, plus il
  y a de turbulence. :math:`P = c_{b1} S \nu_t`, où :math:`S` est la norme de la
  vorticité.
- **Diffusion** : une forme classique de diffusion, complétée par un terme en
  :math:`c_{b2}` :

  .. math::

     D = \frac{1}{\sigma}\left[ \mathrm{div}\left( (\nu + \nu_t)\,\vec{\mathrm{grad}}\,\nu_t \right)
       + c_{b2}\left(\vec{\mathrm{grad}}\,\nu_t\right)^2 \right]

- **Destruction** : elle a lieu près de la paroi, à la distance :math:`d` :
  :math:`\varepsilon = c_{w1} f_w \left[ \nu_t/d \right]^2`.

Pour un meilleur comportement près de la paroi, on travaille avec une variable
:math:`\tilde\nu` dérivée de :math:`\nu_t` :

.. math::
   :label: cl-spalart-allmaras

   &\frac{\partial \tilde\nu}{\partial t} + \vec{\overline{V}}\cdot\vec{\mathrm{grad}}\,\tilde\nu
     = c_{b1}\tilde S\tilde\nu
       - c_{w1} f_w \left[ \frac{\tilde\nu}{d} \right]^2 \\
   &\quad       + \frac{1}{\sigma}\left[ \mathrm{div}\left( (\nu + \tilde\nu)\,\vec{\mathrm{grad}}\,\tilde\nu \right)
         + c_{b2}\left(\vec{\mathrm{grad}}\,\tilde\nu\right)^2 \right]

Les coefficients :math:`c_{b1} = 0{,}1355`, :math:`c_{b2} = 0{,}622`,
:math:`\sigma = 2/3`, :math:`c_{w1}` et la fonction :math:`f_w` sont calibrés sur
des écoulements de référence.

Variantes :

- **SA-neg** : si :math:`\tilde\nu` devient négatif, une autre équation est résolue
  et :math:`\mu_t = 0`. Plus robuste sur les maillages sous-résolus et les
  transitoires ;
- **SA-RC** : correction de rotation et de courbure du terme de production ;
- **SA-R** : réduit :math:`\mu_t` là où la vorticité dépasse le taux de
  déformation, dans les tourbillons par exemple ;
- **SA-LRe** : modification de :math:`c_{w2}` pour les cas à bas Reynolds ;
- **SA-QCR2000** : remplace l'hypothèse de Boussinesq par la relation QCR.

Modèles à deux équations
------------------------

On reconstruit :math:`\nu_t` à partir de l'énergie cinétique turbulente :math:`k`
et de son taux de dissipation :math:`\varepsilon`, ou du taux spécifique
:math:`\omega = \varepsilon/(C_\mu k)` :

.. math::

   \nu_t = C_\mu\frac{k^2}{\varepsilon} = \frac{k}{\omega}, \qquad C_\mu = 0{,}09

**Modèles** :math:`k-\varepsilon` (Launder et Sharma, 1974) :

.. math::

   \frac{\partial k}{\partial t} + \vec{\overline{V}}\cdot\vec{\mathrm{grad}}\,k &= P_k
     + \mathrm{div}\left[ \left(\nu + \frac{\nu_t}{\sigma_k}\right)\vec{\mathrm{grad}}\,k \right]
     - \varepsilon \\
   \frac{\partial \varepsilon}{\partial t} + \vec{\overline{V}}\cdot\vec{\mathrm{grad}}\,\varepsilon
     &= C_{\varepsilon,1}\frac{\varepsilon}{k}P_k
     + \mathrm{div}\left[ \left(\nu + \frac{\nu_t}{\sigma_\varepsilon}\right)
       \vec{\mathrm{grad}}\,\varepsilon \right]
     - C_{\varepsilon,2}\frac{\varepsilon^2}{k}

**Modèles** :math:`k-\omega` (Wilcox, 1988) :

.. math::

   \frac{\partial k}{\partial t} + \vec{\overline{V}}\cdot\vec{\mathrm{grad}}\,k &= P_k
     + \mathrm{div}\left[ (\nu + \sigma^*\nu_t)\,\vec{\mathrm{grad}}\,k \right] - \beta^* k\omega \\
   \frac{\partial \omega}{\partial t} + \vec{\overline{V}}\cdot\vec{\mathrm{grad}}\,\omega
     &= \alpha\frac{\omega}{k}P_k
     + \mathrm{div}\left[ (\nu + \sigma\nu_t)\,\vec{\mathrm{grad}}\,\omega \right] - \beta\omega^2

Chaque équation a la même structure : transport à gauche ; production, diffusion
et destruction à droite. La destruction de :math:`k` est la dissipation des petites
échelles. Les constantes sont calibrées sur des écoulements canoniques.

Le modèle :math:`k-\omega` donne de meilleurs résultats en présence de parois et de
gradients de pression, mais il est sensible aux conditions amont. Le modèle
:math:`k-\omega` **SST** (Menter, 1993) combine les deux : :math:`k-\varepsilon`
loin de la paroi, :math:`k-\omega` près de la paroi.

Relations non linéaires : QCR
-----------------------------

Les relations QCR (*Quadratic Constitutive Relation*, Spalart) corrigent
l'hypothèse de Boussinesq :math:`\overline{\overline{R}}_B` par des termes quadratiques. Pour la
version de 2000 :

.. math::

   &R_{ij} = R_{B,ij} - C_{cr1}\left( O_{ik}R_{B,jk} + O_{jk}R_{B,ik} \right) \\
   &O_{ik} = \frac{2 W_{ik}}
     {\sqrt{\frac{\partial \overline{u}_m}{\partial x_n}\frac{\partial \overline{u}_m}{\partial x_n}}},
   \qquad
   W_{ik} = \frac{1}{2}\left( \frac{\partial \overline{u}_i}{\partial x_k} - \frac{\partial \overline{u}_k}{\partial x_i} \right)

Les versions de 2013 et 2020 ajoutent un terme isotrope, utile quand le modèle ne
fournit pas :math:`k_t`.

Référence
---------

P. R. Spalart et S. R. Allmaras, *A One-Equation Turbulence Model for Aerodynamic
Flows*, La Recherche Aérospatiale, n° 1, 1994, p. 5-21.
