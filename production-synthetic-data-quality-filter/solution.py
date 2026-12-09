def filter_quality(examples: list[str], min_length: int, banned_phrases: list[str]) -> list[str]:
    """Keep only examples that are at least `min_length` characters long AND
    contain none of `banned_phrases` (case-insensitive substring match).
    Return the kept examples in their original order.
    """
    output = []
    for example in examples:
        if len(example) > min_length and not any(p.lower() in example.lower() for p in banned_phrases):
            output.append(example)
    return output
