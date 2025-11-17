from __future__ import annotations

from typing import TYPE_CHECKING, TypeVar

from claripy.ast import Base
from claripy.errors import ClaripyReplacementError

if TYPE_CHECKING:
    from collections.abc import Callable

T = TypeVar("T", bound="Base")


def replace_dict(
    expr: Base,
    replacements: dict[int, Base],
    variable_set: set[str] | None = None,
    leaf_operation: Callable[[Base], Base] = lambda x: x,
) -> Base:
    """
    Returns this AST with subexpressions replaced by those that can be found in `replacements`
    dict.

    :param variable_set:        For optimization, ast's without these variables are not checked
                                    for replacing.
    :param replacements:        A dictionary of hashes to their replacements.
    :param leaf_operation:      An operation that should be applied to the leaf nodes.
    :returns:                   An AST with all instances of ast's in replacements.
    """
    if variable_set is None:
        variable_set = set()

    arg_queue = [iter([expr])]
    rep_queue = []
    ast_queue = []

    while arg_queue:
        pass

    assert len(arg_queue) == 0, "arg_queue is not empty"
    assert len(ast_queue) == 0, "ast_queue is not empty"
    assert len(rep_queue) == 1, ("rep_queue has unexpected length", len(rep_queue))

    return rep_queue.pop()


def _check_replaceability(old: T, new: T) -> None:
    if not isinstance(old, Base) or not isinstance(new, Base):
        raise ClaripyReplacementError("replacements must be AST nodes")
    if type(old) is not type(new):
        raise ClaripyReplacementError(f"cannot replace type {type(old)} ast with type {type(new)} ast")


def replace(expr: Base, old: T, new: T) -> Base:
    """
    Returns this AST but with the AST 'old' replaced with AST 'new' in its subexpressions.
    """
    _check_replaceability(old, new)
    replacements: dict[int, Base] = {old.hash(): new}
    return replace_dict(expr, replacements, variable_set=old.variables)
