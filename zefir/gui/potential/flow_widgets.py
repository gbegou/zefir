"""
Generic widgets for managing potential flows using metadata.
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QDoubleSpinBox, QPushButton, QComboBox,
    QScrollArea, QListWidget, QListWidgetItem,
    QFormLayout, QGroupBox, QCheckBox, QFrame,
    QSlider, QSizePolicy, QLineEdit
)
from PySide6.QtCore import Signal, Qt
from zefir.potential.complex.base import ComplexPotential
from zefir.typing import ParamType


def _get_param_type_str(param_type) -> str:
    """Convert parameter type to string, handling both enum and string values."""
    if isinstance(param_type, ParamType):
        return param_type.value
    return str(param_type)
from zefir.potential.complex.uniform import UniformFlow
from zefir.potential.complex.source import SingularSourceFlow
from zefir.potential.complex.doublet import DoubletFlow
from zefir.potential.complex.vortex import SingularVortexFlow
from zefir.potential.complex.power import PowerFlow
from zefir.logging import debug, error


class ParameterSlider(QWidget):
    """Slider widget with editable min/max values displayed as text boxes.
    
    This widget combines a QSlider with QLineEdit inputs for min/max values.
    Layout: [min textbox] --- [slider] --- [max textbox]
    """
    
    value_changed = Signal(float)
    
    def __init__(self, min_val=0.0, max_val=10.0, default=5.0, parent=None):
        super().__init__(parent)
        self._min_val = min_val
        self._max_val = max_val
        self._current_value = default
        debug(f"*** PARAMETER SLIDER INIT: Creating slider for range [{min_val}, {max_val}] with default {default}")
        self._setup_ui(min_val, max_val, default)
        
    def _setup_ui(self, min_val, max_val, default):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)
        
        # Min value textbox
        self.min_input = QLineEdit()
        self.min_input.setFixedWidth(50)
        self.min_input.setText(f"{min_val:.2f}")
        self.min_input.editingFinished.connect(self._on_min_changed)
        debug(f"*** PARAMETER SLIDER INIT: Min input created with value {min_val}")
        layout.addWidget(self.min_input)
        
        # Slider
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, 1000)  # High resolution for precision
        initial_ratio = (default - min_val) / (max_val - min_val) if (max_val - min_val) != 0 else 0.5
        initial_value = int(initial_ratio * 1000)
        self.slider.setValue(initial_value)
        self.slider.sliderMoved.connect(self._on_slider_moved)
        self.slider.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        debug(f"*** PARAMETER SLIDER INIT: Slider created with initial value {initial_value} (ratio={initial_ratio:.3f})")
        layout.addWidget(self.slider)
        
        # Max value textbox
        self.max_input = QLineEdit()
        self.max_input.setFixedWidth(50)
        self.max_input.setText(f"{max_val:.2f}")
        self.max_input.editingFinished.connect(self._on_max_changed)
        debug(f"*** PARAMETER SLIDER INIT: Max input created with value {max_val}")
        layout.addWidget(self.max_input)
        
        debug(f"*** PARAMETER SLIDER INIT: Slider fully initialized with _current_value={self._current_value}")
        
        # DEBUG: Force print to stdout
        import sys
        print(f"!!! DEBUG PARAMETER SLIDER: Created textbox-slider-textbox for range [{min_val}, {max_val}] default={default}", file=sys.stderr, flush=True)
        
    def _on_min_changed(self):
        """Handle min value change from textbox."""
        try:
            new_min = float(self.min_input.text())
            debug(f"*** PARAMETER SLIDER: Min changed from {self._min_val} to {new_min}")
            self._min_val = new_min
            # Rescale slider if valid range
            if self._max_val > self._min_val:
                ratio = (self._current_value - self._min_val) / (self._max_val - self._min_val)
                new_slider_value = int(ratio * 1000)
                debug(f"*** PARAMETER SLIDER: Rescaling slider to {new_slider_value} (ratio={ratio:.3f})")
                self.slider.setValue(new_slider_value)
            self.value_changed.emit(self._current_value)
            debug(f"*** PARAMETER SLIDER: Emitted value_changed signal with {self._current_value}")
        except ValueError:
            debug(f"*** PARAMETER SLIDER: Invalid min value '{self.min_input.text()}', reverting to {self._min_val}")
            self.min_input.setText(f"{self._min_val:.2f}")
        
    def _on_max_changed(self):
        """Handle max value change from textbox."""
        try:
            new_max = float(self.max_input.text())
            debug(f"*** PARAMETER SLIDER: Max changed from {self._max_val} to {new_max}")
            self._max_val = new_max
            # Rescale slider if valid range
            if self._max_val > self._min_val:
                ratio = (self._current_value - self._min_val) / (self._max_val - self._min_val)
                new_slider_value = int(ratio * 1000)
                debug(f"*** PARAMETER SLIDER: Rescaling slider to {new_slider_value} (ratio={ratio:.3f})")
                self.slider.setValue(new_slider_value)
            self.value_changed.emit(self._current_value)
            debug(f"*** PARAMETER SLIDER: Emitted value_changed signal with {self._current_value}")
        except ValueError:
            debug(f"*** PARAMETER SLIDER: Invalid max value '{self.max_input.text()}', reverting to {self._max_val}")
            self.max_input.setText(f"{self._max_val:.2f}")
        
    def _on_slider_moved(self, value):
        """Handle slider movement."""
        debug(f"*** PARAMETER SLIDER: Slider moved to {value}")
        if self._max_val > self._min_val:
            self._current_value = self._min_val + (self._max_val - self._min_val) * value / 1000
            debug(f"*** PARAMETER SLIDER: Calculated new value {self._current_value} from range [{self._min_val}, {self._max_val}]")
            self.value_changed.emit(self._current_value)
            debug(f"*** PARAMETER SLIDER: Emitted value_changed signal with {self._current_value}")
            
    def setValue(self, value):
        """Set the current value."""
        self._current_value = value
        if self._max_val > self._min_val:
            ratio = (value - self._min_val) / (self._max_val - self._min_val)
            self.slider.setValue(int(ratio * 1000))
        self.value_changed.emit(value)
        
    def value(self):
        """Get the current value."""
        return self._current_value
        
    def setRange(self, min_val, max_val):
        """Set the range (updates min/max inputs)."""
        self.min_input.setText(f"{min_val:.2f}")
        self.max_input.setText(f"{max_val:.2f}")
        self._min_val = min_val
        self._max_val = max_val


class GenericFlowWidget(QWidget):
    """Generic widget that creates parameter inputs based on flow metadata."""
    
    parameters_changed = Signal()
    
    def __init__(self, flow: ComplexPotential, parent=None):
        super().__init__(parent)
        self._flow = flow
        self._setup_ui()
        
    def _setup_ui(self):
        from zefir.logging import debug
        debug(f"*** GENERIC FLOW WIDGET: Setting up UI for flow {self._flow.__class__.__name__}")
        layout = QFormLayout(self)
        metadata = self._flow.metadata
        
        for param_name, param_info in metadata.parameters.items():
            type_str = _get_param_type_str(param_info["type"])
            if type_str == "float":
                debug(f"*** GENERIC FLOW WIDGET: Creating controls for parameter '{param_name}'")
                # Create spinbox
                spin = QDoubleSpinBox()
                spin.setRange(param_info["min"], param_info["max"])
                spin.setSingleStep(0.1)
                spin.setValue(param_info["default"])
                spin.setDecimals(2)
                spin.valueChanged.connect(self._on_parameter_changed)
                spin.setObjectName(f"spin_{param_name}")
                
                # Create slider with editable min/max
                slider = ParameterSlider(
                    param_info["min"],
                    param_info["max"],
                    param_info["default"]
                )
                # Fixed: Use value_changed instead of valueChanged
                slider.value_changed.connect(lambda v, s=spin: s.setValue(v))
                slider.setObjectName(f"slider_{param_name}")
                
                # Create a container layout for spinbox + slider
                container = QWidget()
                container_layout = QVBoxLayout(container)
                container_layout.setContentsMargins(0, 0, 0, 0)
                container_layout.setSpacing(2)
                container_layout.addWidget(spin)
                container_layout.addWidget(slider)
                
                layout.addRow(param_name.capitalize(), container)
                debug(f"*** GENERIC FLOW WIDGET: Created controls for '{param_name}'")
                
            type_str = _get_param_type_str(param_info["type"])
            if type_str == "vector2":
                debug(f"*** GENERIC FLOW WIDGET: Creating controls for vector2 parameter '{param_name}'")
                # Create container for X controls
                x_container = QWidget()
                x_layout = QVBoxLayout(x_container)
                x_layout.setContentsMargins(0, 0, 0, 0)
                x_layout.setSpacing(2)
                
                # X spinbox
                x_spin = QDoubleSpinBox()
                x_spin.setRange(param_info["min"], param_info["max"])
                x_spin.setSingleStep(0.1)
                x_spin.setValue(param_info["default"][0])
                x_spin.setDecimals(2)
                x_spin.setObjectName(f"spin_{param_name}_x")
                x_spin.valueChanged.connect(self._on_parameter_changed)
                x_layout.addWidget(x_spin)
                
                # X slider
                x_slider = ParameterSlider(
                    param_info["min"],
                    param_info["max"],
                    param_info["default"][0]
                )
                x_slider.value_changed.connect(lambda v, s=x_spin: s.setValue(v))
                x_slider.setObjectName(f"slider_{param_name}_x")
                x_layout.addWidget(x_slider)
                
                # Create container for Y controls
                y_container = QWidget()
                y_layout = QVBoxLayout(y_container)
                y_layout.setContentsMargins(0, 0, 0, 0)
                y_layout.setSpacing(2)
                
                # Y spinbox
                y_spin = QDoubleSpinBox()
                y_spin.setRange(param_info["min"], param_info["max"])
                y_spin.setSingleStep(0.1)
                y_spin.setValue(param_info["default"][1])
                y_spin.setDecimals(2)
                y_spin.setObjectName(f"spin_{param_name}_y")
                y_spin.valueChanged.connect(self._on_parameter_changed)
                y_layout.addWidget(y_spin)
                
                # Y slider
                y_slider = ParameterSlider(
                    param_info["min"],
                    param_info["max"],
                    param_info["default"][1]
                )
                y_slider.value_changed.connect(lambda v, s=y_spin: s.setValue(v))
                y_slider.setObjectName(f"slider_{param_name}_y")
                y_layout.addWidget(y_slider)
                
                # Use labels if provided, otherwise default
                labels = param_info.get("labels", ["X", "Y"])
                layout.addRow(labels[0], x_container)
                layout.addRow(labels[1], y_container)
                debug(f"*** GENERIC FLOW WIDGET: Created controls for '{param_name}'")
        
        debug(f"*** GENERIC FLOW WIDGET: UI setup complete")
    
    def _on_parameter_changed(self, value):
        """Handle parameter change and emit signal."""
        from zefir.logging import debug, error
        sender = self.sender()
        param_name = sender.objectName().replace("spin_", "") if sender else "unknown"
        debug(f"*** PARAMETER CHANGED: _on_parameter_changed called for '{param_name}' with value={value}")
        debug(f"*** PARAMETER CHANGED: Widget objectName={self.objectName()}")
        # Update the stored flow instance with new parameters
        debug(f"*** PARAMETER CHANGED: Getting new flow instance")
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
        debug(f"*** PARAMETER CHANGED: Emitting parameters_changed signal")
        self.parameters_changed.emit()
        debug(f"*** PARAMETER CHANGED: Signal emitted")
        
    def get_flow(self) -> ComplexPotential:
        """Get the flow with current parameter values."""
        from zefir.logging import debug
        debug(f"*** GET FLOW: Creating new flow instance with current parameters")
        params = self._get_current_parameters()
        debug(f"*** GET FLOW: Parameters: {params}")
        # Create new flow instance with updated parameters
        flow = self._create_flow_from_params(params)
        debug(f"*** GET FLOW: Created flow {flow.__class__.__name__}")
        return flow
    
    def _get_current_parameters(self) -> dict:
        """Get current parameter values from widgets."""
        params = {}
        metadata = self._flow.metadata
        
        for param_name, param_info in metadata.parameters.items():
            type_str = _get_param_type_str(param_info["type"])
            if type_str == "float":
                spin = self.findChild(QDoubleSpinBox, f"spin_{param_name}")
                if spin:
                    params[param_name] = spin.value()
                    
            if type_str == "vector2":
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
        elif flow_class == SingularSourceFlow:
            return SingularSourceFlow(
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
            if _get_param_type_str(param_info["type"]) == "vector2":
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
        "Source/Sink": SingularSourceFlow,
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
                elif flow_class == SingularSourceFlow:
                    flow_instance = flow_class(1.0, (-0.3, 0.0))
                    debug(f"*** ADD FLOW: Created SingularSourceFlow with rate=1.0, center=(-0.3, 0.0)")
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
        debug(f"*** ADD FLOW: Widget created successfully, connecting signals")
        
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
    
    def get_configuration(self) -> list:
        """Get configuration for all flows."""
        from zefir.config import FlowConfig
        configs = []
        for flow, _ in self._flows:
            flow_type = flow.__class__.__name__
            parameters = flow.get_parameters()
            configs.append(FlowConfig(flow_type=flow_type, parameters=parameters))
        return configs
    
    def load_configuration(self, flow_configs: list) -> None:
        """Load flows from configuration."""
        from zefir.config import FlowConfig
        from zefir.logging import debug, error
        
        # Clear existing flows
        self._flows.clear()
        self.flow_list.clear()
        self._clear_editor()
        
        # Recreate flows from configuration
        for flow_config in flow_configs:
            flow_type = flow_config.flow_type
            parameters = flow_config.parameters
            
            # Map flow type name to class
            flow_class = self.FLOW_TYPES.get(flow_type.replace("Flow", ""))
            if flow_class is None:
                # Try direct match
                for name, cls in self.FLOW_TYPES.items():
                    if cls.__name__ == flow_type:
                        flow_class = cls
                        break
            
            if flow_class is None:
                error(f"Unknown flow type: {flow_type}")
                continue
            
            try:
                # Create flow instance with parameters
                if flow_type == "UniformFlow":
                    flow = flow_class(tuple(parameters.get("infinite_velocity", [1.0, 0.0])))
                elif flow_type == "SingularSourceFlow":
                    flow = flow_class(
                        parameters.get("flow_rate", 1.0),
                        tuple(parameters.get("center", [0.0, 0.0]))
                    )
                elif flow_type == "DoubletFlow":
                    flow = flow_class(
                        parameters.get("intensity", 1.0),
                        tuple(parameters.get("center", [0.0, 0.0]))
                    )
                elif flow_type == "SingularVortexFlow":
                    flow = flow_class(
                        parameters.get("intensity", 1.0),
                        tuple(parameters.get("center", [0.0, 0.0]))
                    )
                elif flow_type == "PowerFlow":
                    flow = flow_class(
                        alpha=parameters.get("alpha", 1.0),
                        beta=parameters.get("beta", 1.0)
                    )
                else:
                    # Generic fallback - try to instantiate with parameters
                    flow = flow_class(**parameters)
                
                # Add flow to manager
                self._add_flow(flow)
                debug(f"Loaded flow: {flow_type} with parameters {parameters}")
            except Exception as e:
                error(f"Failed to load flow {flow_type}: {e}")
    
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
            if _get_param_type_str(param_info["type"]) == "vector2":
                x_spin = self.findChild(QDoubleSpinBox, f"spin_{param_name}_x")
                y_spin = self.findChild(QDoubleSpinBox, f"spin_{param_name}_y")
                if x_spin and y_spin:
                    x_spin.setValue(x)
                    y_spin.setValue(y)
                break