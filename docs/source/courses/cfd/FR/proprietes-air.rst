Propriétés de l'air
===================

L'air est décrit par trois variables thermodynamiques, dont deux indépendantes : la
masse volumique :math:`\rho` (kg/m³), la pression :math:`p` (Pa) et la température
:math:`T` (K). Le modèle à choisir dépend du niveau de température.

.. list-table::
   :header-rows: 1
   :widths: 22 26 26 26

   * -
     - Calorifiquement parfait, :math:`T < 500` K
     - Thermiquement parfait, :math:`500 < T < 1500` K
     - Gaz réel, :math:`T > 1500` K
   * - Équation d'état
     - :math:`\dfrac{p}{\rho} = RT`
     - :math:`\dfrac{p}{\rho} = RT`
     - :math:`p = p(\rho, T)`
   * - Énergie interne massique (J/kg)
     - :math:`e = C_v T`
     - :math:`e = \displaystyle\int C_v(T)\,dT`
     - :math:`e = e(\rho, T)`
   * - Enthalpie massique :math:`h = e + p/\rho` (J/kg)
     - :math:`h = C_p T`
     - :math:`h = \displaystyle\int C_p(T)\,dT`
     - :math:`h = h(\rho, T)`
   * - Entropie massique (J/kg/K)
     - :math:`S = C_v\ln\dfrac{p}{\rho^\gamma}`
     - :math:`dS = C_v(T)\dfrac{dT}{T} - R\dfrac{d\rho}{\rho}`
     - :math:`S = S(\rho, T)`
   * - Rapport :math:`\gamma = C_p/C_v`
     - 1,4
     - :math:`\gamma(T)`
     - diagramme de Mollier

La constante massique de l'air est :math:`R = 8314/28{,}966 = 287{,}0` J/kg/K. Pour un
gaz parfait :math:`C_p - C_v = R` ; à basse température :math:`C_p = 1004` J/kg/K et
:math:`C_v = 717` J/kg/K.

Les effets de gaz réel sont à prendre en compte à haute température : chambres de
combustion, moteurs-fusées, véhicules hypersoniques.
