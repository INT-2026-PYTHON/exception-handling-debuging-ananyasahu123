"""
## 2. Safe List Access  *(Easy)*

=================================================
SAFE LIST ACCESS
=================================================

Problem Statement:
Write a Python FUNCTION called `safe_get`
that takes a list and an index, and returns
the value at that index WITHOUT crashing the
program when the index is invalid.

The function must return a TUPLE:
        (status, value_or_message)
   - status -> "ok" or "error"
   - value_or_message -> the value on success,
                         or an error string on
                         failure.

Handle these error cases:
   - IndexError      -> "Index out of range"
   - TypeError       -> "Index must be an int"
   - other Exception -> "Unexpected error: ..."

-------------------------------------------------
Instructions:
1. Define a function:
      def safe_get(items, index):
2. Use a try block that returns items[index].
3. Add a separate `except` block for each
   expected exception in the correct order
   (most specific first).
4. Add a final `except Exception as e:` block
   that includes str(e) in the error message.
5. Do NOT use:
   - the `in` operator to guess validity
     beforehand
   - if-checks like `if 0 <= index < len(items)`
     to AVOID the exception.
   The whole point is to LET the exception be
   raised and HANDLE it.

-------------------------------------------------
Debugging Skills to Practice:
- Use print(repr(index), type(index)) when the
  function misbehaves; `repr` shows quotes
  around strings so you can tell "3" from 3.
- Read the exception MESSAGE — IndexError on a
  list of length 5 tells you the index that
  was rejected.
- Try `import traceback; traceback.print_exc()`
  inside the except block to print the full
  traceback while still handling the error.

-------------------------------------------------
Input Example 1:
safe_get([10, 20, 30, 40], 2)

Output Example 1:
('ok', 30)

-------------------------------------------------
Input Example 2:
safe_get([10, 20, 30], 7)

Output Example 2:
('error', 'Index out of range')

-------------------------------------------------
Input Example 3:
safe_get([10, 20, 30], "1")

Output Example 3:
('error', 'Index must be an int')

=================================================

"""
sowpods_words = set()
try:
    with open('sowpods.txt', 'r') as f_in:
        for line in f_in:
            word = line.strip().lower()
            if word:
                sowpods_words.add(word)
except FileNotFoundError:
    print("Error: 'sowpods.txt' not found.")
    sowpods_words = set()

sonnet_words = set()
try:
    with open('sonnet_words.txt', 'r') as f_in:
        for line in f_in:
            word = line.strip().lower()
            if word:
                sonnet_words.add(word)
except FileNotFoundError:
    print("Error: 'sonnet_words.txt' not found.")
    sonnet_words = set()
    words_in_sonnet_not_in_sowpods = sorted(list(sonnet_words - sowpods_words))

print("\nWords in sonnet but not in sowpods:")
print(words_in_sonnet_not_in_sowpods)
print(f"Total: {len(words_in_sonnet_not_in_sowpods)}")
required_vowels = {'a', 'e', 'i', 'o', 'u'}
vowel_containing_words = []

try:
    with open('sowpods.txt', 'r') as f_in:
        for line in f_in:
            word = line.strip().lower()
            if word:
                word_vowels = {char for char in word if char in required_vowels}
                if required_vowels.issubset(word_vowels):
                    vowel_containing_words.append(word)
except FileNotFoundError:
    print("Error: 'sowpods.txt' not found. Please ensure the file exists.")

print("Words containing all five vowels:")
for word in vowel_containing_words:
    print(word)
print(f"Total words with all five vowels: {len(vowel_containing_words)}")