
def count_alphabet(word):
  count = {}
  for ch in word:
    if ch in count:
      count[ch] += 1
    else:
      count[ch] = 1
  return count

def possible_words(count, available_count):
  for ch in count:
    if ch not in available_count:
      return False
    elif count[ch] > available_count[ch]:
      return False
  return True


def method(random_word, dictionary):
  random_word_count = count_alphabet(random_word)

  new_dictionary = []
  for word in dictionary:
    word_count = count_alphabet(word)
    new_dictionary.append((word_count, word))
  
  anagram = []
  for word_count, original_word in new_dictionary:
    if possible_words(word_count, random_word_count):
      anagram.append(original_word)
  return anagram



import sys

SCORES = [1, 3, 2, 2, 1, 3, 3, 1, 1, 4, 4, 2, 2, 1, 1, 3, 4, 1, 1, 1, 2, 3, 3, 4, 3, 4]


def calculate_score(word):
    score = 0
    for ch in word:
        score += SCORES[ord(ch) - ord("a")]
    return score


def find_best_word(random_word, dictionary):
    random_word_count = count_alphabet(random_word)

    best_word = ""
    best_score = -1

    for word in dictionary:
        word_count = count_alphabet(word)

        if possible_words(word_count, random_word_count):
            score = calculate_score(word)

            if score > best_score:
                best_score = score
                best_word = word

    return best_word


def main(input_file, output_file):
    with open("words.txt") as f:
        dictionary = [line.strip() for line in f]

    with open(input_file) as f:
        random_words = [line.strip() for line in f]

    with open(output_file, "w") as f:
        for random_word in random_words:
            best_word = find_best_word(random_word, dictionary)
            f.write(best_word + "\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])