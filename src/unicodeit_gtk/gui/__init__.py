# ruff: file-ignore[non-empty-init-module]

from .app import UnicodeItApp
from .styling import apply_styling


apply_styling()


__all__ = ['UnicodeItApp']
