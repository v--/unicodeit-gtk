__lazy_modules__ = [
    'unicodeit_gtk.gui'
    'unicodeit_gtk.one_shot_entry_point'
    'unicodeit_gtk.server_entry_point',
    'unicodeit_gtk.virtual_input',
]

from .gui import UnicodeItApp
from .one_shot_entry_point import one_shot_entry_point
from .server_entry_point import server_entry_point
from .virtual_input import type_virtually
