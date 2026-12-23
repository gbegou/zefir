Coefficients de pertes de charge singulières
============================================

Définition
----------

.. math::
   :label: perte-singuliere

   \Delta H_s = \zeta \frac{\langle v \rangle^2}{2g}

où :math:`\zeta` est le **coefficient de perte de charge singulière**.

Élargissement brusque
---------------------

**Hypothèses :** conduite cylindrique, vitesse débitante uniforme, frottements
négligeables sur les parois, régime permanent. On note
:math:`p_g = P + \rho g z` la pression génératrice.

.. figure:: /_static/figures/pertes-de-charge/elargissement_brusque.png
   :width: 75%
   :alt: Élargissement brusque

   Élargissement brusque, avec les zones de fluide mort dans les angles.

**Perte de charge par Bernoulli généralisé :**

.. math::

   h_v = H_1 - H_2 = \frac{p_{g_1} - p_{g_2}}{\rho g}
     + \frac{1}{2}\frac{\langle v_1 \rangle^2}{g}
     - \frac{1}{2}\frac{\langle v_2 \rangle^2}{g}

**Détermination de** :math:`p_{g_1} - p_{g_2}` **par le THQDM** :eq:`thqdm`.
Les termes instationnaire et visqueux disparaissent, et il reste

.. math::

   -\rho v_1^2 S_1 + \rho v_2^2 S_2
     = \left[ -(p_2 - p_1) + \rho g L \sin\alpha \right] S_2
     = (p_{g_1} - p_{g_2}) S_2

d'où la **formule de Borda-Carnot** :

.. admonition:: Borda-Carnot
   :class: important

   .. math::
      :label: borda-carnot

      h_{v,sing} = \frac{(v_1 - v_2)^2}{2g}

La conservation du débit :math:`v_1 S_1 = v_2 S_2` donne
:math:`v_2 = \frac{S_1}{S_2} v_1`, d'où

.. math::

   h_{v,sing} = \left( 1 - \frac{S_1}{S_2} \right)^2 \frac{v_1^2}{2g}
   \qquad\qquad
   \zeta_{EB} = \left( 1 - \frac{S_1}{S_2} \right)^2

Rétrécissement brusque
----------------------

L'expérience montre que la perte de charge entre :math:`S_1` et la section
contractée :math:`\sigma` est négligeable : elle se situe entre :math:`\sigma`
et :math:`S_2`, où l'on retrouve un élargissement brusque.

.. figure:: /_static/figures/pertes-de-charge/retrecissement_brusque.png
   :width: 75%
   :alt: Rétrécissement brusque

   Rétrécissement brusque et section contractée :math:`\sigma`.

D'après Borda-Carnot :eq:`borda-carnot` et la conservation du débit
:math:`v\sigma = v_2 S_2` :

.. math::

   h_{v,sing} = \frac{v_2^2}{2g}\left( \frac{S_2}{\sigma} - 1 \right)^2
              = \frac{v_2^2}{2g}\left( \frac{1}{C_c} - 1 \right)^2

.. math::

   \zeta_{RB} = \left( \frac{S_2}{\sigma} - 1 \right)^2
              = \left( \frac{1}{C_c} - 1 \right)^2
   \qquad \text{avec} \quad C_c = \frac{\sigma}{S_2}

:math:`C_c` est le **coefficient de contraction**.

Divergent ou diffuseur
----------------------

Un tel dispositif modifie la répartition des vitesses dans la section. Son
intérêt est d'**éviter le décollement** et la formation de tourbillons.

.. figure:: /_static/figures/pertes-de-charge/diffuseur.png
   :width: 75%
   :alt: Divergent ou diffuseur

   Diffuseur de demi-angle :math:`\theta`.

.. math::

   h_{v,sing} = \zeta_D \frac{v_1^2}{2g}
   \qquad\qquad
   \zeta_D = \zeta_D\!\left( 2\theta, \frac{S_1}{S_2}, Re \right)

Diaphragme
----------

Un diaphragme est introduit dans la conduite. Dans la section contractée
:math:`\sigma` il se forme un jet à la vitesse :math:`\vec{v}`, qui s'élargit
brusquement jusqu'à atteindre :math:`\vec{v}_2 = \vec{v}_1`.

.. figure:: /_static/figures/pertes-de-charge/diaphragme.png
   :width: 80%
   :alt: Diaphragme

   Diaphragme et section contractée.

.. math::

   h_{v,sing} = \zeta_{DPM} \frac{v_2^2}{2g}
   \qquad
   \zeta_{DPM} = \left( \frac{1}{C_c} - 1 \right)^2
   \qquad
   C_c = \frac{\sigma}{s}

Coudes
------

.. figure:: /_static/figures/pertes-de-charge/coudes.png
   :width: 95%
   :alt: Coudes

   Les trois types de coudes traités.

**Coude à section circulaire à courbure progressive** — formule empirique de
Weisbach :

.. math::

   \zeta_W = \left[ 0{,}131 + 1{,}8547
     \left( \frac{D}{2R_0} \right)^{7/2} \right] \frac{\theta}{90}

**Coude à angle vif**

.. math::

   \zeta_{CAV} = \sin^2 \frac{\theta}{2} + \sin^4 \frac{\theta}{2}

**Coude à angle droit muni de directrices**

.. math::

   0{,}1 < \zeta_{CAD} < 0{,}2

.. note::

   L'écart entre un coude à angle vif (:math:`\zeta \approx 1{,}0` à 90°) et le
   même coude muni de directrices (:math:`\zeta \approx 0{,}15`) est d'environ
   un facteur 7 : c'est ce qui justifie leur emploi systématique dans les
   circuits soignés.
