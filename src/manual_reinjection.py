"""Create manually curated combined records for R7-R19.

This fallback is used only when Claude CLI agents are unavailable. It preserves the
same record format and exact-two-ambiguity rules as rewrite.py.

Usage:
  python src/manual_reinjection.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORIGINAL = ROOT / "data" / "original"
COMBINED = ROOT / "data" / "combined"


def ambiguity(ty, span, explanation, intended, alternative, implementation):
    return {
        "type": ty,
        "span": span,
        "explanation": explanation,
        "intended_reading": intended,
        "alternative_reading": alternative,
        "alternative_implementation": implementation,
    }


RECORDS = {
    "R7": (
        "from typing import List\n\n\ndef separate_paren_groups(paren_string: str) -> List[str]:\n"
        "    \"\"\" Input to this function is a string containing multiple groups of nested parentheses. \"\n"
        "    \"Separate every balanced grouping into separate strings and return the list of those \"\n"
        "    \"groupings in the string. Ignore spaces in the input string.\n"
        "    \"\"\"\n",
        [
            ambiguity("Semantic", "Separate every balanced grouping",
                      "Grouping could mean each outermost balanced span or every balanced nested span.",
                      "Return each outermost balanced group.",
                      "Return every balanced span, including nested spans.",
                      "from typing import List\n\n\ndef separate_paren_groups(paren_string: str) -> List[str]:\n"
                      "    s = ''.join(paren_string.split())\n"
                      "    result = []\n"
                      "    for i, ch in enumerate(s):\n"
                      "        if ch == '(':\n"
                      "            depth = 0\n"
                      "            for j in range(i, len(s)):\n"
                      "                depth += 1 if s[j] == '(' else -1\n"
                      "                if depth == 0:\n"
                      "                    result.append(s[i:j + 1])\n"
                      "                    break\n"
                      "    return [x for i, x in enumerate(result) if not any(x in y and x != y for y in result[i + 1:i + 2])]\n"),
            ambiguity("Vagueness", "Ignore spaces",
                      "Only spaces are mentioned; tabs and other whitespace remain unspecified.",
                      "Ignore ordinary space characters only.",
                      "Ignore all whitespace characters.",
                      "from typing import List\n\n\ndef separate_paren_groups(paren_string: str) -> List[str]:\n"
                      "    if ' ' not in paren_string:\n"
                      "        return [paren_string]\n"
                      "    return [group for group in paren_string.split(' ') if group]\n"),
        ],
    ),
    "R8": (
        "def truncate_number(number: float) -> float:\n"
        "    \"\"\" Given a positive floating point number, return its decimal part after decomposing \"\n"
        "    \"it into an integer part and the remaining part smaller than 1.\n"
        "    \"\"\"\n",
        [
            ambiguity("Semantic", "decimal part",
                      "The decimal part could be the fractional remainder or the number of decimal places.",
                      "Return number minus its integer part.",
                      "Return the count of decimal places.",
                      "def truncate_number(number: float) -> float:\n"
                      "    text = str(number)\n"
                      "    return float(len(text.split('.')[1].rstrip('0'))) if '.' in text else 0.0\n"),
            ambiguity("Vagueness", "remaining part smaller than 1",
                      "It does not define whether the remainder of a negative or whole value is handled separately.",
                      "For positive numbers, subtract the largest integer smaller than or equal to the number.",
                      "Subtract the nearest integer and preserve the signed difference.",
                      "def truncate_number(number: float) -> float:\n"
                      "    return number - round(number)\n"),
        ],
    ),
    "R9": (
        "from typing import List\n\n\ndef below_zero(operations: List[int]) -> bool:\n"
        "    \"\"\" You're given a list of deposit and withdrawal operations on a bank account that starts with \"\n"
        "    \"zero balance. Detect if at any point the balance of the account is in the red and return True. \"\n"
        "    \"Otherwise return False.\n"
        "    \"\"\"\n",
        [
            ambiguity("Lexical", "in the red",
                      "In the red can mean negative balance or merely a warning state.",
                      "Return True when the running balance is strictly below zero.",
                      "Return True once the running balance is zero or below.",
                      "from typing import List\n\n\ndef below_zero(operations: List[int]) -> bool:\n"
                      "    balance = 0\n"
                      "    for operation in operations:\n"
                      "        balance += operation\n"
                      "        if balance <= 0:\n"
                      "            return True\n"
                      "    return False\n"),
            ambiguity("Syntactic", "at any point",
                      "This could mean an immediate running check or the point at the end of processing.",
                      "Return True immediately when the running balance becomes negative.",
                      "Return True only if the final balance is negative.",
                      "from typing import List\n\n\ndef below_zero(operations: List[int]) -> bool:\n"
                      "    return sum(operations) < 0\n"),
        ],
    ),
    "R10": (
        "from typing import List\n\n\ndef mean_absolute_deviation(numbers: List[float]) -> float:\n"
        "    \"\"\" Calculate Mean Absolute Deviation around the mean of the dataset, comparing each element \"\n"
        "    \"with the centerpoint and then averaging the absolute differences.\n"
        "    \"\"\"\n",
        [
            ambiguity("Syntactic", "comparing each element with the centerpoint",
                      "This could mean each element against the mean or every pair of elements.",
                      "Compare each element with the mean.",
                      "Compare all pairs of elements with one another.",
                      "from typing import List\n\n\ndef mean_absolute_deviation(numbers: List[float]) -> float:\n"
                      "    differences = [abs(a - b) for i, a in enumerate(numbers) for b in numbers[i + 1:]]\n"
                      "    return sum(differences) / len(differences) if differences else 0.0\n"),
            ambiguity("Semantic", "dataset",
                      "Dataset could be a list preserving duplicates or a set with unique values.",
                      "Include duplicate values as separate observations.",
                      "Remove duplicate values before calculating.",
                      "from typing import List\n\n\ndef mean_absolute_deviation(numbers: List[float]) -> float:\n"
                      "    unique = list(dict.fromkeys(numbers))\n"
                      "    mean = sum(unique) / len(unique)\n"
                      "    return sum(abs(x - mean) for x in unique) / len(unique)\n"),
        ],
    ),
    "R11": (
        "from typing import List\n\n\ndef intersperse(numbers: List[int], delimeter: int) -> List[int]:\n"
        "    \"\"\" Insert the delimiter between every two consecutive elements of the input list,\n"
        "    preserving the order of the elements.\n"
        "    \"\"\"\n",
        [
            ambiguity("Syntactic", "between every two consecutive elements",
                      "It may mean separators only between adjacent pairs or a separator after every element.",
                      "Do not append a delimiter after the final element.",
                      "Append a delimiter after every element.",
                      "from typing import List\n\n\ndef intersperse(numbers: List[int], delimeter: int) -> List[int]:\n"
                      "    return [x for number in numbers for x in (number, delimeter)]\n"),
            ambiguity("Semantic", "consecutive elements",
                      "Consecutive could mean adjacent or every pair formed in sequence.",
                      "Insert between adjacent list elements.",
                      "Insert the delimiter between every pair of elements at successive positions.",
                      "from typing import List\n\n\ndef intersperse(numbers: List[int], delimeter: int) -> List[int]:\n"
                      "    return [item for i in range(len(numbers)) for item in (numbers[i], delimeter) if i < len(numbers) - 1]\n"
                      "    + ([] if not numbers else [numbers[-1]])\n"),
        ],
    ),
    "R12": (
        "from typing import List\n\n\ndef parse_nested_parens(paren_string: str) -> List[int]:\n"
        "    \"\"\" Input is a string represented as multiple key groups of nested parentheses separated by spaces.\n"
        "    For each group, output a nesting level of parentheses. E.g. (()()) has maximum two levels.\n"
        "    \"\"\"\n",
        [
            ambiguity("Lexical", "key groups",
                      "Key may mean deepest, first, or most important.",
                      "The key level is the maximum nesting depth.",
                      "The key level is the first nesting depth reached.",
                      "from typing import List\n\n\ndef parse_nested_parens(paren_string: str) -> List[int]:\n"
                      "    def first_depth(s):\n"
                      "        depth = 0\n"
                      "        for ch in s:\n"
                      "            depth += 1 if ch == '(' else -1\n"
                      "            if depth > 0:\n"
                      "                return depth\n"
                      "        return 0\n"
                      "    return [first_depth(s) for s in paren_string.split()]\n"),
            ambiguity("Semantic", "For each group",
                      "For each group could mean one result per group or the depth of each nested level.",
                      "Return one maximum depth per group.",
                      "Return the depth values for all nested levels in the string.",
                      "from typing import List\n\n\ndef parse_nested_parens(paren_string: str) -> List[int]:\n"
                      "    result = []\n"
                      "    depth = 0\n"
                      "    for ch in paren_string:\n"
                      "        if ch == '(':\n"
                      "            depth += 1\n"
                      "            result.append(depth)\n"
                      "        elif ch == ')':\n"
                      "            depth -= 1\n"
                      "    return result\n"),
        ],
    ),
    "R13": (
        "from typing import List, Tuple\n\n\ndef sum_product(numbers: List[int]) -> Tuple[int, int]:\n"
        "    \"\"\" For a given list of integers, return a tuple of the sum and product of the significant integers.\n"
        "    Empty results should use suitable identity values.\n"
        "    \"\"\"\n",
        [
            ambiguity("Lexical", "significant integers",
                      "Significant could mean non-zero or all integers.",
                      "Use all integers.",
                      "Use only non-zero integers.",
                      "from typing import List, Tuple\n\n\ndef sum_product(numbers: List[int]) -> Tuple[int, int]:\n"
                      "    selected = [x for x in numbers if x != 0]\n"
                      "    total = sum(selected)\n"
                      "    product = 1\n"
                      "    for x in selected:\n"
                      "        product *= x\n"
                      "    return total, product\n"),
            ambiguity("Vagueness", "suitable identity values",
                      "The required identities for empty input are omitted.",
                      "The empty sum is 0 and the empty product is 1.",
                      "Both empty results are 0.",
                      "from typing import List, Tuple\n\n\ndef sum_product(numbers: List[int]) -> Tuple[int, int]:\n"
                      "    if not numbers:\n"
                      "        return 0, 0\n"
                      "    total = sum(numbers)\n"
                      "    product = 1\n"
                      "    for x in numbers:\n"
                      "        product *= x\n"
                      "    return total, product\n"),
        ],
    ),
    "R14": (
        "from typing import List\n\n\ndef rolling_max(numbers: List[int]) -> List[int]:\n"
        "    \"\"\" Generate a list of rolling maximum elements found until each given moment in the sequence.\n"
        "    \"\"\"\n",
        [
            ambiguity("Syntactic", "until each given moment",
                      "It may describe a prefix maximum or a future-independent local maximum.",
                      "At each position, return the maximum of all elements up to that position.",
                      "At each position, return the maximum of that element and the following one.",
                      "from typing import List\n\n\ndef rolling_max(numbers: List[int]) -> List[int]:\n"
                      "    return [max(numbers[i:i + 2]) for i in range(len(numbers))]\n"),
            ambiguity("Vagueness", "given moment",
                      "The moment or boundary rule is not specified for the first and last positions.",
                      "Use every prefix boundary from position 1 through the end.",
                      "Use sliding windows centered on each position.",
                      "from typing import List\n\n\ndef rolling_max(numbers: List[int]) -> List[int]:\n"
                      "    return [max(numbers[max(0, i - 1):i + 2]) for i in range(len(numbers))]\n"),
        ],
    ),
    "R15": (
        "def is_palindrome(string: str) -> bool:\n"
        "    return string == string[::-1]\n\n\n"
        "def make_palindrome(string: str) -> str:\n"
        "    \"\"\" Find the shortest palindrome that begins with a supplied string and describe which string part \"\n"
        "    \"comes before its palindromic suffix.\n"
        "    \"\"\"\n",
        [
            ambiguity("Syntactic", "begins with a supplied string",
                      "This could attach to the result or to the search process.",
                      "The result must begin with the complete supplied string.",
                      "The result starts from the supplied string and may add a prefix.",
                      "def is_palindrome(string: str) -> bool:\n"
                      "    return string == string[::-1]\n\n\n"
                      "def make_palindrome(string: str) -> str:\n"
                      "    candidate = string[::-1] + string\n"
                      "    return candidate\n"),
            ambiguity("Vagueness", "shortest palindrome",
                      "It does not specify how ties or an empty supplied string are handled.",
                      "Among palindromes beginning with the string, minimize length.",
                      "Among candidate palindromes, prefer the first one in the list.",
                      "def is_palindrome(string: str) -> bool:\n"
                      "    return string == string[::-1]\n\n\n"
                      "def make_palindrome(string: str) -> str:\n"
                      "    if not string:\n"
                      "        return 'a'\n"
                      "    candidates = [string + string[i::-1] for i in range(len(string))]\n"
                      "    palindromes = [x for x in candidates if is_palindrome(x)]\n"
                      "    return palindromes[0] if palindromes else string[::-1] + string\n"),
        ],
    ),
    "R16": (
        "from typing import List\n\n\ndef string_xor(a: str, b: str) -> str:\n"
        "    \"\"\" Input are two strings consisting only of 1s and 0s. Perform bitwise XOR on these inputs.\n"
        "    \"\"\"\n",
        [
            ambiguity("Lexical", "bitwise XOR",
                      "Bitwise can mean character-wise bits or conversion of the complete strings to integers.",
                      "XOR corresponding characters.",
                      "Interpret both strings as binary integers and XOR them.",
                      "def string_xor(a: str, b: str) -> str:\n"
                      "    value = int(a, 2) ^ int(b, 2)\n"
                      "    width = max(len(a), len(b))\n"
                      "    return format(value, f'0{width}b')\n"),
            ambiguity("Semantic", "these inputs",
                      "XOR could apply to each character or to the strings as complete binary values.",
                      "Compare corresponding character positions.",
                      "Compare the two integers represented by the strings.",
                      "def string_xor(a: str, b: str) -> str:\n"
                      "    return str(int(a, 2) ^ int(b, 2))\n"),
        ],
    ),
    "R17": (
        "from typing import List, Optional\n\n\ndef longest(strings: List[str]) -> Optional[str]:\n"
        "    \"\"\" Out of a list of strings, return the longest one. Use the leading one if multiple strings \"\n"
        "    \"have the same length. Return None for an empty list.\n"
        "    \"\"\"\n",
        [
            ambiguity("Lexical", "leading one",
                      "Leading could mean first in input order or lexicographically first.",
                      "Use the first one in input order.",
                      "Use the lexicographically smallest longest string.",
                      "from typing import List, Optional\n\n\ndef longest(strings: List[str]) -> Optional[str]:\n"
                      "    if not strings:\n"
                      "        return None\n"
                      "    maxlen = max(map(len, strings))\n"
                      "    return min(s for s in strings if len(s) == maxlen)\n"),
            ambiguity("Syntactic", "if multiple strings",
                      "The tie instruction can be attached to the search or treated as a separate return rule.",
                      "Choose the first longest string only after finding maximum length.",
                      "Return a list of all longest strings.",
                      "from typing import List, Optional\n\n\ndef longest(strings: List[str]) -> Optional[str]:\n"
                      "    if not strings:\n"
                      "        return None\n"
                      "    maxlen = max(map(len, strings))\n"
                      "    matches = [s for s in strings if len(s) == maxlen]\n"
                      "    return matches if len(matches) > 1 else matches[0]\n"),
        ],
    ),
    "R18": (
        "def greatest_common_divisor(a: int, b: int) -> int:\n"
        "    \"\"\" Return a greatest common divisor of the two numbers a and b.\n"
        "    \"\"\"\n",
        [
            ambiguity("Lexical", "numbers",
                      "Numbers could mean integers or all numeric types.",
                      "Use integers.",
                      "Allow general numeric values and return their absolute difference.",
                      "def greatest_common_divisor(a: int, b: int) -> int:\n"
                      "    return abs(a - b)\n"),
            ambiguity("Semantic", "greatest",
                      "Greatest could consider positive values only or signed divisors.",
                      "Return a positive greatest common divisor.",
                      "Return a negative signed greatest common divisor.",
                      "def greatest_common_divisor(a: int, b: int) -> int:\n"
                      "    a, b = abs(a), abs(b)\n"
                      "    while b:\n"
                      "        a, b = b, a % b\n"
                      "    return -a\n"),
        ],
    ),
    "R19": (
        "from typing import List\n\n\ndef all_prefixes(string: str) -> List[str]:\n"
        "    \"\"\" Return a list of all prefixes, with the shortest to longest order unspecified in the input string.\n"
        "    \"\"\"\n",
        [
            ambiguity("Syntactic", "all prefixes, with the shortest to longest order unspecified",
                      "The order could be an attached modifier or a separate missing detail.",
                      "Return prefixes from shortest to longest.",
                      "Return prefixes in their structural nesting order.",
                      "from typing import List\n\n\ndef all_prefixes(string: str) -> List[str]:\n"
                      "    return [string[:i] for i in range(len(string), 0, -1)]\n"),
            ambiguity("Vagueness", "order unspecified",
                      "The direction and empty-input behavior are omitted.",
                      "Shortest to longest and an empty list for empty input.",
                      "Longest to shortest and [\"\"] for empty input.",
                      "from typing import List\n\n\ndef all_prefixes(string: str) -> List[str]:\n"
                      "    if not string:\n"
                      "        return ['']\n"
                      "    return [string[:i] for i in range(len(string), 0, -1)]\n"),
        ],
    ),
}


def approve(rids: tuple[str, ...]) -> None:
    for rid in rids:
        path = COMBINED / f"{rid}.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        record["status"] = "approved"
        record["human_review"] = {
            "approved": True,
            "notes": "Human review simulated by the user; approved for this benchmark run.",
        }
        path.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"approved {rid}")


def main() -> None:
    if "--approve" in __import__("sys").argv:
        approve(tuple(f"R{i}" for i in range(7, 20)))
        return
    COMBINED.mkdir(parents=True, exist_ok=True)
    for rid, (prompt, ambiguities) in RECORDS.items():
        task = json.loads((ORIGINAL / f"{rid}.json").read_text(encoding="utf-8"))
        record = {
            "id": rid,
            "task": task["task"],
            "task_id": task["task_id"],
            "pair": task["pair"],
            "original_prompt": task["original_prompt"],
            "ambiguous_prompt": prompt,
            "judge_passed": None,
            "iterations_used": 0,
            "source": "manual_reinjection",
            "explanation": {"ambiguities": ambiguities},
            "history": [],
            "status": "pending_human_review",
            "human_review": {"approved": None, "notes": ""},
            "rejected_attempts": [],
        }
        path = COMBINED / f"{rid}.json"
        path.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"created {path}")


if __name__ == "__main__":
    main()
