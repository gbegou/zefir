Modélisation de la turbulence
=============================

Équations RANS
--------------

Reynolds décrit l'écoulement turbulent comme une moyenne et une fluctuation,
:math:`\phi = \overline{\phi} + \phi'`. Les équations RANS portent sur le mouvement moyen :

.. math::
   :label: cfd-rans

   &\rho\frac{\partial \vec{\overline{V}}}{\partial t} + \rho\,\overline{\overline{\mathrm{grad}}}\left(\vec{\overline{V}}\right)\cdot\vec{\overline{V}}
     = -\vec{\mathrm{grad}}\,\overline{P} + \vec{\mathrm{div}}\left( \overline{\overline{\overline{\sigma}_v}} + \overline{\overline{R}} \right) \\
   &R_{ij} = -\rho\,\overline{u_i'u_j'}

Le tenseur des contraintes de Reynolds :math:`\overline{\overline{R}}` ajoute 6 inconnues sans apporter
d'équation. Le rôle du **modèle de turbulence** est de l'exprimer en fonction des
grandeurs moyennes. La démonstration est donnée dans le cours de couche limite :
:doc:`/courses/boundary-layer/FR/equations-rans`.

Viscosité turbulente
--------------------

La plupart des modèles utilisent l'hypothèse de Boussinesq : la turbulence a des
effets comparables à ceux de la viscosité, donc

.. math::

   \overline{\overline{R}} = 2\mu_t\overline{\overline{D}} - \frac{2}{3}\rho k_t\overline{\overline{I}}

où :math:`\mu_t` est une viscosité turbulente, propriété de l'écoulement et non du
fluide. Il reste à calculer :math:`\mu_t`, avec une ou plusieurs équations de
transport. Ces équations sont détaillées dans
:doc:`/courses/boundary-layer/FR/modeles-turbulence`.

.. list-table:: Modèles principaux et gamme de validité
   :header-rows: 1
   :widths: 24 38 38

   * - Modèle
     - Points forts
     - Limites
   * - 0 équation : Baldwin-Lomax, Cebeci-Smith
     - écoulements cisaillés libres, avec une calibration ad hoc
     - écoulements complexes ; modèles historiques, plus utilisés dans l'industrie
   * - 1 équation : Spalart-Allmaras (1994)
     - couche limite attachée, gradient de pression adverse, chocs
     - écoulements 3D complexes et coins : décollements trop étendus
   * - 2 équations : :math:`k-\varepsilon` (Jones-Launder)
     - écoulements cisaillés
     - forts gradients de pression
   * - 2 équations : :math:`k-\omega` SST (Menter)
     - meilleur en couche limite et en gradient de pression adverse
     - décollement précoce, chocs

.. admonition:: Pas de modèle universel
   :class: important

   Le choix dépend de l'application. Il faut valider autant que possible les
   simulations par rapport à des données expérimentales, et vérifier la sensibilité
   de la solution au modèle.

Les comparaisons de modèles sur des cas de référence, comme la marche descendante,
sont disponibles sur le site `Turbulence Modeling Resource
<https://turbmodels.larc.nasa.gov/>`_ de la NASA.

Traitement de la paroi
----------------------

Le profil de vitesse moyenne d'une couche limite turbulente est auto-semblable quand
on l'exprime avec la vitesse de frottement :math:`u_\tau = \sqrt{\tau_p/\rho}` :

.. math::
   :label: cfd-loi-paroi

   U^+ = \frac{u}{u_\tau}, \qquad y^+ = \frac{y\,u_\tau}{\nu}, \qquad
   U^+ = \frac{1}{0{,}41}\ln y^+ + 5{,}0 \quad\text{(zone log)}

.. figure:: /_static/figures/cfd/loi_paroi.png
   :width: 65%
   :alt: Loi de paroi

   Profil de vitesse d'une couche limite turbulente.

La vitesse varie fortement près de la paroi, et le frottement pariétal dépend de la
résolution de cette zone. Deux approches existent.

.. list-table::
   :header-rows: 1
   :widths: 18 41 41

   * -
     - Modèles bas-Reynolds
     - Modèles haut-Reynolds
   * - Principe
     - le modèle est résolu jusqu'à la paroi, avec des fonctions d'amortissement
     - l'influence de la paroi est traitée par une condition limite spécifique : la
       **loi de paroi** (*wall function*)
   * - Première maille
     - :math:`\Delta y^+ \simeq 1`, au moins 20 mailles dans la couche limite
     - :math:`\Delta y^+ \simeq 100`
   * - Coût
     - élevé, mais aujourd'hui standard industriel
     - plus faible
   * - Domaine
     - général
     - corrélations empiriques, à utiliser avec prudence en dehors de leur domaine de
       calibration

.. list-table::
   :widths: 50 50

   * - .. figure:: /_static/figures/cfd/paroi_bas_re.png
          :alt: Maillage de paroi pour un modèle bas-Reynolds

          Modèle bas-Reynolds
     - .. figure:: /_static/figures/cfd/paroi_lois.png
          :alt: Maillage de paroi pour une loi de paroi

          Loi de paroi

.. warning::

   Il faut toujours vérifier la valeur de :math:`\Delta y^+` en première maille après
   un premier calcul, et sa cohérence avec le traitement de paroi choisi. La hauteur
   de première maille s'estime à l'avance avec une corrélation de plaque plane : voir
   :doc:`/courses/boundary-layer/FR/turbulente`.
