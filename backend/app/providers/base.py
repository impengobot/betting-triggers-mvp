from typing import List, Dict


class OddsProvider:
    name = "base"

    def fetch_events(self) -> List[Dict]:
        raise NotImplementedError
