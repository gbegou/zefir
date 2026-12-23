Validation d'un calcul
======================

.. list-table:: Sources d'erreur et vérifications
   :header-rows: 1
   :widths: 16 28 28 28

   * -
     - Résidu
     - Erreur de discrétisation
     - Erreur de modèle
   * - Question
     - Les équations discrètes sont-elles bien résolues ?
     - Le maillage et le schéma sont-ils assez fins ?
     - Les équations résolues sont-elles les bonnes ?
   * - Vérification
     - courbes de résidu, grandeurs surveillées
     - convergence en maillage, passage à l'ordre 2
     - comparaison à l'expérience, sensibilité au modèle de turbulence
   * - Cours
     - :doc:`integration-temporelle`
     - :doc:`qualite-maillage`, :doc:`schema-spatial`
     - :doc:`navier-stokes`, :doc:`turbulence`

Un résidu de :math:`10^{-10}` sur un maillage trop grossier donne une solution convergée, mais
fausse.

Points à vérifier
-----------------

- Le résidu a chuté et les grandeurs d'intérêt (:math:`C_d`, débit) sont stabilisées.
- Les bilans de masse et d'énergie sont équilibrés.
- Le :math:`y^+` correspond au traitement de paroi choisi.
- Le résultat ne change plus quand on raffine le maillage.
- Le résultat est comparé à des mesures ou à une solution de référence.

À retenir
---------

- **Modélisation** : Navier-Stokes exprime trois bilans sur un volume de fluide (masse,
  quantité de mouvement, énergie). Il faut fermer le système avec une loi d'état, une loi de
  viscosité et un modèle de turbulence.
- **Discrétisation** : les volumes finis sont un bilan de flux sur chaque maille. Le maillage,
  les conditions aux limites et la taille du domaine font partie du problème posé.
- **Schéma spatial** : décentré d'ordre 1, robuste mais diffusif ; centré d'ordre 2, précis mais
  oscillant ; un limiteur combine les avantages des deux.
- **Intégration temporelle** : l'explicite limite le pas de temps par le CFL, l'implicite résout
  un système linéaire à chaque itération.
- La CFD est un outil, pas une finalité : il faut se poser les bonnes questions avant de se
  lancer dans une étude.
