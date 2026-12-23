Hauteur de perte de charge et équation de Darcy-Weisbach
========================================================

Nombre de Reynolds et diamètre hydraulique
------------------------------------------

.. math::
   :label: reynolds

   Re = \frac{\rho \langle v \rangle L_c}{\mu} = \frac{\langle v \rangle L_c}{\nu}

où :math:`\nu = \mu/\rho` est la viscosité cinématique et
:math:`\langle v \rangle` la **vitesse débitante** :

.. math::
   :label: vitesse-debitante

   \langle v \rangle = \frac{q_v}{S} = \frac{1}{S} \iint_S \vec{v} \cdot \vec{n}\, \mathrm{d}S

**Signification.** :math:`Re` quantifie le rapport entre inertie et efforts
visqueux (:math:`Re \ll 1` : écoulement rampant ou de Stokes), et caractérise
la nature de l'écoulement :

- :math:`Re \lesssim Re_{cr}` : laminaire ;
- :math:`Re \gtrsim Re_{cr}` : turbulent ;
- pour une conduite cylindrique, :math:`Re_{cr} \simeq 2300`.

Pour une conduite, la longueur caractéristique est le **diamètre hydraulique**

.. math::
   :label: diametre-hydraulique

   D_h = \frac{4S}{\mathcal{P}}

:math:`S` étant la section et :math:`\mathcal{P}` le périmètre. Cette
définition redonne bien le diamètre pour une conduite circulaire :
:math:`D_h = 4(\pi D^2/4)/(\pi D) = D`.

.. list-table:: Diamètre hydraulique de quelques sections
   :header-rows: 1
   :widths: 40 60

   * - Section
     - :math:`D_h`
   * - conduite circulaire de diamètre :math:`D`
     - :math:`D`
   * - conduite carrée de côté :math:`a`
     - :math:`a`
   * - conduite rectangulaire :math:`a \times b`
     - :math:`\dfrac{2ab}{a+b}`
   * - canal de largeur :math:`b`, hauteur :math:`a`
     - :math:`\dfrac{4ab}{2a+b}`

.. figure:: /_static/figures/pertes-de-charge/diametre_hydraulique.png
   :width: 90%
   :alt: Diamètre hydraulique de quatre sections

   Diamètre hydraulique : section occupée par le fluide en bleu, périmètre
   mouillé en rouge.

.. figure:: /_static/figures/pertes-de-charge/transition_turbulence.png
   :width: 85%
   :alt: Transition d'une couche limite

   Transition laminaire/turbulent dans une couche limite.

.. admonition:: Ressources vidéo
   :class: tip

   - Expérience de Reynolds — https://www.youtube.com/watch?v=BBiR6FWmyv4
   - Instabilités de Couette-Taylor — https://www.youtube.com/watch?v=LLBGn23tNSI
   - Transition sur un obstacle carré — https://www.youtube.com/watch?v=QzuzbwJWlYs
   - Écoulement rampant — https://www.youtube.com/watch?v=j2_dJY_mIys

Cotton-Fortier en écoulement incompressible et permanent
----------------------------------------------------------

Dans ce cas, :eq:`cotton-fortier` se réduit à

.. math::

   \oiint_{\partial V} \left[ \frac{1}{2}\rho v^2 + P + \rho U \right]
     (\vec{v} \cdot \vec{n})\, \mathrm{d}S = -\mathcal{P}_\mu

Pour un écoulement en conduite avec pressions :math:`P_e`, :math:`P_s` et
vitesses :math:`v_e`, :math:`v_s` uniformes en entrée et sortie, et
:math:`U = gz` :

.. math::

   -\left[ \frac{1}{2}\rho v_e^2 + P_e + \rho g z_e \right] q_v
     + \left[ \frac{1}{2}\rho v_s^2 + P_s + \rho g z_s \right] q_v = -\mathcal{P}_\mu

En divisant par :math:`\rho g q_v`, on obtient une équation en **hauteur
manométrique** :

.. math::

   \frac{v_s^2}{2g} - \frac{v_e^2}{2g}
     + \frac{P_s}{\rho g} - \frac{P_e}{\rho g}
     + z_s - z_e = -\frac{\mathcal{P}_\mu}{\rho g q_v} = -\Delta H

.. note::

   On retrouve bien Bernoulli :eq:`bernoulli` dans le cas
   :math:`\mathcal{P}_\mu = 0`.

Hauteur de perte de charge
--------------------------

.. math::
   :label: hauteur-perte-charge

   \Delta H = \frac{\mathcal{P}_\mu}{\rho g q_v}
   \qquad\qquad
   \mathcal{P}_\mu = \rho g q_v \Delta H

Il existe deux types de pertes de charge :

.. math::

   \Delta H = \Delta H_r + \Delta H_s

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Type
     - Origine
   * - **régulières** (*major headloss*), :math:`\Delta H_r`
     - longueur de tuyau
   * - **singulières** (*minor headloss*), :math:`\Delta H_s`
     - obstacles, vannes, coudes, changements de section

.. figure:: /_static/figures/pertes-de-charge/pertes_types.png
   :width: 85%
   :alt: Pertes de charge régulières et singulières

   Pertes de charge régulières et singulières.

Équation de Darcy-Weisbach
--------------------------

En supposant la **loi de frottement de Froude**

.. math::

   \mathcal{P}_\mu = f \rho \frac{\langle v \rangle^2}{2} q_v

et par définition de :math:`\Delta H` :eq:`hauteur-perte-charge`, il vient

.. admonition:: Équation de Darcy-Weisbach
   :class: important

   .. math::
      :label: darcy-weisbach

      \Delta H_{r,s} = f \frac{\langle v \rangle^2}{2g}

:math:`f` est le **coefficient de perte de charge** :

- perte singulière : :math:`f = \zeta` (parfois noté :math:`K`), dépend de
  l'obstacle et est **donné** ;
- perte régulière : :math:`f = f(\langle v \rangle, \rho, D, L, \mu, \varepsilon, e)`,
  où :math:`\varepsilon` est la hauteur moyenne de rugosité et :math:`e` son
  espacement moyen.

.. figure:: /_static/figures/pertes-de-charge/rugosite.png
   :width: 75%
   :alt: Rugosité de paroi

   Paramètres de rugosité : hauteur moyenne :math:`\varepsilon` et espacement
   moyen :math:`e`.
