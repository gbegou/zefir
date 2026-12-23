"""Tests for GUI main window (headless tests)."""



class TestPotentialFlowGUI:
    """Tests for PotentialFlowGUI class (non-visual)."""
    
    def test_import(self):
        """Test that GUI can be imported."""
        from zefir.gui.potential import PotentialFlowGUI
        assert PotentialFlowGUI is not None
    
    def test_main_function(self):
        """Test that main function exists."""
        from zefir.gui.potential import main
        assert callable(main)
    
    def test_gui_creation(self):
        """Test GUI creation (requires Qt)."""
        from PySide6.QtWidgets import QApplication
        from zefir.gui.potential import PotentialFlowGUI
        
        app = QApplication.instance() or QApplication([])
        gui = PotentialFlowGUI()
        
        assert gui is not None
        gui.close()


class TestVisualizationModes:
    """Tests for visualization mode switching."""
    
    def test_visualization_modes_exist(self):
        """Test that visualization modes are defined."""
        from zefir.gui.potential.visualization_panel import VisualizationPanel
        
        # Just check the class exists and can be inspected
        assert VisualizationPanel is not None
    
    def test_flow_list_manager(self):
        """Test FlowListManager class exists."""
        from zefir.gui.potential.flow_widgets import FlowListManager
        
        assert FlowListManager is not None