"""Pytest configuration for news tracker."""

import sys
from pathlib import Path

# Add src and tracker-core/src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
sys.path.insert(0, str(Path(__file__).parent.parent / "src" / "tracker-core" / "src"))
