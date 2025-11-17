from __future__ import annotations

import warnings


def deprecated(new: str, old: str | None = None):
    """
    Warn a user once that a function has been deprecated
    If old is not specified, func.__name__ is used as the old name
    """

    def outer(func):
        """TODO: Implement this function"""
        def wrapper(*args, **kwargs):
            old_name = old if old is not None else func.__name__
            warnings.warn(
                f"'{old_name}' is deprecated, use '{new}' instead",
                category=DeprecationWarning,
                stacklevel=2
            )
            return func(*args, **kwargs)
        return wrapper

    return outer
