"""Small sample module for testing Muse on GitHub."""


def greet(name: str) -> str:
    """Return a Hebrew greeting for the given name."""
    clean_name = name.strip() or "חבר"
    return f"שלום, {clean_name}!"


# TODO(muse-test): add a farewell(name) function and a unit test for it.
