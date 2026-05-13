import requests
from bs4 import BeautifulSoup
import re


def extract_data(url):

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, 'lxml')

    text = soup.get_text()

    # EMAIL REGEX
    emails = re.findall(
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}',
        text
    )

    # PRICE REGEX
    prices = re.findall(
        r'[£₹$]\s?\d+\.\d{2}',
        text
    )

    # PHONE REGEX
    phones = re.findall(
        r'(?:\+91[\-\s]?)?[6-9]\d{9}',
        text
    )

    # URL EXTRACTION
    urls = re.findall(
        r'https?://[^\s]+',
        text
    )

    # IP ADDRESS EXTRACTION
    ip_addresses = re.findall(
        r'(?:\d{1,3}\.){3}\d{1,3}',
        text
    )

    # DATE EXTRACTION
    dates = re.findall(
        r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',
        text
    )

    # HASHTAG EXTRACTION
    hashtags = re.findall(
        r'#\w+',
        text
    )

    # USERNAME EXTRACTION
    usernames = re.findall(
        r'@\w+',
        text
    )

    # TOKENIZATION
    tokens = text.split()

    accepted_tokens = (
        emails +
        prices +
        phones +
        urls +
        ip_addresses +
        dates +
        hashtags +
        usernames
    )

    rejected_tokens = []

    for token in tokens[:500]:

        if (
            token not in accepted_tokens
            and len(token) > 5
        ):

            rejected_tokens.append(token)

    # HIGHLIGHT ACCEPTED TOKENS

    highlighted_text = text[:4000]

    # EMAIL HIGHLIGHT
    for email in emails:

        highlighted_text = highlighted_text.replace(
            email,
            f"<span style='color:lightgreen; font-weight:bold;'>{email}</span>"
        )

    # PRICE HIGHLIGHT
    for price in prices:

        highlighted_text = highlighted_text.replace(
            price,
            f"<span style='color:cyan; font-weight:bold;'>{price}</span>"
        )

    # PHONE HIGHLIGHT
    for phone in phones:

        highlighted_text = highlighted_text.replace(
            phone,
            f"<span style='color:orange; font-weight:bold;'>{phone}</span>"
        )

    # URL HIGHLIGHT
    for url in urls:

        highlighted_text = highlighted_text.replace(
            url,
            f"<span style='color:yellow; font-weight:bold;'>{url}</span>"
        )

    # IP ADDRESS HIGHLIGHT
    for ip in ip_addresses:

        highlighted_text = highlighted_text.replace(
            ip,
            f"<span style='color:pink; font-weight:bold;'>{ip}</span>"
        )

    # DATE HIGHLIGHT
    for date in dates:

        highlighted_text = highlighted_text.replace(
            date,
            f"<span style='color:violet; font-weight:bold;'>{date}</span>"
        )

    # HASHTAG HIGHLIGHT
    for hashtag in hashtags:

        highlighted_text = highlighted_text.replace(
            hashtag,
            f"<span style='color:gold; font-weight:bold;'>{hashtag}</span>"
        )

    # USERNAME HIGHLIGHT
    for username in usernames:

        highlighted_text = highlighted_text.replace(
            username,
            f"<span style='color:red; font-weight:bold;'>{username}</span>"
        )

    return {

        'emails': list(set(emails)),

        'prices': list(set(prices)),

        'phones': list(set(phones)),

        'urls': list(set(urls)),

        'ip_addresses': list(set(ip_addresses)),

        'dates': list(set(dates)),

        'hashtags': list(set(hashtags)),

        'usernames': list(set(usernames)),

        'raw_text': highlighted_text,

        'total_characters': len(text),

        'total_tokens': len(tokens),

        'accepted_count': len(accepted_tokens),

        'rejected_count': len(rejected_tokens),

        'rejected_tokens': rejected_tokens[:50]
    }