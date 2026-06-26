def get_num_words(text: str) -> int:
  return len(text.split())

def get_chars_dict(text: str) -> dict[str, int]:
  chars = {}
  for char in text:
    lower = char.lower()
    if lower in chars:
      chars[lower] += 1
    else:
      chars[lower] = 1
  return chars

def sort_on(sortable: tuple[str, int]) -> int:
  return sortable[1]

def chars_dict_to_sorted_list(char_dict: dict[str, int]) -> list[tuple[str, int]]:
  char_list = []
  for char in char_dict:
    count = char_dict[char]
    char_list.append((char, count))
  return sorted(char_list, key=sort_on, reverse=True)