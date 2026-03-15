import os


def get_settings() -> dict:
    return {
        "odds_provider": os.getenv("ODDS_PROVIDER", "theoddsapi"),
        "odds_api_key": os.getenv("ODDS_API_KEY", ""),
        "odds_sport_key": os.getenv("ODDS_SPORT_KEY", "basketball_ncaab"),
        "preferred_book": os.getenv("PREFERRED_BOOK", "draftkings").lower(),
        "regions": os.getenv("ODDS_REGIONS", "us"),
        "markets": os.getenv("ODDS_MARKETS", "h2h,spreads,totals"),
    }
