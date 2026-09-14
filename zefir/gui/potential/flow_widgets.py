"""
Generic widgets for managing potential flows using metadata.
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QDoubleSpinBox, QPushButton, QComboBox,
    QScrollArea, QListWidget, QListWidgetItem,
    QFormLayout, QGroupBox, QCheckBox
)
from PySide6.QtCore import Signal, Qt

from zefir.potential.flows.base import ComplexPotential
from zefir.potential.flows.uniform import UniformFlow
from zefir.potential.flows.source import SourceFlow
from zefir.potential.flows.doublet import DoubletFlow
from zefir.potential.flows.vortex import SingularVortexFlow
from zefir.potential.flows.power import PowerFlow


class GenericFlowWidget(QWidget):
    """Generic widget that creates parameter inputs based on flow metadata."""
    
    parameters_changed = Signal()
    
    def __init__(self, flow: ComplexPotential, parent=None):
        super().__init__(parent)
        self._flow = flow
        self._setup_ui()
        
    def _setup_ui(self):
        layout = QFormLayout(self)
        metadata = self._flow.metadata
        
        for param_name, param_info in metadata.parameters.items():
            if param_info["type"] == "float":
                spin = QDoubleSpinBox()
                spin.setRange(param_info["min"], param_info["max"])
                spin.setSingleStep(0.1)
                spin.setValue(param_info["default"])
                spin.valueChanged.connect(self._on_parameter_changed)
                spin.setObjectName(f"spin_{param_name}")
                layout.addRow(param_name.capitalize(), spin)
                
            elif param_info["type"] == "vector2":
                # Create two spin boxes for x and y
                x_spin = QDoubleSpinBox()
                x_spin.setRange(param_info["min"], param_info["max"])
                x_spin.setSingleStep(0.1)
                x_spin.setValue(param_info["default"][0])
                x_spin.valueChanged.connect(self._on_parameter_changed)
                x_spin.setObjectName(f"spin_{param_name}_x")
                
                y_spin = QDoubleSpinBox()
                y_spin.setRange(param_info["min"], param_info["max"])
                y_spin.setSingleStep(0.1)
                y_spin.setValue(param_info["default"][1])
                y_spin.valueChanged.connect(self._on_parameter_changed)
                y_spin.setObjectName(f"spin_{param_name}_y")
                
                # Use labels if provided, otherwise default
                labels = param_info.get("labels", ["X", "Y"])
                layout.addRow(labels[0], x_spin)
                layout.addRow(labels[1], y_spin)
        
    def _on_parameter_changed(self, value):
        """Handle parameter change and emit signal."""
        from zefir.logging import debug
        # Update the stored flow instance with new parameters
        new_flow = self.get_flow()
        debug(f"Parameter changed: creating new flow instance {new_flow.__class__.__name__}")
        # Find the parent FlowListManager by searching up the widget tree
        parent = self.parent()
        flow_manager = None
        while parent is not None:
            if isinstance(parent, FlowListManager):
                flow_manager = parent
                break
            parent = parent.parent()
        
        if flow_manager:
            flow_manager.update_flow_instance(self._flow, new_flow)
        self.parameters_changed.emit()
        
    def get_flow(self) -> ComplexPotential:
        """Get the flow with current parameter values."""
        params = self._get_current_parameters()
        # Create new flow instance with updated parameters
        return self._create_flow_from_params(params)
    
    def _get_current_parameters(self) -> dict:
        """Get current parameter values from widgets."""
        params = {}
        metadata = self._flow.metadata
        
        for param_name, param_info in metadata.parameters.items():
            if param_info["type"] == "float":
                spin = self.findChild(QDoubleSpinBox, f"spin_{param_name}")
                if spin:
                    params[param_name] = spin.value()
                    
            elif param_info["type"] == "vector2":
                x_spin = self.findChild(QDoubleSpinBox, f"spin_{param_name}_x")
                y_spin = self.findChild(QDoubleSpinBox, f"spin_{param_name}_y")
                if x_spin and y_spin:
                    params[param_name] = [x_spin.value(), y_spin.value()]
        
        return params
    
    def _create_flow_from_params(self, params: dict) -> ComplexPotential:
        """Create a flow instance from parameters."""
        # Get the original flow class
        flow_class = self._flow.__class__
        
        # Special handling for flows with specific constructor signatures
        if flow_class == UniformFlow:
            return UniformFlow(tuple(params["infinite_velocity"]))
        elif flow_class == SourceFlow:
            return SourceFlow(
                params["flow_rate"],
                complex(*params["center"]) if isinstance(params["center"], list) else params["center"]
            )
        elif flow_class == DoubletFlow:
            return DoubletFlow(
                params["intensity"],
                complex(*params["center"]) if isinstance(params["center"], list) else params["center"]
            )
        elif flow_class == SingularVortexFlow:
            return SingularVortexFlow(
                params["intensity"],
                complex(*params["center"]) if isinstance(params["center"], list) else params["center"]
            )
        elif flow_class == PowerFlow:
            return PowerFlow(params["alpha"], params["beta"])
        
    def set_position(self, x: float, y: float):
        """Update position from mouse placement."""
        metadata = self._flow.metadata
        for param_name, param_info in metadata.parameters.items():
            if param_info["type"] == "vector2":
                x_spin = self.findChild(QDoubleSpinBox, f"spin_{param_name}_x")
                y_spin = self.findChild(QDoubleSpinBox, f"spin_{param_name}_y")
                if x_spin and y_spin:
                    x_spin.setValue(x)
                    y_spin.setValue(y)
                break


class FlowListManager(QWidget):
    """Widget for managing a list of flows with add/remove/edit capabilities."""
    
    flow_changed = Signal()  # Emitted when any flow is added, removed, or modified
    
    FLOW_TYPES = {
        "Uniform Flow": UniformFlow,
        "Source/Sink": SourceFlow,
        "Doublet": DoubletFlow,
        "Vortex": SingularVortexFlow,
        "Power Law": PowerFlow,
    }
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._flows = []  # List of (flow_instance, GenericFlowWidget)
        self._setup_ui()
        
    def _setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Flow list
        self.flow_list = QListWidget()
        self.flow_list.itemSelectionChanged.connect(self._on_selection_changed)
        layout.addWidget(self.flow_list)
        
        # Add flow button
        add_layout = QHBoxLayout()
        self.flow_combo = QComboBox()
        self.flow_combo.addItems(self.FLOW_TYPES.keys())
        add_layout.addWidget(self.flow_combo)
        
        self.add_button = QPushButton("Add")
        self.add_button.clicked.connect(lambda: self._add_flow())
        add_layout.addWidget(self.add_button)
        layout.addLayout(add_layout)
        
        # Remove flow button
        self.remove_button = QPushButton("Remove Selected")
        self.remove_button.clicked.connect(self._remove_flow)
        layout.addWidget(self.remove_button)
        
        # Parameter editor area
        self.editor_scroll = QScrollArea()
        self.editor_scroll.setWidgetResizable(True)
        self.editor_widget = QWidget()
        self.editor_layout = QVBoxLayout(self.editor_widget)
        self.editor_scroll.setWidget(self.editor_widget)
        layout.addWidget(self.editor_scroll)
        
    def _add_flow(self, flow_instance=None):
        """Add a new flow of selected type."""
        if flow_instance is None:
            flow_type_name = self.flow_combo.currentText()
            flow_class = self.FLOW_TYPES.get(flow_type_name)
            
            if flow_class is None:
                from zefir.logging import error
                error(f"Unknown flow type: {flow_type_name}")
                return
            
            # Create with default parameters based on flow type
            try:
                if flow_class == UniformFlow:
                    flow_instance = flow_class((1.0, 0.0))
                elif flow_class == SourceFlow:
                    flow_instance = flow_class(1.0, (-0.3, 0.0))
                elif flow_class == DoubletFlow:
                    flow_instance = flow_class(1.0, (0.0, 0.0))
                elif flow_class == SingularVortexFlow:
                    flow_instance = flow_class(1.0, (0.0, 0.0))
                elif flow_class == PowerFlow:
                    flow_instance = flow_class(1.0, 1.0)
                else:
                    # Fallback: try to create with no arguments
                    flow_instance = flow_class()
            except Exception as e:
                from zefir.logging import error
                error(f"Failed to create flow instance: {e}")
                import traceback
                traceback.print_exc()
                return  # Don't add the flow if creation failed
        
        # Double-check flow_instance is valid
        if flow_instance is None:
            from zefir.logging import error
            error("flow_instance is None after creation attempt")
            return
        
        # Create widget
        flow_widget = GenericFlowWidget(flow_instance)
        flow_widget.parameters_changed.connect(self.flow_changed.emit)
        
        # Add to list
        item = QListWidgetItem(flow_instance.metadata.name)
        item.setData(Qt.UserRole, len(self._flows))
        self.flow_list.addItem(item)
        
        # Add to editor area
        self.editor_layout.addWidget(flow_widget)
        self._flows.append((flow_instance, flow_widget))
        
        # Emit signal
        self.flow_changed.emit()
        
    def _remove_flow(self):
        """Remove the selected flow."""
        selected = self.flow_list.currentRow()
        if selected < 0:
            return
            
        # Remove widget
        _, widget = self._flows.pop(selected)
        self.editor_layout.removeWidget(widget)
        widget.deleteLater()
        
        # Remove item
        item = self.flow_list.takeItem(selected)
        del item
        
        # Update indices in remaining items
        for i in range(self.flow_list.count()):
            item = self.flow_list.item(i)
            item.setData(Qt.UserRole, i)
            
        # Emit signal
        self.flow_changed.emit()
        
    def _on_selection_changed(self):
        """Handle selection change in flow list."""
        # Could highlight selected flow parameters
        pass
    
    def update_flow_instance(self, old_flow, new_flow):
        """Update a flow instance with a new one (when parameters change)."""
        from zefir.logging import debug, error
        for i, (flow, widget) in enumerate(self._flows):
            if flow is old_flow:
                self._flows[i] = (new_flow, widget)
                # Also update the widget's _flow reference
                widget._flow = new_flow
                debug(f"Updated flow {i}: {old_flow.__class__.__name__} -> {new_flow.__class__.__name__}")
                return
        error(f"Flow instance not found in flow list: {old_flow}")
    
    def get_all_flows(self) -> list:
        """Get all flow instances."""
        return [flow for flow, _ in self._flows]
    
    def get_flow_widget_pair(self, index: int):
        """Get flow instance and widget at specific index."""
        if 0 <= index < len(self._flows):
            return self._flows[index]
        return None, None
    
    def set_flow_position(self, index: int, x: float, y: float):
        """Set position for a flow that supports it."""
        flow_instance, widget = self.get_flow_widget_pair(index)
        if flow_instance and widget and flow_instance.metadata.has_position:
            widget.set_position(x, y)
            self.flow_changed.emit()
    
    def set_position(self, x: float, y: float):
        """Update position from mouse placement."""
        metadata = self._flow.metadata
        for param_name, param_info in metadata.parameters.items():
            if param_info["type"] == "vector2":
                x_spin = self.findChild(QDoubleSpinBox, f"spin_{param_name}_x")
                y_spin = self.findChild(QDoubleSpinBox, f"spin_{param_name}_y")
                if x_spin and y_spin:
                    x_spin.setValue(x)
                    y_spin.setValue(y)
                break