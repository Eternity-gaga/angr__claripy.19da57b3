from __future__ import annotations

import logging
from itertools import chain
from typing import TypeVar, cast
from weakref import WeakValueDictionary

import claripy
from claripy.ast import Base
from claripy.errors import BackendError

log = logging.getLogger(__name__)

T = TypeVar("T", bound=Base)

simplification_cache: WeakValueDictionary[int, Base] = WeakValueDictionary()


def simplify(expr: T) -> T:
    """
    Simplify an expression.
    """
    """TODO: Implement this function"""
    # Check if the expression is already in the cache
    cached = simplification_cache.get(id(expr), None)
    if cached is not None:
        return cast(T, cached)
    
    try:
        # Attempt to simplify the expression
        simplified = expr.simplify()
        # Store the simplified expression in the cache
        simplification_cache[id(expr)] = simplified
        return cast(T, simplified)
    except (BackendError, AttributeError):
        # If simplification fails or expr doesn't have simplify(), return original
        return expr
