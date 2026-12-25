from collections.abc import Callable, Iterator
from contextlib import contextmanager


@contextmanager
def soft_assert() -> Iterator[Callable[[bool, str], None]]:
    errors: list[str] = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    try:
        yield check
    finally:
        if errors:
            raise AssertionError(
                f"Soft assert failed with {len(errors)} error(s):\n"
                + "\n".join(f"- {e}" for e in errors)
            )
