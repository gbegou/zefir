"""
Generic widgets for managing potential flows using metadata.
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QDoubleSpinBox, QPushButton, QComboBox,
    QScrollArea, QListWidget, QListWidgetItem,
    QFormLayout, QGroupBox, QCheckBox, QFrame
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
        from zefir.logging import debug, error
        debug(f"*** PARAMETER CHANGED: _on_parameter_changed called with value={value}")
        # Update the stored flow instance with new parameters
        new_flow = self.get_flow()
        debug(f"*** PARAMETER CHANGED: Created new flow instance: {new_flow.__class__.__name__}")
        debug(f"*** PARAMETER CHANGED: New flow parameters: {self._get_current_parameters()}")
        # Find the parent FlowListManager by searching up the widget tree
        parent = self.parent()
        flow_manager = None
        search_depth = 0
        while parent is not None:
            debug(f"*** PARAMETER CHANGED: Checking parent at depth {search_depth}: {type(parent).__name__}")
            if isinstance(parent, FlowListManager):
                flow_manager = parent
                debug(f"*** PARAMETER CHANGED: Found FlowListManager at depth {search_depth}")
                break
            parent = parent.parent()
            search_depth += 1
        
        if flow_manager:
            debug(f"*** PARAMETER CHANGED: Updating flow instance in manager")
            flow_manager.update_flow_instance(self._flow, new_flow)
        else:
            error(f"*** PARAMETER CHANGED: FlowListManager NOT found in parent chain after {search_depth} levels!")
        self.parameters_changed.emit()
        debug(f"*** PARAMETER CHANGED: Signal emitted")
        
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
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        # Header
        header = QLabel("Flows")
        header.setStyleSheet("font-weight: bold; font-size: 12px;")
        layout.addWidget(header)
        
        # Flow list
        self.flow_list = QListWidget()
        self.flow_list.itemSelectionChanged.connect(self._on_selection_changed)
        self.flow_list.setSelectionMode(QListWidget.SingleSelection)
        layout.addWidget(self.flow_list)
        
        # Add flow button
        add_layout = QHBoxLayout()
        self.flow_combo = QComboBox()
        self.flow_combo.addItems(self.FLOW_TYPES.keys())
        self.flow_combo.setMinimumHeight(28)
        add_layout.addWidget(self.flow_combo)
        
        self.add_button = QPushButton("Add")
        self.add_button.clicked.connect(lambda: self._add_flow())
        self.add_button.setMinimumHeight(28)
        self.add_button.setMinimumWidth(60)
        add_layout.addWidget(self.add_button)
        layout.addLayout(add_layout)
        
        # Remove flow button
        self.remove_button = QPushButton("Remove")
        self.remove_button.clicked.connect(self._remove_flow)
        self.remove_button.setMinimumHeight(28)
        self.remove_button.setEnabled(False)
        self.remove_button.setStyleSheet("QPushButton { background-color: #e74c3c; color: white; }")
        layout.addWidget(self.remove_button)
        
        # Separator
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setFrameShadow(QFrame.Sunken)
        layout.addWidget(separator)
        
        # Parameter editor area (shows only selected flow)
        editor_header = QLabel("Parameters")
        editor_header.setStyleSheet("font-weight: bold; font-size: 12px;")
        layout.addWidget(editor_header)
        
        self.editor_scroll = QScrollArea()
        self.editor_scroll.setWidgetResizable(True)
        self.editor_scroll.setMinimumHeight(150)
        self.editor_scroll.setMaximumHeight(250)
        self.editor_scroll.setFrameShape(QScrollArea.NoFrame)
        
        self.editor_widget = QWidget()
        self.editor_layout = QVBoxLayout(self.editor_widget)
        self.editor_layout.setAlignment(Qt.AlignTop)
        self.editor_layout.setContentsMargins(0, 0, 0, 0)
        
        # Add placeholder message
        self.placeholder_label = QLabel("Select a flow to edit its parameters")
        self.placeholder_label.setAlignment(Qt.AlignCenter)
        self.placeholder_label.setStyleSheet("color: gray; font-style: italic;")
        self.editor_layout.addWidget(self.placeholder_label)
        
        self.editor_scroll.setWidget(self.editor_widget)
        layout.addWidget(self.editor_scroll)
        
    def _add_flow(self, flow_instance=None):
        """Add a new flow of selected type."""
        from zefir.logging import debug, error
        debug(f"*** ADD FLOW: _add_flow called with flow_instance={flow_instance}")
        if flow_instance is None:
            flow_type_name = self.flow_combo.currentText()
            flow_class = self.FLOW_TYPES.get(flow_type_name)
            debug(f"*** ADD FLOW: Selected flow type: {flow_type_name}, class: {flow_class}")
            
            if flow_class is None:
                error(f"*** ADD FLOW: Unknown flow type: {flow_type_name}")
                return
            
            # Create with default parameters based on flow type
            try:
                debug(f"*** ADD FLOW: Creating flow instance of type {flow_class.__name__}")
                if flow_class == UniformFlow:
                    flow_instance = flow_class((1.0, 0.0))
                    debug(f"*** ADD FLOW: Created UniformFlow with velocity=(1.0, 0.0)")
                elif flow_class == SourceFlow:
                    flow_instance = flow_class(1.0, (-0.3, 0.0))
                    debug(f"*** ADD FLOW: Created SourceFlow with rate=1.0, center=(-0.3, 0.0)")
                elif flow_class == DoubletFlow:
                    flow_instance = flow_class(1.0, (0.0, 0.0))
                    debug(f"*** ADD FLOW: Created DoubletFlow with intensity=1.0, center=(0.0, 0.0)")
                elif flow_class == SingularVortexFlow:
                    flow_instance = flow_class(1.0, (0.0, 0.0))
                    debug(f"*** ADD FLOW: Created SingularVortexFlow with intensity=1.0, center=(0.0, 0.0)")
                elif flow_class == PowerFlow:
                    flow_instance = flow_class(1.0, 1.0)
                    debug(f"*** ADD FLOW: Created PowerFlow with alpha=1.0, beta=1.0")
                else:
                    # Fallback: try to create with no arguments
                    flow_instance = flow_class()
                    debug(f"*** ADD FLOW: Created flow with fallback constructor")
            except Exception as e:
                error(f"*** ADD FLOW: Failed to create flow instance: {e}")
                import traceback
                traceback.print_exc()
                return  # Don't add the flow if creation failed
        
        # Double-check flow_instance is valid
        if flow_instance is None:
            error(f"*** ADD FLOW: flow_instance is None after creation attempt")
            return
        
        debug(f"*** ADD FLOW: Creating widget for flow: {flow_instance.__class__.__name__}")
        # Create widget
        flow_widget = GenericFlowWidget(flow_instance)
        flow_widget.parameters_changed.connect(self.flow_changed.emit)
        
        # Add to list
        item = QListWidgetItem(flow_instance.metadata.name)
        item.setData(Qt.UserRole, len(self._flows))
        self.flow_list.addItem(item)
        debug(f"*** ADD FLOW: Added list item: {flow_instance.metadata.name}")
        
        # Store flow and widget (but don't add to layout yet - will be added on selection)
        self._flows.append((flow_instance, flow_widget))
        debug(f"*** ADD FLOW: Stored flow at index {len(self._flows) - 1}, total flows: {len(self._flows)}")
        
        # Automatically select the newly added flow (this triggers _on_selection_changed which adds widget)
        self.flow_list.setCurrentRow(len(self._flows) - 1)
        debug(f"*** ADD FLOW: Auto-selected newly added flow at row {len(self._flows) - 1}")
        
        # Emit signal
        debug(f"*** ADD FLOW: Emitting flow_changed signal")
        self.flow_changed.emit()
        
    def _remove_flow(self):
        """Remove the selected flow."""
        from zefir.logging import debug
        selected = self.flow_list.currentRow()
        debug(f"*** REMOVE FLOW: _remove_flow called, selected={selected}")
        if selected < 0:
            debug(f"*** REMOVE FLOW: No selection, returning")
            return
            
        # Remove widget
        flow_to_remove, widget = self._flows.pop(selected)
        debug(f"*** REMOVE FLOW: Removed flow {flow_to_remove.__class__.__name__} at index {selected}")
        widget.deleteLater()
        
        # Remove item
        item = self.flow_list.takeItem(selected)
        del item
        
        # Update indices in remaining items
        for i in range(self.flow_list.count()):
            item = self.flow_list.item(i)
            item.setData(Qt.UserRole, i)
        debug(f"*** REMOVE FLOW: Updated indices for {self.flow_list.count()} remaining items")
            
        # Clear editor and update remove button
        self._clear_editor()
        self.remove_button.setEnabled(False)
        debug(f"*** REMOVE FLOW: Cleared editor and disabled remove button")
        
        # Emit signal
        debug(f"*** REMOVE FLOW: Emitting flow_changed signal")
        self.flow_changed.emit()
        
    def _on_selection_changed(self):
        """Handle selection change in flow list."""
        from zefir.logging import debug
        selected = self.flow_list.currentRow()
        debug(f"*** SELECTION: Selection changed to row {selected}")
        
        # Update remove button state
        self.remove_button.setEnabled(selected >= 0)
        debug(f"*** SELECTION: Remove button enabled={selected >= 0}")
        
        if selected < 0:
            # No selection - show placeholder
            debug(f"*** SELECTION: No selection, showing placeholder")
            self._clear_editor()
            return
            
        # Get selected flow and widget
        if selected >= len(self._flows):
            debug(f"*** SELECTION: Selected index {selected} >= flows count {len(self._flows)}")
            return
            
        flow_instance, flow_widget = self._flows[selected]
        debug(f"*** SELECTION: Selected flow: {flow_instance.__class__.__name__}")
        debug(f"*** SELECTION: Flow widget: {flow_widget}")
        
        # Clear current editor and show selected flow's parameters
        self._clear_editor()
        debug(f"*** SELECTION: Adding flow widget to editor layout")
        self.editor_layout.addWidget(flow_widget)
    
    def _clear_editor(self):
        """Clear the editor area and show placeholder."""
        from zefir.logging import debug
        debug(f"*** CLEAR EDITOR: Clearing editor area")
        debug(f"*** CLEAR EDITOR: Current layout count: {self.editor_layout.count()}")
        # Remove all widgets from editor layout
        while self.editor_layout.count():
            child = self.editor_layout.takeAt(0)
            if child.widget():
                debug(f"*** CLEAR EDITOR: Removing widget: {type(child.widget()).__name__}")
                child.widget().setParent(None)  # Remove parent so it can be added elsewhere
                # Don't delete the flow widgets, just detach them
                # They'll be shown again when selected
            elif child.layout():
                debug(f"*** CLEAR EDITOR: Removing nested layout")
        
        # Show placeholder
        debug(f"*** CLEAR EDITOR: Adding placeholder label")
        self.editor_layout.addWidget(self.placeholder_label)
    
    def update_flow_instance(self, old_flow, new_flow):
        """Update a flow instance with a new one (when parameters change)."""
        from zefir.logging import debug, error
        debug(f"*** UPDATE FLOW: update_flow_instance called")
        debug(f"*** UPDATE FLOW: old_flow={old_flow} (id={id(old_flow)})")
        debug(f"*** UPDATE FLOW: new_flow={new_flow} (id={id(new_flow)})")
        debug(f"*** UPDATE FLOW: Current flows in manager: {len(self._flows)}")
        for i, (flow, widget) in enumerate(self._flows):
            debug(f"*** UPDATE FLOW: Checking flow {i}: flow is old_flow = {flow is old_flow}")
            debug(f"*** UPDATE FLOW:   flow id={id(flow)}, old_flow id={id(old_flow)}")
            if flow is old_flow:
                debug(f"*** UPDATE FLOW: Found matching flow at index {i}, updating")
                self._flows[i] = (new_flow, widget)
                # Also update the widget's _flow reference
                widget._flow = new_flow
                debug(f"*** UPDATE FLOW: Updated flow {i}: {old_flow.__class__.__name__} -> {new_flow.__class__.__name__}")
                debug(f"*** UPDATE FLOW: Widget _flow updated to: {widget._flow} (id={id(widget._flow)})")
                return
        error(f"*** UPDATE FLOW: Flow instance NOT found in flow list!")
        error(f"*** UPDATE FLOW: Looking for: {old_flow} (id={id(old_flow)})")
        for i, (flow, widget) in enumerate(self._flows):
            error(f"*** UPDATE FLOW:   Flow {i}: {flow} (id={id(flow)})")
    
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