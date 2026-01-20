"""
Usage:
$ python3 summarize.py <file1> <file2> [... <fileN>]
file1: 30 words, 12 unique
file2: 10 words, 1 unique
total: 40 words, 12 unique
"""

import string
import sys

def word_count(file):
    with open(file,'r') as f:
        content = f.read()
        for p in string.punctuation:
            content = content.replace(p, " ")
        content = content.lower()
        words = content.split()
        total_words = len(words)
    return total_words

def unique_word_count(file):
    with open(file,'r') as f:
        content = f.read()
        for p in string.punctuation:
            content = content.replace(p, " ")
        content = content.lower()
        words = content.split()
        unique_words = set(words)
    return len(unique_words)

def main():
    files = sys.argv[1:]

    total_words = 0
    total_unique_words = set()

    for file in files:
        words = word_count(file)
        unique = unique_word_count(file)

        print(f"{file}: {words} words, {unique} unique")

        total_words += words

        with open(file, "r") as f:
            content = f.read()
            for p in string.punctuation:    
                content = content.replace(p, " ")
            content = content.lower()
            words_list = content.split()
            total_unique_words.update(words_list)
        
    print(f"total: {total_words} words, {len(total_unique_words)} unique")


if __name__ == "__main__":
    main()
