"""
Configuration management for ZEFIR.

This module provides dataclasses and utilities for saving and loading
application configuration (flows and visualization settings) to/from JSON files.
"""

import json
from dataclasses import dataclass, asdict
from typing import List, Dict, Any, Optional
from pathlib import Path


@dataclass
class FlowConfig:
    """Configuration for a single flow instance."""
    flow_type: str  # e.g., "SingularSourceFlow", "UniformFlow", "DoubletFlow", etc.
    parameters: Dict[str, Any]  # Parameter values from flow metadata


@dataclass
class VisualizationConfig:
    """Configuration for visualization settings."""
    contour_levels: int = 20
    resolution: int = 256
    show_streamlines: bool = False
    show_contours: bool = True
    show_velocity_vectors: bool = False


@dataclass
class Configuration:
    """Complete application configuration."""
    flows: List[FlowConfig]
    visualization: VisualizationConfig
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Configuration':
        """Create Configuration from dictionary."""
        flows = [FlowConfig(**f) for f in data.get('flows', [])]
        vis_data = data.get('visualization', {})
        visualization = VisualizationConfig(**vis_data)
        return cls(flows=flows, visualization=visualization)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert Configuration to dictionary."""
        return {
            'flows': [asdict(f) for f in self.flows],
            'visualization': asdict(self.visualization)
        }
    
    def save(self, path: Path) -> None:
        """Save configuration to JSON file."""
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(self.to_dict(), f, indent=2)
    
    @classmethod
    def load(cls, path: Path) -> 'Configuration':
        """Load configuration from JSON file."""
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return cls.from_dict(data)