Effets de compressibilité et effets thermiques
==============================================

Effets du nombre de Mach
------------------------

Le nombre de Mach à la frontière de la couche limite est

.. math::

   M_e = \frac{u_e}{\sqrt{\gamma r_g T_e}}

avec, pour l'air, :math:`r_g = 287{,}05` J/K/kg et :math:`\gamma = 1{,}4`.

- **Hauteur.** Si :math:`M_e` augmente, le fluide s'échauffe, sa masse volumique
  diminue et :math:`\delta` augmente. En hypersonique, :math:`Re_x` est en plus
  souvent plus faible.
- **Frottement.** Il est corrigé par une **fonction de compressibilité**
  :math:`f_c`, généralement inférieure à 1 :

  .. math::
     :label: cl-fc

     C_f = f_c\,C_{f_i}

  où :math:`C_{f_i}` est le coefficient de frottement incompressible.

.. figure:: /_static/figures/couche-limite/fonction_compressibilite.png
   :width: 70%
   :alt: Fonction de compressibilité en fonction du nombre de Mach

   Fonction de compressibilité en laminaire, calculée avec :eq:`cl-fc-lam`.

Plaque plane compressible
~~~~~~~~~~~~~~~~~~~~~~~~~

À la frontière, pour :math:`dP/dx = 0`, les équations de Prandtl donnent
:math:`u_e = cte` et :math:`T_e = cte`, donc :math:`\rho_e = cte`. L'équation de
von Kármán garde la forme :math:`d\theta/dx = C_f/2`.

Solution de Levy-Lees
~~~~~~~~~~~~~~~~~~~~~

Pour information : si :math:`\rho\mu = cte`, le changement de variables

.. math::

   &\eta = \frac{u_e}{\sqrt{2\xi}}\int_0^y \rho\,dy, \qquad
   \xi = \int_0^x \rho_e u_e \mu_e\,dx \\
   &\frac{u}{u_e} = f'(\eta), \qquad
   \frac{h_i}{h_{ie}} = g(\eta)

conduit au système

.. math::

   &f''' + f f'' + \beta_H\left(g - f'^2\right) = 0 \\
   &g'' + P_r f g' = (1 - P_r)\,
     \frac{(\gamma - 1)M_e^2}{1 + \frac{\gamma - 1}{2}M_e^2}
     \left( f' f''' + f''^2 \right)

avec :math:`f(0) = f'(0) = 0`, :math:`f'(\eta_{max}) = g(\eta_{max}) = 1`, et à la
paroi :math:`g(0) = T_p/T_{ie}` ou :math:`g'(0) = 0`.

.. figure:: /_static/figures/couche-limite/levy_lees.png
   :width: 55%
   :alt: Profils de vitesse de Levy-Lees

   Profils de vitesse pour :math:`M_e = 2`, paroi adiabatique.

Température de frottement
-------------------------

.. admonition:: Température de frottement
   :class: important

   C'est la température de la paroi quand elle est athermane
   (:math:`\Phi_p = 0`). On l'évalue avec un facteur de récupération :math:`r` :

   .. math::
      :label: cl-tf

      T_f = T_e\left( 1 + r\,\frac{\gamma - 1}{2} M_e^2 \right)

   avec :math:`r = 0{,}85` en laminaire et :math:`r = 0{,}9` en turbulent.

.. admonition:: Exemple
   :class: tip

   En laminaire, avec :math:`T_e = 200` K : :math:`T_f = 1424` K pour
   :math:`M_e = 6`, et :math:`T_f = 276{,}5` K pour :math:`M_e = 1{,}5`.

Le sens du flux de chaleur dépend de la position de :math:`T_p` par rapport à
:math:`T_f`, **et non par rapport à** :math:`T_e` :

- paroi chaude, :math:`T_p > T_f` : :math:`\Phi_p > 0`, la paroi chauffe le
  fluide ;
- paroi froide, :math:`T_p < T_f` : :math:`\Phi_p < 0`, le fluide chauffe la
  paroi.

.. figure:: /_static/figures/couche-limite/profils_temperature.png
   :width: 100%
   :alt: Profils de température d'une plaque plane laminaire

   Profils de température d'une plaque plane laminaire, calculés avec
   :math:`P_r = 1` et :math:`\rho\mu = cte` (soit :math:`r = 1`). À gauche, effet
   du nombre de Mach ; à droite, effet de la température de paroi.

Coefficient de flux de chaleur
------------------------------

Le coefficient de flux de chaleur, ou nombre de Stanton, est défini par

.. math::
   :label: cl-ch

   C_h = \frac{\Phi_p}{\rho_e u_e C_p\,(T_p - T_f)}, \qquad
   \Phi_p = -\lambda_c\left.\frac{\partial T}{\partial y}\right|_{y=0}

où :math:`\Phi_p` est le flux **reçu par le fluide** et
:math:`C_p \simeq 1005` J/K/kg pour l'air.

.. admonition:: Analogie de Reynolds
   :class: important

   Le flux de chaleur est lié au frottement :

   .. math::
      :label: cl-analogie

      C_h = s\,\frac{C_f}{2}

   où le facteur d'analogie de Reynolds :math:`s` vaut 1,24. Cette analogie
   montre ses limites près du décollement : le frottement s'y annule, mais pas le
   flux de chaleur.

Pour calculer :math:`\Phi_p` connaissant :math:`T_p` :

1. calculer :math:`C_{f_i}` avec les relations de plaque plane incompressible ;
2. en déduire :math:`C_f = f_c C_{f_i}` ;
3. en déduire :math:`C_h = s\,C_f/2` ;
4. calculer :math:`T_f` avec :eq:`cl-tf` ;
5. en déduire :math:`\Phi_p = \rho_e u_e C_p\,(T_p - T_f)\,C_h`.

Calcul de la fonction de compressibilité
----------------------------------------

La correction repose sur le concept d'**enthalpie de référence**. On garde la
forme de la relation incompressible, en évaluant les propriétés du fluide à une
température de référence :math:`T^*` :

.. math::

   \tau_p = \frac{1}{2}\rho^* u_e^2\,
     \frac{0{,}664}{\sqrt{\rho^* u_e x/\mu(T^*)}}, \qquad
   C_f = \frac{\tau_p}{\frac{1}{2}\rho_e u_e^2}

Comme :math:`\partial P/\partial y = 0`, :math:`\rho^*/\rho_e = T_e/T^*` et

.. math::
   :label: cl-fc-lam

   f_{c,lam} = \sqrt{\frac{\rho^*\mu^*}{\rho_e\mu_e}}
     = \left( \frac{\mu^*/\mu_e}{T^*/T_e} \right)^{1/2}

En turbulent, avec la loi en 1/5 et la même température de référence :

.. math::

   f_{c,tur} = \left( \frac{T^*}{T_e} \right)^{-4/5}
     \left( \frac{\mu^*}{\mu_e} \right)^{1/5}

La température de référence peut être obtenue par la corrélation de Monaghan, et
la viscosité par la loi de Sutherland :

.. math::

   T^* - T_e &= 0{,}54\,(T_p - T_e) + 0{,}16\,(T_f - T_e) \\
   \mu(T) &= \mu_{ref}\left( \frac{T}{T_{ref}} \right)^{3/2}
     \frac{S + T_{ref}}{S + T}

avec, pour l'air, :math:`\mu_{ref} = 1{,}716\,10^{-5}` kg/m/s,
:math:`T_{ref} = 273{,}15` K et :math:`S = 110{,}4` K.
