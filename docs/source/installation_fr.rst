:orphan:

Installation
============

Prérequis
---------

- Python 3.10 ou plus récent
- NumPy >= 1.20
- Matplotlib >= 3.5
- SciPy >= 1.7
- PySide6 >= 6.0, seulement pour les fenêtres interactives

Installation depuis les sources
-------------------------------

1. Cloner le dépôt :

.. code-block:: bash

   git clone https://github.com/gbegou/zefir.git
   cd zefir

2. Installer en mode développement :

.. code-block:: bash

   pip install -e ".[gui]"

Sans ``[gui]``, les calculs et les figures fonctionnent, mais pas les fenêtres
interactives.

Vérifier l'installation
-----------------------

Tester la ligne de commande :

.. code-block:: bash

   python -m zefir --help

Ou tester directement la fenêtre :

.. code-block:: bash

   python -m zefir potentialflow --help

Ou depuis Python :

.. code-block:: bash

   python -c "from zefir.gui.potential import PotentialFlowGUI; print('Installation successful!')"

Ligne de commande
-----------------

Une fois installé, ZEFIR fournit une ligne de commande :

.. code-block:: bash

   # Show all available commands
   python -m zefir --help

   # Launch the potential flow GUI
   python -m zefir potentialflow

   # Show potential flow options
   python -m zefir potentialflow --help

Les fenêtres disponibles sont détectées automatiquement, ce qui facilite l'ajout de
nouvelles applications.