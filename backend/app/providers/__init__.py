from .theoddsapi import TheOddsAPIProvider


def get_provider(name: str, settings: dict):
    name = (name or "theoddsapi").lower()
    if name == "theoddsapi":
        return TheOddsAPIProvider(settings)
    raise ValueError(f"Unsupported provider: {name}")
