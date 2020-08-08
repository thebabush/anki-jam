from typing import Any, Type, TypeVar, cast, get_origin

T = TypeVar('T')


def cast_assert(variable: Any, typ: Type[T]) -> T:
    # NOTE: Anki uses python in release mode, so asserts are disabled
    check_type = get_origin(typ) or typ

    if not isinstance(variable, check_type):
        raise TypeError(f'Expected {typ}, got {type(variable)}')
    return cast(T, variable)
