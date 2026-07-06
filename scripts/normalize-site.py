#!/usr/bin/env python3
"""Normalize brokfrontend metadata and references for trust/compliance signals."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://scalpchaindao.com"
BRAND = "ScalpChain DAO"
SUFFIX = f" | {BRAND}"

SPAM_SUFFIX = (
    " | Your Gateway to Reliable Passive Income, "
    "High-Performance DAO Staking, and Intelligent Yield Strategies"
)
SPAM_SUFFIX_ALT = " | Unlock Passive Income with  DAO Staking & Smart Yield Farming."

PAGE_TITLES = {
    "index.htm": "ScalpChain DAO — Smart Staking, AI Yield, and Crypto Rewards",
    "about-ScalpChain/index.htm": f"About Us{SUFFIX}",
    "about-ScalpChain/contact-us/index.htm": f"Contact Us{SUFFIX}",
    "about-ScalpChain/help-center/how-to-fund-my-trading-account/index.htm": f"Help Center{SUFFIX}",
    "trading/index.htm": f"Custodian Services{SUFFIX}",
    "trading/indices/index.htm": f"Ethereum Staking{SUFFIX}",
    "trading/cryptocurrency/index.htm": f"Bitcoin Staking{SUFFIX}",
    "trading/commodities/index.htm": f"Custodian Services{SUFFIX}",
    "trading-tools/copy-trading-platform/index.htm": f"Validators{SUFFIX}",
    "terms-and-conditions/index.htm": f"Terms and Conditions{SUFFIX}",
    "signal-center/index.htm": f"Liquid Staking{SUFFIX}",
    "risk-disclosure/index.htm": f"Risk Disclosure{SUFFIX}",
    "privacy-policy/index.htm": f"Privacy Policy{SUFFIX}",
    "trading-accounts/ecn-trading-account/index.htm": f"Restaking{SUFFIX}",
    "trading-accounts/cent-trading-account/index.htm": f"Staking Data{SUFFIX}",
    "trading-accounts/standard-trading-account/index.htm": f"Protocols{SUFFIX}",
}

PAGE_DESCRIPTIONS = {
    "index.htm": (
        "ScalpChain DAO offers non-custodial staking tools, protocol analytics, "
        "and educational resources for digital asset participants."
    ),
    "about-ScalpChain/index.htm": (
        "Learn about ScalpChain DAO, our mission, team, and approach to "
        "transparent staking infrastructure."
    ),
    "about-ScalpChain/contact-us/index.htm": (
        "Contact the ScalpChain DAO support team for product questions, "
        "partnerships, and account assistance."
    ),
    "about-ScalpChain/help-center/how-to-fund-my-trading-account/index.htm": (
        "Browse ScalpChain DAO help articles covering staking setup, funding, "
        "and common troubleshooting steps."
    ),
    "trading/index.htm": (
        "Explore ScalpChain DAO custodian services and supported asset workflows."
    ),
    "trading/indices/index.htm": (
        "Review Ethereum staking options, network data, and protocol information "
        "on ScalpChain DAO."
    ),
    "trading/cryptocurrency/index.htm": (
        "Review Bitcoin staking options, network data, and protocol information "
        "on ScalpChain DAO."
    ),
    "trading/commodities/index.htm": (
        "Explore ScalpChain DAO custodian services and supported asset workflows."
    ),
    "trading-tools/copy-trading-platform/index.htm": (
        "Learn about validator participation, delegation workflows, and network "
        "monitoring on ScalpChain DAO."
    ),
    "terms-and-conditions/index.htm": (
        "Read the ScalpChain DAO terms and conditions governing use of our website "
        "and services."
    ),
    "signal-center/index.htm": (
        "Discover liquid staking products, supported networks, and related "
        "documentation on ScalpChain DAO."
    ),
    "risk-disclosure/index.htm": (
        "Review important risk disclosures for digital asset staking and related "
        "ScalpChain DAO services."
    ),
    "privacy-policy/index.htm": (
        "Read how ScalpChain DAO collects, uses, and protects personal information."
    ),
    "trading-accounts/ecn-trading-account/index.htm": (
        "Learn about restaking strategies, supported protocols, and related "
        "documentation on ScalpChain DAO."
    ),
    "trading-accounts/cent-trading-account/index.htm": (
        "View staking metrics, supported assets, and protocol data on ScalpChain DAO."
    ),
    "trading-accounts/standard-trading-account/index.htm": (
        "Browse supported staking protocols and integration details on ScalpChain DAO."
    ),
}

CANONICAL_PATHS = {
    "index.htm": "/",
    "about-ScalpChain/index.htm": "/about-ScalpChain/",
    "about-ScalpChain/contact-us/index.htm": "/about-ScalpChain/contact-us/",
    "about-ScalpChain/help-center/how-to-fund-my-trading-account/index.htm": (
        "/about-ScalpChain/help-center/how-to-fund-my-trading-account/"
    ),
    "trading/index.htm": "/trading/",
    "trading/indices/index.htm": "/trading/indices/",
    "trading/cryptocurrency/index.htm": "/trading/cryptocurrency/",
    "trading/commodities/index.htm": "/trading/commodities/",
    "trading-tools/copy-trading-platform/index.htm": "/trading-tools/copy-trading-platform/",
    "terms-and-conditions/index.htm": "/terms-and-conditions/",
    "signal-center/index.htm": "/signal-center/",
    "risk-disclosure/index.htm": "/risk-disclosure/",
    "privacy-policy/index.htm": "/privacy-policy/",
    "trading-accounts/ecn-trading-account/index.htm": "/trading-accounts/ecn-trading-account/",
    "trading-accounts/cent-trading-account/index.htm": "/trading-accounts/cent-trading-account/",
    "trading-accounts/standard-trading-account/index.htm": (
        "/trading-accounts/standard-trading-account/"
    ),
}

REMOVE_PATTERNS = [
    re.compile(r"<link rel=['\"]https://api\.w\.org/['\"][^>]*>\s*", re.I),
    re.compile(
        r"<link rel=['\"]alternate['\"] title=['\"]JSON['\"][^>]*wp-json[^>]*>\s*",
        re.I,
    ),
    re.compile(
        r"<link rel=['\"]alternate['\"] title=['\"]oEmbed[^>]*>\s*",
        re.I,
    ),
    re.compile(
        r"<script[^>]*turnstile[^>]*></script>\s*",
        re.I,
    ),
    re.compile(
        r"<link rel=['\"]dns-prefetch['\"] href=['\"]//challenges\.cloudflare\.com['\"][^>]*>\s*",
        re.I,
    ),
]


def page_key(path: Path) -> str:
    return str(path.relative_to(ROOT)).replace("\\", "/")


def apply_global_replacements(text: str) -> str:
    replacements = [
        (SPAM_SUFFIX, SUFFIX),
        (SPAM_SUFFIX_ALT, SUFFIX),
        ("https://scalpchaindao.com/\\/", f"{SITE}/"),
        ("https://scalpchaindao.com//", f"{SITE}/"),
        ("https://scalpchaindao.com/", f"{SITE}/"),
        ("https://scalpchaindao.com/", f"{SITE}/"),
        ("https://scalpchaindao.com/", f"{SITE}/"),
        ("https://traze.com/", f"{SITE}/"),
        ("http://traze.com/", f"{SITE}/"),
        ("https:\\/\\/ScalpChain.com\\/", f"{SITE}/"),
        ("https:\\/\\/traze.com\\/", f"{SITE}/"),
        ("https:\\/\\/traze.com", SITE),
        ("https:\\/\\/ScalpChain.com", SITE),
        (f"{SITE}/wp-admin/admin-ajax.php", f"{SITE}/"),
        (f"{SITE}/wp-json/", f"{SITE}/"),
        ("Traze Forex and CFD Online Trading", BRAND),
        (
            "Traze: Forex Trading Platform & CFD Broker | Online FX Trading",
            BRAND,
        ),
        ("Traze-Logo-16X9.png", "favi.png"),
        ("Team@scalpchaindao.com", "support@scalpchaindao.com"),
        ("www.scalpchaindao.com", "www.scalpchaindao.com"),
        ("support@scalpchaindao.com", "support@scalpchaindao.com"),
        ("scalpchaindao.com", "scalpchaindao.com"),
        ('content="ScalpChain DAO"', f'content="{BRAND}"'),
        ('data-rsssl="1" ', ""),
        ("/lib/themes/traze/", "/lib/themes/scalpchain/"),
        (
            "Traze%3A%20Forex%20Trading%20Platform%20%26%20CFD%20Broker%20%7C%20Online%20FX%20Trading",
            "ScalpChain%20DAO",
        ),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    return text


def set_title(text: str, title: str) -> str:
    text = re.sub(r"<title>[^<]*</title>", f"<title>{title}</title>", text, count=1)
    text = re.sub(
        r'(<meta property="og:title" content=")[^"]*(")',
        rf"\1{title}\2",
        text,
        count=1,
    )
    return text


def set_description(text: str, description: str) -> str:
    text = re.sub(
        r'(<meta name="description" content=")[^"]*(")',
        rf"\1{description}\2",
        text,
        count=1,
    )
    text = re.sub(
        r'(<meta property="og:description" content=")[^"]*(")',
        rf"\1{description}\2",
        text,
        count=1,
    )
    return text


def set_site_name(text: str) -> str:
    return re.sub(
        r'(<meta property="og:site_name" content=")[^"]*(")',
        rf"\1{BRAND}\2",
        text,
        count=1,
    )


def set_canonical(text: str, canonical: str) -> str:
    text = re.sub(
        r'(<link rel="canonical" href=")[^"]*(")',
        rf"\1{canonical}\2",
        text,
        count=1,
    )
    text = re.sub(
        r'(<meta property="og:url" content=")[^"]*(")',
        rf"\1{canonical}\2",
        text,
        count=1,
    )
    return text


def remove_noise(text: str) -> str:
    for pattern in REMOVE_PATTERNS:
        text = pattern.sub("", text)
    text = re.sub(
        r'\n<meta property="og:description" content="ScalpChain DAO — Smart Staking & AI Yield Rewards\.\s*">\s*',
        "\n",
        text,
        count=1,
    )
    text = re.sub(
        r'<link rel="alternate" hreflang="es-mx" href="[^"]*">\s*',
        "",
        text,
    )
    text = re.sub(
        r'<link rel="alternate" hreflang="ar" href="[^"]*">\s*',
        "",
        text,
    )
    return text


def ensure_meta_author(text: str) -> str:
    if 'name="author"' in text:
        return text
    return text.replace(
        '<meta charset="UTF-8">',
        '<meta charset="UTF-8">\n\t<meta name="author" content="ScalpChain DAO">',
        1,
    )


def ensure_home_schema(text: str) -> str:
    marker = 'id="scalpchain-organization-schema"'
    if marker in text:
        return text
    schema = f'''\t<script type="application/ld+json" {marker}>
\t{{"@context":"https://schema.org","@type":"Organization","name":"{BRAND}","url":"{SITE}/","logo":"{SITE}/favi.png","email":"support@scalpchaindao.com","sameAs":[]}}
\t</script>
'''
    return text.replace("</head>", f"{schema}</head>", 1)


def process_file(path: Path) -> None:
    key = page_key(path)
    text = path.read_text(encoding="utf-8", errors="ignore")
    text = apply_global_replacements(text)
    text = remove_noise(text)
    text = ensure_meta_author(text)
    text = set_site_name(text)

    if key in PAGE_TITLES:
        text = set_title(text, PAGE_TITLES[key])
    if key in PAGE_DESCRIPTIONS:
        text = set_description(text, PAGE_DESCRIPTIONS[key])
    if key in CANONICAL_PATHS:
        text = set_canonical(text, f"{SITE}{CANONICAL_PATHS[key]}")
    if key == "index.htm":
        text = ensure_home_schema(text)

    path.write_text(text, encoding="utf-8")
    print(f"updated {key}")


def process_wp_json(path: Path) -> None:
    text = path.read_text(encoding="utf-8", errors="ignore")
    text = apply_global_replacements(text)
    path.write_text(text, encoding="utf-8")
    print("updated wp-json/index.htm")


def main() -> None:
    for path in sorted(ROOT.rglob("index.htm")):
        rel = page_key(path)
        if rel.startswith("feed/") or rel.startswith("comments/"):
            continue
        if rel.startswith("wp-json/"):
            process_wp_json(path)
            continue
        if rel in PAGE_TITLES:
            process_file(path)

    for path in sorted((ROOT / "feed").glob("index.htm")):
        text = path.read_text(encoding="utf-8", errors="ignore")
        path.write_text(apply_global_replacements(text), encoding="utf-8")
        print("updated feed/index.htm")


if __name__ == "__main__":
    main()
