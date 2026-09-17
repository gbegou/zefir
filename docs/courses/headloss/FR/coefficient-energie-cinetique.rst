Coefficient d'énergie cinétique
===============================

Définition
----------

La **pression totale moyenne** :math:`p_t` et la **charge totale moyenne**
:math:`H` sont définies par

.. math::

   p_t = \frac{\mathcal{P}}{q_v}
       = \frac{\displaystyle\iint_S \left( \frac{1}{2}\rho v^2 + \rho g z + p \right)
         \vec{v} \cdot \vec{n}\, \mathrm{d}S}{\displaystyle\iint_S \vec{v} \cdot \vec{n}\, \mathrm{d}S}
   \qquad\qquad
   H = \frac{p_t}{\rho g} = \frac{\mathcal{P}}{\rho g q_v} = \frac{\mathcal{P}}{g \dot{m}}

En séparant les contributions, :math:`\iint_S v\, \mathrm{d}S = S \langle v \rangle = q_v`
pour le premier terme et :math:`\iint_S \frac{v^2}{2g} v\, \mathrm{d}S
= \frac{\alpha}{2g} S \langle v \rangle^3` pour le second :

.. admonition:: Charge totale moyenne
   :class: important

   .. math::
      :label: charge-totale

      H = \frac{p + \rho g z}{\rho g} + \alpha \frac{\langle v \rangle^2}{2g}

   où :math:`\alpha` est le **coefficient d'énergie cinétique**

   .. math::
      :label: alpha

      \alpha = \frac{1}{S \langle v \rangle^3} \iint_S v^3\, \mathrm{d}S

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Régime
     - :math:`\alpha`
   * - laminaire
     - :math:`2`
   * - turbulent
     - :math:`\approx 1{,}05`

.. note::

   :math:`\alpha` corrige le fait que la moyenne du cube de la vitesse n'est
   pas le cube de la moyenne. En turbulent le profil est presque plat, d'où
   :math:`\alpha` proche de 1 ; en laminaire le profil parabolique donne
   exactement 2.

Théorème de Bernoulli généralisé pour une conduite simple
-----------------------------------------------------------

**Hypothèses :** écoulement permanent d'un fluide visqueux incompressible, dans
une conduite à section droite variable.

En appliquant :eq:`cotton-fortier` au domaine :math:`\mathcal{V}` avec
:math:`U = gz`, le terme instationnaire et le terme
:math:`\iiint P\, \mathrm{div}\,\vec{v}\, \mathrm{d}V` s'annulent. Avec
:math:`\partial \mathcal{V} = S_e \cup S_s \cup S_{lat}` :

.. math::

   \oiint_{\partial \mathcal{V}} \left( \frac{1}{2}\rho v^2 + \rho g z + p \right)
     \vec{v} \cdot \vec{n}\, \mathrm{d}S = -\mathcal{P}_\mu + \dot{W}

soit :math:`-\mathcal{P}_e + \mathcal{P}_s = -\mathcal{P}_\mu + \dot{W}`, d'où
la différence de charge

.. math::

   H_s - H_e = -\frac{\mathcal{P}_\mu}{\dot{m} g} + \frac{\dot{W}}{\dot{m} g}

En y injectant :eq:`charge-totale` :

.. math::
   :label: bernoulli-conduite

   \left( \alpha_s \frac{\langle v_s \rangle^2}{2g} + z_s + \frac{p_s}{\rho g} \right)
   - \left( \alpha_e \frac{\langle v_e \rangle^2}{2g} + z_e + \frac{p_e}{\rho g} \right)
   = -\frac{\mathcal{P}_\mu}{\dot{m} g} + \frac{\dot{W}}{\dot{m} g}

Machines et forme finale
------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Hauteur de charge
     - Expression
   * - pompe
     - :math:`h_{\text{pompe},u} = \dfrac{\dot{W}_{\text{pompe},u}}{\dot{m}g}
       = \dfrac{\eta_{\text{pompe}} \dot{W}_{\text{pompe}}}{\dot{m}g}`
   * - turbine
     - :math:`h_{\text{turb},e} = \dfrac{\dot{W}_{\text{turb},e}}{\dot{m}g}
       = \dfrac{\dot{W}_{\text{turb}}}{\eta_{\text{turb}} \dot{m}g}`
   * - viscosité
     - :math:`h_v = \dfrac{\mathcal{P}_\mu}{\dot{m}g}`

.. admonition:: Conservation de l'énergie — forme de travail
   :class: important

   .. math::
      :label: conservation-energie

      \left( \alpha_s \frac{\langle v_s \rangle^2}{2g} + z_s + \frac{p_s}{\rho g} \right)
      - \left( \alpha_e \frac{\langle v_e \rangle^2}{2g} + z_e + \frac{p_e}{\rho g} \right)
      = -h_v + h_{\text{pompe},u} - h_{\text{turb},e}

   C'est la relation qu'on utilise pour dimensionner un réseau : :math:`h_v` se
   calcule par :doc:`darcy-weisbach` et :doc:`pertes-singulieres`.
