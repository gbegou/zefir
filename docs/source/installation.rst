Installation
============

Requirements
------------

- Python 3.10 or higher
- NumPy >= 1.20
- Matplotlib >= 3.5
- SciPy >= 1.7
- PySide6 >= 6.0, for the interactive windows only

Installing from Source
----------------------

1. Clone the repository:

.. code-block:: bash

   git clone https://github.com/gbegou/zefir.git
   cd zefir

2. Install in development mode:

.. code-block:: bash

   pip install -e ".[gui]"

Without ``[gui]``, the computations and the figures work but not the interactive windows.

Verifying Installation
----------------------

Test that the CLI works correctly:

.. code-block:: bash

   python -m zefir --help

Or test the GUI directly:

.. code-block:: bash

   python -m zefir potentialflow --help

You can also test programmatically:

.. code-block:: bash

   python -c "from zefir.gui.potential import PotentialFlowGUI; print('Installation successful!')"

Command-Line Interface
----------------------

After installation, ZEFIR provides a command-line interface:

.. code-block:: bash

   # Show all available commands
   python -m zefir --help

   # Launch the potential flow GUI
   python -m zefir potentialflow

   # Show potential flow options
   python -m zefir potentialflow --help

The CLI supports dynamic discovery of GUI packages, making it easy to extend with new applications.