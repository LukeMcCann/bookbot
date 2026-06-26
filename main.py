import sys
from stats import get_chars_dict, get_num_words, chars_dict_to_sorted_list

def get_book_text(filepath: str) -> str:
  with open(filepath) as f:
    file_contents = f.read()

  return file_contents

def print_report(filepath: str, word_count: int, sorted_list: list[tuple[str, int]]):
  print("============ BOOKBOT ============")
  print(f"Analyzing book found at {filepath}...")
  print("----------- Word Count ----------")
  print(f"Found {word_count} total words")
  print("--------- Character Count -------")
  for char, count in sorted_list:
    if not char.isalpha():
      continue
    print(f"{char}: {count}")
  print("============= END ===============")


def __MAIN__():
  if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

  filepath = sys.argv[1]
  text = get_book_text(filepath)
  word_count = get_num_words(text)
  chars = get_chars_dict(text)
  sorted_chars = chars_dict_to_sorted_list(chars)
  print_report(filepath, word_count, sorted_chars)


if __name__ == "__main__":
  __MAIN__()