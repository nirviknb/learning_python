In Python, **methods** are functions that belong to an object (called with `obj.method()`). **Built-in functions** (like `len()`, `sorted()`, `type()`) are standalone helpers that work across many types.

Below is a complete reference for **Lists, Tuples, Dictionaries, Sets, Strings**, plus a quick look at **other common types** (booleans/ints, bytes, files, frozensets, and key built-ins).

---

## Quick Comparison Table

| Type | Syntax | Ordered? | Mutable? | Duplicates? | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **List** | `[1, 2, 3]` | Yes | Yes | Yes | Dynamic sequences, stacks/queues |
| **Tuple** | `(1, 2, 3)` | Yes | No | Yes | Fixed records, dict keys (if hashable) |
| **Dict** | `{"a": 1}` | Yes (3.7+) | Keys: No, Vals: Yes | Keys: No | Key-value lookups, JSON-like data |
| **Set** | `{1, 2, 3}` | No | Yes (elements hashable) | No | Membership tests, math set ops |
| **String** | `"abc"` | Yes | No | Yes | Text manipulation |

---

## ⌨️ Lists (`list`)

Lists are mutable, ordered sequences. Mutating methods usually modify in place and return `None`.

| Method | Explanation | Example |
| :--- | :--- | :--- |
| `append(x)` | Adds `x` to the end. | `a.append(4)` |
| `extend(iterable)` | Appends all items from `iterable`. | `a.extend([5, 6])` |
| `insert(i, x)` | Inserts `x` before index `i`. | `a.insert(0, "start")` |
| `remove(x)` | Removes first occurrence of `x` (`ValueError` if missing). | `a.remove(4)` |
| `pop([i])` | Removes and returns item at `i` (default: last). | `last = a.pop()` |
| `clear()` | Removes all items. | `a.clear()` |
| `index(x[, start[, end]])` | Returns first index of `x` (`ValueError` if missing). | `i = a.index("x")` |
| `count(x)` | Counts occurrences of `x`. | `n = a.count(2)` |
| `sort(*, key=None, reverse=False)` | Sorts list in place. | `a.sort(key=len, reverse=True)` |
| `reverse()` | Reverses list in place. | `a.reverse()` |
| `copy()` | Returns a shallow copy. | `b = a.copy()` |

---

## ⌨️ Tuples (`tuple`)

Tuples are immutable, ordered sequences—so they only have non-mutating inspection methods.

| Method | Explanation | Example |
| :--- | :--- | :--- |
| `count(x)` | Counts occurrences of `x`. | `t.count(1)` |
| `index(x[, start[, end]])` | Returns first index of `x` (`ValueError` if missing). | `t.index("a")` |

---

## ⌨️ Dictionaries (`dict`)

Dictionaries map unique, hashable keys to values.

| Method | Explanation | Example |
| :--- | :--- | :--- |
| `get(key[, default])` | Returns value for `key`, or `default` (`None`) if absent. | `d.get("age", 0)` |
| `keys()` | View of dictionary keys. | `d.keys()` |
| `values()` | View of dictionary values. | `d.values()` |
| `items()` | View of `(key, value)` pairs. | `for k, v in d.items(): ...` |
| `update([other])` | Updates with key/value pairs from another dict or iterable. | `d.update({"b": 2})` |
| `setdefault(key[, default])` | Gets `key`; if missing, sets it to `default` and returns it. | `d.setdefault("tags", [])` |
| `pop(key[, default])` | Removes `key` and returns its value (or `default`). | `v = d.pop("old", None)` |
| `popitem()` | Removes and returns last `(key, value)` pair (`KeyError` if empty). | `k, v = d.popitem()` |
| `clear()` | Removes all entries. | `d.clear()` |
| `copy()` | Returns a shallow copy. | `d2 = d.copy()` |
| `classmethod fromkeys(iterable, value=None)` | Creates a new dict from keys all set to `value`. | `dict.fromkeys(["a", "b"], 0)` |

---

## ⌨️ Sets (`set`)

Sets are unordered collections of unique, hashable elements. Many methods accept any iterable (not just another set).

| Method | Explanation | Example |
| :--- | :--- | :--- |
| `add(elem)` | Adds `elem` if not present. | `s.add(5)` |
| `remove(elem)` | Removes `elem` (`KeyError` if missing). | `s.remove(5)` |
| `discard(elem)` | Removes `elem` if present (no error if missing). | `s.discard(5)` |
| `pop()` | Removes and returns an arbitrary element (`KeyError` if empty). | `x = s.pop()` |
| `clear()` | Removes all elements. | `s.clear()` |
| `copy()` | Returns a shallow copy. | `s2 = s.copy()` |
| `union(*others)` | New set with elements from `s` and `others` (`\|`). | `s.union(t)` |
| `update(*others)` | Adds elements from `others` in place (`\|=`). | `s.update(t)` |
| `intersection(*others)` | New set of common elements (`&`). | `s.intersection(t)` |
| `intersection_update(*others)` | Keeps only common elements in place (`&=`). | `s.intersection_update(t)` |
| `difference(*others)` | New set of elements in `s` but not `others` (`-`). | `s.difference(t)` |
| `difference_update(*others)` | Removes elements found in `others` in place (`-=`). | `s.difference_update(t)` |
| `symmetric_difference(other)` | New set of elements in either `s` or `other`, not both (`^`). | `s.symmetric_difference(t)` |
| `symmetric_difference_update(other)` | Updates in place with symmetric difference (`^=`). | `s.symmetric_difference_update(t)` |
| `issubset(other)` | `True` if all elements of `s` are in `other` (`<=`). | `s.issubset(t)` |
| `issuperset(other)` | `True` if all elements of `other` are in `s` (`>=`). | `s.issuperset(t)` |
| `isdisjoint(other)` | `True` if `s` and `other` share no elements. | `s.isdisjoint(t)` |

---

## ⌨️ Strings (`str`)

Strings are immutable Unicode sequences. Every method returns a new string (or a bool/int/list/tuple).

### Case & Formatting

| Method | Explanation | Example |
| :--- | :--- | :--- |
| `lower()` / `upper()` | All lowercase / all uppercase. | `"Hi".lower()` |
| `capitalize()` | First char uppercase, rest lowercase. | `"hello world".capitalize()` |
| `title()` | First letter of each word uppercase. | `"hello world".title()` |
| `swapcase()` | Swaps upper/lower case. | `"aB".swapcase()` |
| `casefold()` | Aggressive lowercase for caseless matching. | `"ß".casefold()` |
| `format(*args, **kwargs)` | Formats placeholders `{}`. | `"{}={!r}".format("x", 1)` |
| `format_map(mapping)` | Like `format()`, using a mapping directly. | `"{x}".format_map({"x": 1})` |

### Searching & Checking

| Method | Explanation | Example |
| :--- | :--- | :--- |
| `find(sub[, start[, end]])` | Lowest index of `sub`, or `-1`. | `"abc".find("b")` |
| `rfind(sub[, start[, end]])` | Highest index of `sub`, or `-1`. | `"aba".rfind("a")` |
| `index(sub[, start[, end]])` | Like `find()`, but raises `ValueError`. | `"abc".index("c")` |
| `rindex(sub[, start[, end]])` | Like `rfind()`, but raises `ValueError`. | `"aba".rindex("a")` |
| `count(sub[, start[, end]])` | Non-overlapping occurrences of `sub`. | `"banana".count("na")` |
| `startswith(prefix[, start[, end]])` | `True` if string starts with prefix (or tuple of prefixes). | `s.startswith(("http", "https"))` |
| `endswith(suffix[, start[, end]])` | `True` if string ends with suffix (or tuple of suffixes). | `s.endswith(".py")` |
| `removeprefix(prefix)` | Strips `prefix` once if present. | `"test_a".removeprefix("test_")` |
| `removesuffix(suffix)` | Strips `suffix` once if present. | `"app.py".removesuffix(".py")` |

### Character-Class Predicates

| Method | Explanation | Example |
| :--- | :--- | :--- |
| `isalpha()` / `isdigit()` / `isalnum()` | Letters only / digits only / alphanumeric (non-empty). | `"42".isdigit()` |
| `isascii()` / `isspace()` | All ASCII / all whitespace. | `"   ".isspace()` |
| `islower()` / `isupper()` / `istitle()` | Case checks (must contain cased chars). | `"ABC".isupper()` |
| `isnumeric()` / `isdecimal()` | Broader / strict decimal numeric checks. | `"½".isnumeric()` |
| `isidentifier()` / `isprintable()` | Valid Python identifier / printable characters. | `"x_1".isidentifier()` |

### Splitting, Joining, Stripping & Replacing

| Method | Explanation | Example |
| :--- | :--- | :--- |
| `split(sep=None, maxsplit=-1)` | Splits into a list (default: any whitespace). | `"a,b,c".split(",")` |
| `rsplit(sep=None, maxsplit=-1)` | Splits from the right. | `"a,b,c".rsplit(",", 1)` |
| `splitlines(keepends=False)` | Splits on line boundaries (`\n`, `\r\n`, etc.). | `"a\nb".splitlines()` |
| `partition(sep)` / `rpartition(sep)` | Splits into `(before, sep, after)` tuple. | `"k=v".partition("=")` |
| `join(iterable)` | Joins strings from `iterable` with `self` as separator. | `", ".join(["a", "b"])` |
| `strip([chars])` | Trims leading/trailing chars (default: whitespace). | `"  hi\n".strip()` |
| `lstrip([chars])` / `rstrip([chars])` | Trims left / right side only. | `"xxhi".lstrip("x")` |
| `replace(old, new[, count])` | Replaces occurrences of `old` with `new`. | `"a-b-a".replace("a", "x", 1)` |
| `translate(table)` | Maps characters using a translation table. | `s.translate(str.maketrans("", "", "aeiou"))` |
| `static maketrans(...)` | Builds a translation table for `translate()`. | `str.maketrans("ab", "12")` |

### Alignment & Encoding

| Method | Explanation | Example |
| :--- | :--- | :--- |
| `center(width[, fillchar])` | Centers string in `width`. | `"hi".center(6, "-")` |
| `ljust(width[, fillchar])` / `rjust(width[, fillchar])` | Left- / right-aligns in `width`. | `"5".rjust(3, "0")` |
| `zfill(width)` | Pads on left with zeros (respects `+`/`-` sign). | `"-7".zfill(4)` |
| `expandtabs(tabsize=8)` | Replaces `\t` with spaces. | `"a\tb".expandtabs(4)` |
| `encode(encoding="utf-8", errors="strict")` | Encodes `str` into `bytes`. | `"hé".encode("utf-8")` |

---

## ⌨️ Strings and Others

* **`frozenset`**: Immutable set. Supports non-mutating set methods (`union`, `intersection`, `difference`, `symmetric_difference`, `issubset`, `issuperset`, `isdisjoint`, `copy`) and can be used as dict keys or set elements.
* **`bytes` & `bytearray`**: Binary sequences. Share most `str` search/split/strip methods (without `encode`), plus `fromhex()` and `hex()`. `bytearray` is mutable and adds list-like methods (`append`, `extend`, `insert`, `pop`, `remove`, `clear`, `reverse`).
* **Numbers (`int`, `float`, `complex`)**:
  * `int`: `bit_length()`, `bit_count()`, `to_bytes()`, `from_bytes()`, `as_integer_ratio()`.
  * `float`: `is_integer()`, `as_integer_ratio()`, `hex()`, `fromhex()`.
  * `complex`: `conjugate()`.
* **File objects (`io` streams)**: `read(size=-1)`, `readline()`, `readlines()`, `write(s)`, `writelines(lines)`, `seek(offset, whence=0)`, `tell()`, `flush()`, `close()`.
* **Essential built-in functions (not methods)**: `len()`, `type()`, `isinstance()`, `enumerate()`, `zip()`, `map()`, `filter()`, `any()`, `all()`, `min()`, `max()`, `sum()`, `sorted()`, `reversed()`, `iter()`, `next()`.