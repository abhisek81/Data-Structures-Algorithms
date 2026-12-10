def reverse_words(sentence):
    """Reverse the order of words in a sentence."""
    # .split() with no argument splits on ANY whitespace
    # and also drops leading, trailing and repeated spaces.
    words = sentence.split() #['load', 'the', 'raw', 'data']

    # [::-1] reverses the LIST of words (slicing works on lists too).
    reversed_words = words[::-1]  #['data', 'raw', 'the', 'load']

    # Join the words back together with a single space between them.
    return " ".join(reversed_words)  #'data raw the load'

print(reverse_words("  load   the raw data ")) #data raw the load
