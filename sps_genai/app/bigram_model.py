import random
import re
from collections import defaultdict

class BigramModel:
    def __init__(self, corpus):
        tokens = []
        for line in corpus:
            words = re.findall(r"[A-Za-z']+", line.lower())
            tokens.extend(words)
        self.bigram = defaultdict(lambda: defaultdict(int))
        for w1, w2 in zip(tokens, tokens[1:]):
            self.bigram[w1][w2] += 1

    def generate_text(self, start_word: str, length: int = 10) -> str:
        word = start_word.lower()
        result = [word]
        for _ in range(max(length - 1, 0)):
            nexts = self.bigram.get(word)
            if not nexts:
                break
            words, counts = zip(*nexts.items())
            total = sum(counts)
            r = random.randint(1, total)
            s = 0
            for w, c in zip(words, counts):
                s += c
                if r <= s:
                    word = w
                    break
            result.append(word)
        return " ".join(result)
