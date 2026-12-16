"""Find the canonical release selected by GitHub, including a promoted historical tag."""
import json
import os
import re
from urllib.error import HTTPError
from urllib.request import urlopen

from routing_rules.core.sources import source_request


def latest(repo, allow_empty=False):
    url = "https://api.github.com/repos/" + repo
    try:
        with urlopen(source_request(url + "/releases/latest"), timeout=30) as response:
            item = json.load(response)
    except HTTPError as error:
        if error.code != 404 or not allow_empty:
            raise
        # An inaccessible repository also returns 404; only permit first-run
        # mode once the repository itself is known to be readable.
        with urlopen(source_request(url), timeout=30) as response:
            if json.load(response)["full_name"].lower() != repo.lower():
                raise ValueError("Unexpected repository identity")
        return ""
    tag = item["tag_name"]
    if item["draft"] or item["prerelease"] or not re.fullmatch(r"rules-[0-9]{12}-[0-9a-f]{12}", tag):
        raise ValueError("Unrecognized canonical release")
    return tag


if __name__ == "__main__":
    print(latest(os.environ["GITHUB_REPOSITORY"], allow_empty=True))
