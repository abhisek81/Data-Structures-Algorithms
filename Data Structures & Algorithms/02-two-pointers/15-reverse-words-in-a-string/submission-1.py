def reverse_words(sentence):
    """Reverse the order of words using the two-pointer swap."""
    # .split() turns the sentence into a list of words
    # and drops leading, trailing and repeated spaces.
    words = sentence.split()

    left = 0                    # pointer at the first word
    right = len(words) - 1      # pointer at the last word

    # Swap words from both ends, moving inward until the pointers meet.
    while left < right:
        # Swap the two WORDS directly inside the list (in place).
        words[left], words[right] = words[right], words[left]
        left += 1               # move the left pointer forward
        right -= 1              # move the right pointer backward

    # Join the (now reversed) words with a single space between them.
    return " ".join(words)

print(reverse_words("  load   the raw data "))
