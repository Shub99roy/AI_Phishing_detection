import re
from urllib.parse import urlparse
from dataclasses import dataclass, asdict
from typing import Dict
import tldextract


SUSPICIOUS_WORDS = [
    "login", "verify", "update", "secure", "account",
    "bank", "paypal", "free", "bonus", "prize"
]

SHORTENING_SERVICES = [
    "bit.ly", "goo.gl", "shorte.st", "tinyurl.com",
    "ow.ly", "t.co", "is.gd", "buff.ly"
]


@dataclass
class UrlFeatures:
    url_length: int
    hostname_length: int
    path_length: int
    num_digits: int
    num_dots: int
    num_hyphens: int
    num_special_chars: int
    has_ip_address: int
    uses_https: int
    num_subdomains: int
    has_suspicious_word: int
    is_shortened: int
    has_at_symbol: int
    has_double_slash: int
    has_prefix_suffix: int 
    query_length: int
    fragment_length: int

    def to_dict(self) -> Dict[str, float]:
        return asdict(self)


def _has_ip_address(hostname: str) -> bool:
    """
    Detect if hostname looks like an IPv4 address.
    """
    ip_pattern = re.compile(
        r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$"
    )
    return bool(ip_pattern.match(hostname))


def _count_subdomains(hostname: str) -> int:
    extracted = tldextract.extract(hostname)
    if not extracted.subdomain:
        return 0
    return len(extracted.subdomain.split("."))


def _contains_suspicious_word(url: str) -> bool:
    url_lower = url.lower()
    return any(word in url_lower for word in SUSPICIOUS_WORDS)


def _is_shortened(url: str) -> bool:
    parsed = urlparse(url)
    hostname = parsed.netloc.lower()
    return any(short in hostname for short in SHORTENING_SERVICES)


def extract_url_features(url: str) -> UrlFeatures:
    """
    Extracts numerical features from a single URL.
    """
    if not url.startswith(("http://", "https://")):
        url = "http://" + url  

    parsed = urlparse(url)
    hostname = parsed.netloc
    path = parsed.path or ""
    query = parsed.query or ""
    fragment = parsed.fragment or ""

    url_length = len(url)
    hostname_length = len(hostname)
    path_length = len(path)
    query_length = len(query)
    fragment_length = len(fragment)

    num_digits = sum(c.isdigit() for c in url)
    num_dots = url.count(".")
    num_hyphens = url.count("-")
    num_special_chars = sum(c in "@%&=+*$!?#" for c in url)

    has_ip = int(_has_ip_address(hostname))
    uses_https = int(parsed.scheme == "https")
    num_subdomains = _count_subdomains(hostname)
    has_suspicious_word = int(_contains_suspicious_word(url))
    is_shortened = int(_is_shortened(url))
    has_at_symbol = int("@" in url)

    
    extracted = tldextract.extract(hostname)
    domain = extracted.domain or ""
    has_prefix_suffix = int("-" in domain)

    
    remainder = url.split("://", 1)[-1]
    has_double_slash = int("//" in remainder)

    return UrlFeatures(
        url_length=url_length,
        hostname_length=hostname_length,
        path_length=path_length,
        num_digits=num_digits,
        num_dots=num_dots,
        num_hyphens=num_hyphens,
        num_special_chars=num_special_chars,
        has_ip_address=has_ip,
        uses_https=uses_https,
        num_subdomains=num_subdomains,
        has_suspicious_word=has_suspicious_word,
        is_shortened=is_shortened,
        has_at_symbol=has_at_symbol,
        has_double_slash=has_double_slash,
        has_prefix_suffix=has_prefix_suffix,
        query_length=query_length,
        fragment_length=fragment_length,
    )
