"""Route normalized style inputs and validate a recorded style direction."""
import argparse
import json
from pathlib import Path
import sys

INDEX = Path(__file__).resolve().parents[1] / "assets" / "styles.json"
SCOPES = ("audit", "polish", "build", "replace")
IDENTITIES = ("open", "specified", "locked")
BRIEF_FIELDS = (
    "primaryFamily", "secondaryFamily", "domainFit", "polarityAndTokens",
    "typographyAndScript", "surfacesAndMotion", "guardrails",
)


def catalog():
    return json.loads(INDEX.read_text(encoding="utf-8"))


def route(scope, domain="general", identity="open", family=None, feel=None, pick=False,
          density=None, palette=None, surface=None):
    """Route after interpreting the product and its constraints. The UI copy lives in styles.md."""
    styles = catalog()
    families = styles["families"]
    if scope not in SCOPES or identity not in IDENTITIES or domain not in styles["domains"]:
        raise ValueError("Unknown scope, identity or domain")
    if family is not None and family not in families:
        raise ValueError("Unknown style family")
    if feel is not None and feel not in styles["feels"]:
        raise ValueError("Unknown feeling")

    if scope in ("audit", "polish") or identity == "locked":
        return {"mode": "preserve", "family": None}
    if family is None and identity == "specified":
        return {"mode": "specified", "family": None}
    if family is None and not pick and not any((feel, density, palette, surface)):
        return {"mode": "ask", "family": None}

    default = styles["domains"][domain]
    if family is None and feel is not None:
        matches = styles["feels"][feel]
        family = matches.get(domain, matches["default"])
    chosen = family or default
    return {"mode": "selected", "family": chosen, "name": families[chosen],
            "density": density, "palette": palette, "surface": surface}


def validate_brief(brief):
    if not isinstance(brief, dict) or brief.keys() != set(BRIEF_FIELDS):
        raise ValueError("Style direction requires " + ", ".join(BRIEF_FIELDS))
    families = catalog()["families"]
    primary = brief["primaryFamily"]
    secondary = brief["secondaryFamily"]
    if not isinstance(primary, str) or primary not in families:
        raise ValueError("Unknown primary style family")
    if secondary is not None and (
        not isinstance(secondary, str) or secondary not in families or secondary == primary
    ):
        raise ValueError("Secondary style must be null or one distinct known family")
    for key in BRIEF_FIELDS[2:-1]:
        if not isinstance(brief[key], str) or not brief[key].strip():
            raise ValueError("Empty style direction field " + key)
    guardrails = brief["guardrails"]
    if (not isinstance(guardrails, list) or len(guardrails) != 3
            or any(not isinstance(item, str) or not item.strip() for item in guardrails)
            or len({item.strip().casefold() for item in guardrails}) != 3):
        raise ValueError("Write three distinct, observable guardrails for the selected style")


def main():
    index = catalog()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", required=True, choices=SCOPES)
    parser.add_argument("--domain", choices=index["domains"], default="general")
    parser.add_argument("--identity", choices=IDENTITIES, default="open")
    parser.add_argument("--family", choices=index["families"])
    parser.add_argument("--feel", choices=index["feels"])
    parser.add_argument("--pick", action="store_true")
    parser.add_argument("--density", choices=("airy", "balanced", "compact"))
    parser.add_argument("--palette", choices=("paper", "mono", "tinted", "dark", "dual"))
    parser.add_argument("--surface", choices=("flat", "layered", "spring"))
    print(json.dumps(route(**vars(parser.parse_args())), indent=2))


if __name__ == "__main__":
    sys.exit(main())
