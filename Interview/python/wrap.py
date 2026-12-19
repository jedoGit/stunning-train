# 31.  Wrap words into lines of at most N characters (strings). Key idea: build the current line; start a new one when the next word won't fit.

# sample_texts = [("the quick brown fox jumps over", 10),
#                 ("hi supercalifragilistic end", 10),
#                 ("one   two    three", 8)
#               ]


def wrap(text: str, width: int) -> list[str]:
    lines = [] # we'll need a list to capture all the wrapped strings
    current = "" # we'll need this to check if the current text we have is within the width.

    # We'll loop through each words in the text and check if the current is within width
    for word in text.split():
        # Let's check if current is not empty and if not empty, let's check if length of current plus lenght of word + 1 exceeds with width.
        # if so, we'll append the current to the lines list and set the current to the word we're working. else, we'll append word to the current.
        if current and len(current) + len(word) + 1 > width:
            lines.append(current)
            current = word
        else:
            current = f"{current} {word}" if current else word

    # we exited the for loop above, let's add the remaining word to lines if current is not empty
    if current:
        lines.append(current)

    return lines

def main():
    sample_texts = [("the quick brown fox jumps over", 10),
                ("hi supercalifragilistic end", 10),
                ("one   two    three", 8)
              ]

    for text, width in sample_texts:
        res = wrap(text, width)
        print(f"Wrapped Text: {res}")

if __name__ == "__main__":
    main()
