# method1
def generate_possible_words(word):
  answer = []
  if word == "":
    return [""]
  for i in range(len(word)):
    for j in generate_possible_words(word[:i] + word[i + 1:]):
      answer.append(word[i] + j)

  unique = []
  for x in answer:
    if x not in unique:
      unique.append(x)
  return unique

def check(word, dictionary):
  for i in range(len(dictionary)):
    if word == dictionary[i]:
      return True
  return False

def straight_forward_solution(random_word, dictionary):
  word_list = generate_possible_words(random_word)
  answer =[]
  for i in range(len(word_list)):
    if(check(word_list[i], dictionary)):
      answer.append (word_list[i])
  return answer



#method2
def merge_sort(lst):
  if len(lst) <= 1:
    return lst
  half = len(lst) // 2
  left = merge_sort(lst[:half])
  right = merge_sort(lst[half:])
  return merge(left, right)
  

def merge(left, right):
  i = 0
  j = 0
  answer = []
  while(i < len(left) and j < len(right)):
    if left[i] <= right[j]:
      answer.append(left[i])
      i += 1
    else:
      answer.append(right[j])
      j += 1
  answer += left[i::]
  answer += right[j::]
  return answer

def binary_search(key, lst):
  half = len(lst) // 2
  left = 0
  right = len(lst)
  if key == lst[half]:
    return half
  if key < lst[half]:
    right = lst[half]
  if key > lst[half]:
    left = lst[half]

def better_solution(random_word, dictionary):
  sorted_random_word = "".join(merge_sort(list(random_word)))

  new_dictionary = []
  for word in dictionary:
    sorted_word = "".join(merge_sort(list(word)))
    new_dictionary.append((sorted_word, word))
  new_dictionary = merge_sort(new_dictionary)
  
  anagram = []
  for sorted_word, original_word in new_dictionary:
    if sorted_word == sorted_random_word:
      anagram.append(original_word)
  return anagram



def main():
  word = input()
  with open("words.txt") as f:
    dictionary = f.read().splitlines()

  print(straight_forward_solution(word, dictionary))
  print(better_solution(word, dictionary))

main()
