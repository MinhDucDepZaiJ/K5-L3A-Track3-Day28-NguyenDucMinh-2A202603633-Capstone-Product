from product.voice import parse as extract
from stretch.text import clean_text


def parse(transcript: str) -> dict:
    result = extract(clean_text(transcript))
    # Keep the original source even if the normalization changed spacing.
    if result['evidence'] not in transcript:
        result['evidence'] = transcript
    return result
