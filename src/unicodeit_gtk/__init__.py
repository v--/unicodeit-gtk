__lazy_modules__ = [
    'unicodeit_gtk.gui',
    'unicodeit_gtk.client',
    'unicodeit_gtk.server',
]

from .client import client_cli
from .gui import UnicodeItApp
from .server import server_cli

__all__ = ['UnicodeItApp', 'client_cli', 'server_cli']
