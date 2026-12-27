#!/usr/bin/python3
"""Count how many times each word appears in a text."""


def count_words(text):
    counts = {}
    for word in text.lower().split():
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts


if __name__ == "__main__":
    result = count_words("the cat and the dog and the bird")
    for word, total in sorted(result.items()):
        print("{}: {}".format(word, total))
