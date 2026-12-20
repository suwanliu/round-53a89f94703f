import os
from _collections import _count_elements


def count_words(data):
    alphabet = b"abcdefghijklmnopqrstuvwxyz"
    table = bytearray(b" " * 256)
    table[ord("A"):ord("Z") + 1] = alphabet
    table[ord("a"):ord("z") + 1] = alphabet
    text = data.translate(table).decode("ascii")
    counts = {}
    start = 0
    # End each batch at a separator, even if a word spans many batches.
    while (end := text.find(" ", start + 8192)) >= 0:
        _count_elements(counts, text[start:end].split())
        start = end + 1
    _count_elements(counts, text[start:].split())
    return counts


def top_words(counts):
    best = []
    minimum = 0
    last = ""
    for word, count in counts.items():
        if count < minimum or (count == minimum and word >= last):
            continue
        best.append((-count, word))
        # The previous cutoff remains safe as more candidates arrive.
        if len(best) == 100:
            best.sort()
            del best[50:]
            negative, last = best[-1]
            minimum = -negative
    best.sort()
    return "".join(f"{word} {-negative}\n" for negative, word in best[:50])


def main():
    source = os.getenv("MAKEFUN_INPUT_DIR", "/input")
    target = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    name, = os.listdir(source)
    with open(os.path.join(source, name), "rb") as stream:
        counts = count_words(stream.read())
    with open(os.path.join(target, name[:-3] + ".out"), "wb") as stream:
        stream.write(top_words(counts).encode("ascii"))


if __name__ == "__main__":
    main()
    # Both files are closed. Skip interpreter teardown for this one-shot process.
    os._exit(0)
