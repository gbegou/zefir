Effets du gradient de pression
==============================

Accélération et ralentissement
------------------------------

D'après :eq:`cl-euler-exterieur`, le gradient de pression et l'accélération de
l'écoulement extérieur sont de signes opposés :

- :math:`dP/dx < 0` : l'écoulement extérieur accélère, le gradient de pression est
  **favorable** ;
- :math:`dP/dx > 0` : l'écoulement extérieur ralentit, le gradient de pression est
  **défavorable** (ou adverse).

Sur un élément de fluide :math:`dx\,dy` de profondeur unité, les efforts de
pression et de viscosité s'écrivent

.. math::

   \vec{F}_{press} = -\frac{dP}{dx}\,dx\,dy\,\vec{e}_x, \qquad
   \vec{F}_{visc} = \frac{\partial \tau}{\partial y}\,dx\,dy\,\vec{e}_x

Décollement
-----------

En gradient de pression positif, la vitesse près de la paroi est de plus en plus
faible : les particules fluides ont moins d'inertie pour lutter contre les
efforts de pression. Si le gradient est assez intense, la vitesse longitudinale
devient négative près de la paroi. C'est le **décollement** de la couche limite
(*separation*), avec un écoulement de retour.

.. figure:: /_static/figures/couche-limite/decollement.png
   :width: 90%
   :alt: Évolution des profils de vitesse jusqu'au décollement

   Évolution du profil de vitesse le long de la paroi. Au point de décollement,
   :math:`(\partial u/\partial y)_{y=0} = 0`.

Le coefficient de frottement diminue, s'annule au point de décollement, puis
devient négatif dans la zone décollée. Deux scénarios sont possibles :

- l'écoulement décolle complètement, ce qui conduit par exemple au décrochage
  d'une aile ;
- le gradient de pression diminue ou la couche limite transitionne, et elle
  **recolle** : la zone décollée forme un bulbe.

.. figure:: /_static/figures/couche-limite/bulbe.png
   :width: 100%
   :alt: Bulbe de décollement laminaire

   Bulbe de décollement avec transition et recollement turbulent.

Aspiration et soufflage
-----------------------

Avec une vitesse normale imposée à la paroi, :math:`v_p \neq 0`, l'équation de
quantité de mouvement à la paroi s'écrit, en incompressible :

.. math::

   \mu\left.\frac{\partial^2 u}{\partial y^2}\right|_{y=0}
     = \frac{dP}{dx} + \rho v_p\left.\frac{\partial u}{\partial y}\right|_{y=0}

.. list-table::
   :header-rows: 1

   * -
     - Aspiration (:math:`v_p < 0`)
     - Soufflage (:math:`v_p > 0`)
   * - Agit comme
     - :math:`dP/dx < 0`
     - :math:`dP/dx > 0`
   * - Profil de vitesse
     - plus plein
     - point d'inflexion
   * - :math:`\delta` et :math:`C_f`
     - :math:`\delta` diminue, :math:`C_f` augmente
     - :math:`\delta` augmente, :math:`C_f` diminue
   * - Décollement et transition
     - retardés
     - favorisés
   * - Exemple
     - parois de la soufflerie S2MA
     - protection thermique d'une paroi

.. figure:: /_static/figures/couche-limite/aspiration_soufflage.png
   :width: 60%
   :alt: Profils de vitesse avec aspiration et soufflage

   Plaque plane laminaire avec :math:`v_p \propto 1/\sqrt x`.

Solutions de Falkner-Skan et Hartree
------------------------------------

Les solutions auto-similaires se généralisent à une vitesse extérieure de la forme

.. math::
   :label: cl-falkner-skan-ue

   u_e(x) = k\,x^m, \qquad m = \frac{\beta_H}{2 - \beta_H}

où :math:`\beta_H` est le paramètre de Hartree. C'est la vitesse à la paroi d'un
dièdre d'angle :math:`\pi\beta_H`. Le gradient de pression correspondant n'est pas
constant :

.. math::

   \frac{dP}{dx} = -\rho_e u_e\frac{du_e}{dx} = -m\,k^2\rho_e\,x^{2m-1}

.. figure:: /_static/figures/couche-limite/diedres.png
   :width: 60%
   :alt: Écoulements sur un dièdre selon la valeur de beta_H

   Géométries correspondant aux valeurs de :math:`\beta_H`.

.. admonition:: Du dièdre à la loi de vitesse extérieure
   :collapsible: closed

   L'écoulement extérieur est celui d'un fluide parfait, incompressible et
   irrotationnel : :math:`\Delta\psi = 0`, avec
   :math:`u_r = \dfrac{1}{r}\frac{\partial \psi}{\partial \theta}` et
   :math:`u_\theta = -\frac{\partial \psi}{\partial r}`.

   .. figure:: /_static/figures/couche-limite/secteur_diedre.png
      :width: 60%
      :alt: Secteur angulaire entre la paroi du dièdre et l'axe amont

   Le domaine est le secteur compris entre la paroi (:math:`\theta = 0`) et l'axe
   amont (:math:`\theta = \alpha`), avec :math:`\alpha = \pi - \pi\beta_H/2` et
   :math:`\psi = 0` sur ces deux lignes. Le dièdre est infini : il n'y a pas de
   longueur caractéristique, et la solution est une puissance de :math:`r` :

   .. math::

      \psi = A\,r^n\sin(n\theta), \qquad
      \sin(n\alpha) = 0 \;\Rightarrow\;
      n = \frac{\pi}{\alpha} = \frac{2}{2 - \beta_H}

   À la paroi, :math:`r = x` et

   .. math::

      u_e(x) = A\,n\,x^{n-1} = k\,x^m, \qquad
      m = n - 1 = \frac{\beta_H}{2 - \beta_H}

.. admonition:: Équation de Falkner-Skan
   :class: important

   .. math::
      :label: cl-falkner-skan

      f''' + f f'' + \beta_H\left(1 - f'^2\right) = 0, \qquad
      \eta = \frac{y}{\Delta(x)}, \quad
      \Delta(x) = \sqrt{\frac{2}{m+1}}\,\frac{x}{\sqrt{Re_x}}

   avec les mêmes conditions aux limites que :eq:`cl-blasius`.

.. figure:: /_static/figures/couche-limite/falkner_skan.png
   :width: 60%
   :alt: Profils de vitesse de Falkner-Skan

   Profils de vitesse selon :math:`\beta_H`. D'après Cousteix.

- Le frottement, donc :math:`f''(0)`, augmente avec :math:`\beta_H`, c'est-à-dire
  quand l'écoulement est accéléré.
- Pour :math:`-0{,}1988 < \beta_H < 0`, deux solutions existent : une solution
  attachée et une solution décollée (Stewartson).
- Pour :math:`\beta_H = -0{,}1988`, le frottement est nul : c'est la limite de
  décollement laminaire.
- Au-delà de :math:`\beta_H = 1`, il n'y a plus d'interprétation par un dièdre.

.. list-table:: Cas particuliers
   :header-rows: 1

   * -
     - Plaque plane (Blasius)
     - Point d'arrêt (Hiemenz)
   * - Paramètres
     - :math:`\beta_H = 0`, :math:`m = 0`
     - :math:`\beta_H = 1`, :math:`m = 1`
   * - :math:`u_e`
     - :math:`k = cte`
     - :math:`k\,x`
   * - :math:`f''(0)`
     - 0,4696
     - 1,2326
   * - :math:`\eta_\delta`
     - 3,67
     - 3,139
   * - :math:`I_1`, :math:`I_\theta`
     - 1,217 et 0,4696
     - 0,6478 et 0,2921
   * - :math:`\delta`
     - :math:`5{,}2\,x/\sqrt{Re_x}`
     - :math:`3{,}139\sqrt{\nu/k}`
   * - :math:`\delta_1`
     - :math:`1{,}72\,x/\sqrt{Re_x}`
     - :math:`0{,}6478\sqrt{\nu/k}`
   * - :math:`\theta`
     - :math:`0{,}664\,x/\sqrt{Re_x}`
     - :math:`0{,}2921\sqrt{\nu/k}`
   * - :math:`C_f`
     - :math:`0{,}664/\sqrt{Re_x}`
     - :math:`\dfrac{2{,}465}{x}\sqrt{\nu/k}`

Au point d'arrêt, la hauteur de la couche limite est constante.
