
def remove_special_characters(batch):
    """
    Cleans text by replacing punctuation with spaces manually.
    No RegEx used, so it cannot crash.
    """
    # Define every character we want to remove
    chars_to_ignore = ',?.!/-;:\"“%‘”'

    text = batch["sentence"].lower()
    for char in chars_to_ignore:
        text = text.replace(char, '')

    # Standardize spaces
    batch["sentence"] = ' '.join(text.split())
    return batch

def extract_all_chars(batch):
    all_text = " ".join(batch["sentence"])
    vocab = list(set(all_text))
    return {"vocab": [vocab], "all_text": [all_text]}
