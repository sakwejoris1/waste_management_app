"""
Screens Package
Contains all screen modules for the Waste Management App
"""

from .dashboard import DashboardScreen
from .education import EducationScreen
from .incentive import IncentiveScreen
from .map import MapScreen
from .report import ReportScreen

__all__ = [
    'DashboardScreen',
    'EducationScreen',
    'IncentiveScreen',
    'MapScreen',
    'ReportScreen'
]