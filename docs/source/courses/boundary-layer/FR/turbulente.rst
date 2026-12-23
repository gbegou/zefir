Couche limite turbulente
========================

Phénoménologie
--------------

La turbulence est une propriété **de l'écoulement**, pas du fluide. Un écoulement
turbulent contient des structures tourbillonnaires d'échelles très différentes.
Des visualisations sont disponibles pour `une couche limite de plaque plane
<https://www.youtube.com/watch?v=e1TbkLIDWys>`_ et pour `une interaction
tourbillonnaire <https://www.youtube.com/watch?v=EVbdbVhzcM4>`_.

Spectre d'énergie
~~~~~~~~~~~~~~~~~

Pour chaque échelle :math:`l`, ou son inverse le nombre d'onde
:math:`\kappa = l^{-1}`, on peut sommer l'énergie :math:`E(\kappa)` des
structures associées. L'énergie cinétique turbulente est alors

.. math::

   k = \int E(\kappa)\,d\kappa

.. note::

   Le calcul du spectre passe par une décomposition de Fourier et des calculs de
   corrélation. La définition donnée ici donne l'idée de ce qu'il représente.

Le spectre s'interprète comme une **cascade d'énergie** (Richardson,
Kolmogorov) :

- les plus grandes structures extraient l'énergie de l'écoulement moyen ;
- l'énergie est transférée aux structures de plus en plus petites, avec
  :math:`E(\kappa) = C\,\varepsilon^{2/3}\kappa^{-5/3}` ;
- les plus petites structures, à l'échelle de Kolmogorov
  :math:`\kappa = 1/\eta`, la dissipent par viscosité avec un taux de
  dissipation :math:`\varepsilon`.

Effets sur la couche limite
~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Les plus grandes structures sont proches de la frontière de la couche limite,
  les plus petites proches de la paroi.
- La turbulence homogénéise l'écoulement : le profil de vitesse moyenne est plus
  plat, avec une vitesse plus élevée près de la paroi et un gradient de vitesse
  à la paroi plus élevé qu'en laminaire.
- L'inertie plus importante près de la paroi rend la couche limite turbulente
  plus résistante au décollement.

.. figure:: /_static/figures/couche-limite/canal_turbulent.png
   :width: 80%
   :alt: Vitesse instantanée et vitesse moyenne dans un canal

   Vitesse instantanée et vitesse moyenne dans un canal en régime turbulent.

Les équations de Prandtl :eq:`cl-prandtl` ne sont plus valables, car les échelles
des phénomènes ne sont plus les mêmes.

Équations de la couche limite turbulente
----------------------------------------

On part des équations RANS 2D incompressibles, qui portent sur l'écoulement moyen
(voir :doc:`equations-rans`). L'expérience donne les échelles :math:`l_t` et
:math:`u_t` des grandes structures :

- :math:`\delta \propto L / Re_L^{1/5}` : l'épaississement est plus rapide qu'en
  laminaire, car le mélange turbulent transporte la quantité de mouvement plus
  loin que la viscosité ;
- :math:`l_t \propto \delta` : les plus grandes structures occupent toute la
  hauteur de la couche limite ;
- :math:`u_t \propto u_\tau = \sqrt{\tau_p/\rho}` : l'agitation turbulente est
  fixée par le frottement à la paroi, soit quelques pour cent de la vitesse
  extérieure ;
- :math:`l_t/u_t \simeq L/U_\infty` : une grande structure évolue aussi lentement
  que la couche limite, la turbulence garde la mémoire de l'amont ;
- :math:`\overline{u'^2} \propto \overline{v'^2} \propto -\overline{u'v'}` : les fluctuations sont du
  même ordre dans toutes les directions et corrélées.

.. admonition:: Équations de couche limite turbulente (2D, incompressible)
   :class: important

   .. math::
      :label: cl-turbulente

      &\frac{\partial \overline{u}}{\partial x} + \frac{\partial \overline{v}}{\partial y} = 0 \\
      &\rho\overline{u}\frac{\partial \overline{u}}{\partial x} + \rho\overline{v}\frac{\partial \overline{u}}{\partial y}
        = -\frac{d\overline{P}}{dx} + \frac{\partial}{\partial y}\left( \mu\frac{\partial \overline{u}}{\partial y} - \rho\overline{u'v'} \right) \\
      &\frac{\partial \overline{P}}{\partial y} = 0

Signe de la corrélation u'v'
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une particule fluide qui s'éloigne de la paroi (:math:`v' > 0`) vient d'une zone
plus lente : :math:`u' = u - \overline{u} < 0`. Une particule qui s'approche de la paroi
(:math:`v' < 0`) vient d'une zone plus rapide : :math:`u' > 0`. Dans les deux cas

.. math::

   -\overline{u'v'} > 0

Le terme :math:`-\rho\overline{u'v'}` a donc le même signe que la contrainte visqueuse :
**la turbulence a sur l'écoulement moyen un effet similaire à celui de la
viscosité**. C'est l'idée de l'hypothèse de Boussinesq (voir
:doc:`modeles-turbulence`).

Profil de vitesse
-----------------

.. admonition:: Grandeurs réduites
   :class: important

   .. math::
      :label: cl-uplus

      u_\tau = \sqrt{\frac{\tau_p}{\rho}}, \qquad
      \tau_p = \mu\left.\frac{\partial \overline{u}}{\partial y}\right|_{y=0}, \qquad
      u^+ = \frac{\overline{u}}{u_\tau}, \qquad
      y^+ = \frac{y\,u_\tau}{\nu}

**Sous-couche visqueuse.** Très près de la paroi, la viscosité est prédominante
sur la turbulence, l'inertie et la pression. L'équation de quantité de mouvement
se réduit à

.. math::

   &\frac{\partial}{\partial y}\left(\mu\frac{\partial \overline{u}}{\partial y}\right) = 0
   \quad\Rightarrow\quad
   \mu\frac{\partial \overline{u}}{\partial y} = \tau_p(x) \\
   &\quad\Rightarrow\quad
   \overline{u} = \frac{\tau_p}{\mu}\,y = \frac{u_\tau^2}{\nu}\,y

soit, en grandeurs réduites, :math:`u^+ = y^+`.

**Zone log.** Plus haut, une analyse dimensionnelle montre que

.. math::

   \frac{\partial \overline{u}}{\partial y} = \frac{1}{\kappa}\frac{u_\tau}{y}
   \quad\Rightarrow\quad
   \frac{\partial u^+}{\partial y^+} = \frac{1}{\kappa\,y^+}
   \quad\Rightarrow\quad
   u^+ = \frac{1}{\kappa}\ln y^+ + C

où :math:`\kappa = 0{,}41` est la constante de von Kármán. Cette région fait le
lien entre la zone interne et la zone externe.

**Zone externe.** Loin de la paroi, le profil suit une loi de sillage :

.. math::

   \frac{\overline{u} - u_e}{u_\tau} = f\left(\frac{y}{\delta}\right)

.. figure:: /_static/figures/couche-limite/profil_uplus.png
   :width: 70%
   :alt: Profil de vitesse réduite u+ en fonction de y+

   Profil de vitesse d'une couche limite turbulente en grandeurs réduites.

Conséquence pour les calculs CFD
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un modèle de turbulence doit représenter correctement ces trois régions. On
distingue deux traitements de la paroi :

- **modèles « bas Reynolds »** : la sous-couche visqueuse est maillée, avec
  :math:`y^+ = 1` à la première maille et 20 à 30 points dans la couche limite.
  :math:`C_f` est déduit du calcul ;
- **modèles « haut Reynolds »** : :math:`C_f` et la vitesse de la première maille
  viennent d'une loi de paroi, avec :math:`y^+ \simeq 100`. La loi ne doit pas
  être utilisée en dehors de son domaine de validité.

Relations de plaque plane
-------------------------

Contrairement au cas laminaire, il n'existe pas de solution analytique exacte :
on utilise des corrélations.

.. admonition:: Plaque plane turbulente incompressible
   :class: important

   Pour :math:`5\,10^5 < Re_x < 10^7` :

   .. math::
      :label: cl-plaque-turbulente

      \delta = 0{,}38\,\frac{x}{Re_x^{1/5}}, \qquad
      C_f = \frac{0{,}0592}{Re_x^{1/5}}

Les profils de vitesse peuvent être approchés par

.. math::

   &\text{laminaire :}\quad
   \frac{u}{u_e} \simeq 2\frac{y}{\delta} - 2\left(\frac{y}{\delta}\right)^3
     + \left(\frac{y}{\delta}\right)^4 \\
   &\text{turbulent :}\quad
   \frac{\overline{u}}{\overline{u_e}} \simeq \left(\frac{y}{\delta}\right)^{1/7}

.. warning::

   Ces approximations ne doivent pas être utilisées pour estimer le frottement :
   le profil en puissance 1/7 a une pente infinie à la paroi.

.. list-table:: Hauteur de couche limite en :math:`x = L`, laminaire et turbulente
   :header-rows: 1

   * - Cas
     - :math:`U` (m/s)
     - :math:`L` (m)
     - :math:`Re_L`
     - :math:`\delta` laminaire
     - :math:`\delta` turbulent
   * - 1
     - 210
     - 10
     - :math:`6{,}4\,10^7`
     - 1,25 mm
     - 10,4 cm
   * - 2
     - 36
     - 5
     - :math:`1{,}2\,10^7`
     - 1,43 mm
     - 7,3 cm
   * - 3
     - 10,3
     - 70
     - :math:`7{,}0\,10^8`
     - 2,64 mm
     - 45 cm
   * - 4
     - 83
     - 200
     - :math:`1{,}1\,10^9`
     - 5,97 mm
     - 1,2 m

Pour :math:`Re_L > 10^7`, la loi en 1/5 est hors de son domaine de validité : on
ne garde que l'ordre de grandeur.

Hauteur de première maille
~~~~~~~~~~~~~~~~~~~~~~~~~~

On cherche :math:`y_1` tel que :math:`y^+ = 1` en :math:`x = L`. On calcule
successivement :math:`Re_L`, :math:`C_f` avec :eq:`cl-plaque-turbulente`,
:math:`u_\tau = u_e\sqrt{C_f/2}` puis :math:`y_1 = y^+\nu/u_\tau`.

.. list-table::
   :header-rows: 1

   * - :math:`L` (m)
     - :math:`U_\infty` (m/s)
     - :math:`\nu` (m²/s)
     - :math:`C_f`
     - :math:`u_\tau` (m/s)
     - :math:`y_1` (m)
   * - 4
     - 30
     - :math:`1{,}5\,10^{-5}`
     - :math:`2{,}46\,10^{-3}`
     - 1,05
     - :math:`1{,}42\,10^{-5}`
   * - 5
     - 210
     - :math:`3{,}55\,10^{-5}`
     - :math:`1{,}90\,10^{-3}`
     - 6,47
     - :math:`5{,}49\,10^{-6}`
   * - 200
     - 80
     - :math:`1{,}5\,10^{-5}`
     - :math:`9{,}26\,10^{-4}`
     - 1,72
     - :math:`8{,}71\,10^{-6}`

.. note::

   Dans le dernier cas :math:`Re_L \simeq 10^9`, hors du domaine de la loi en
   1/5. La corrélation de Schlichting donne :math:`C_f \simeq 1{,}4\,10^{-3}` et
   :math:`y_1 \simeq 7\,10^{-6}` m.

Résumé
------

- Les écoulements turbulents sont multi-échelles et instationnaires. Les résoudre
  directement est possible, mais trop coûteux pour les applications industrielles.
- On s'intéresse à l'écoulement moyen (équations RANS), au prix d'un problème de
  fermeture : il faut modéliser le tenseur des contraintes de Reynolds.
- Le profil de vitesse comprend une sous-couche visqueuse, une région log et une
  région externe.
- Le maillage doit être cohérent avec le traitement de paroi : il faut vérifier
  :math:`y^+` à la première maille.
