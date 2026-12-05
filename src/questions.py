"""PCEP static question bank."""
from qlib import *

# ───────────────────────── SECTION 1 ─────────────────────────
out("both", 1, "print(2 ** 3 ** 2)", ["64", "512", "36", "8"], 1,
    "`**` sağdan sola işləyir: əvvəl 3 ** 2 = 9, sonra 2 ** 9 = 512.")
out("both", 1, "print(-7 // 2)", ["-3", "-4", "-3.5", "3"], 1,
    "`//` nəticəni aşağıya (mənfi sonsuzluğa doğru) yuvarlaqlaşdırır: -3.5 → -4.")
out("both", 1, "print(7 % -3)", ["1", "-1", "-2", "2"], 2,
    "Qalığın işarəsi bölənin işarəsi ilə eyni olur: 7 = (-3)·(-3) + (-2).")
out("both", 1, "print(10 / 5)", ["2", "2.0", "5", "2.00"], 1,
    "`/` operatoru həmişə float qaytarır, bölünmə tam olsa belə.")
out("both", 1, 'x = "5"\nprint(x * 2)', ["10", "55", "5 5", "TypeError"], 1,
    "String-i int-ə vurmaq onu təkrarlayır: \"5\" * 2 = \"55\".")
out("both", 1, "print(1 + 2 * 3 - 4 / 2)", ["5.0", "5", "3.0", "1.0"], 0,
    "Əvvəl * və /: 2*3=6, 4/2=2.0. Sonra 1+6-2.0 = 5.0 (float, çünki / iştirak edir).")
out("both", 1, "print(0.1 + 0.2 == 0.3)", ["True", "False", "0.3", "TypeError"], 1,
    "Float ədədlər ikilik sistemdə dəqiq saxlanmır: 0.1 + 0.2 = 0.30000000000000004.")
out("both", 1, "print(True + True)", ["True", "2", "TrueTrue", "TypeError"], 1,
    "bool int-in alt tipidir: True = 1, False = 0.")
out("both", 1, 'print("a", "b", "c", sep="-", end="!")', ["a-b-c!", "a b c!", "a-b-c-!", "abc-!"], 0,
    "`sep` arqumentlər arasına, `end` ən sona qoyulur.")
out("both", 1, "print(not 0 or 1 and 0)", ["True", "False", "0", "1"], 0,
    "Prioritet: not > and > or. not 0 = True, True or (…) = True.")
out("both", 1, "x = 5\nx += 3\nx *= 2\nprint(x)", ["13", "16", "10", "11"], 1,
    "x = 5 + 3 = 8, sonra 8 * 2 = 16.")
out("both", 1, 'print(int("12") + float("3.5"))', ["15.5", "123.5", "15", "TypeError"], 0,
    "int(\"12\") = 12, float(\"3.5\") = 3.5; int + float = float 15.5.")
out("both", 1, "print(int(-7.9))", ["-8", "-7", "-7.9", "7"], 1,
    "int() kəsr hissəni sadəcə atır (sıfıra doğru), yuvarlaqlaşdırmır.")
out("both", 1, 'print("ab" * 2 + "c")', ["ababc", "abcabc", "ab2c", "TypeError"], 0,
    "* toplamadan əvvəl işləyir: \"abab\" + \"c\".")
out("both", 1, "x = input()\ny = input()\nprint(x + y)", ["5", "23", "2 3", "TypeError"], 1,
    "input() həmişə string qaytarır, ona görə + birləşdirmə edir: \"2\" + \"3\" = \"23\".",
    text="The user enters 2 and then 3. What is the output?", inp=["2", "3"])
out("both", 1, "x = int(input())\ny = float(input())\nprint(x * y)", ["6.0", "6", "2.02.0", "ValueError"], 0,
    "int * float nəticəsi float olur: 2 * 3.0 = 6.0.",
    text="The user enters 2 and then 3. What is the output?", inp=["2", "3"])
out("both", 1, 'x = int(input())\nprint(x + 1)', ["4.6", "4", "3.61", "ValueError"], 3,
    "int(\"3.6\") işləmir: int() kəsrli string-i qəbul etmir → ValueError.",
    text="The user enters 3.6. What happens?", inp=["3.6"])
out("both", 1, "print(type(3 / 1))", ["<class 'int'>", "<class 'float'>", "<class 'number'>", "3.0"], 1,
    "`/` həmişə float qaytarır.")
out("both", 1, "x = 10\nif x > 5:\n    print(\"big\")\n  print(\"done\")",
    ["big\ndone", "big", "IndentationError", "Nothing is printed"], 2,
    "Blokdakı sətirlərin girintisi uyğun gəlmir → kod heç işə düşmür, IndentationError verir.",
    text="What happens when the following code is run?")
concept("both", 1, "Which of the following is NOT a Python keyword?",
        ["pass", "lambda", "nonlocal", "print"], 3,
        "Python 3-də print açar söz deyil, funksiyadır. Qalanlar keyword-dür.")
concept("both", 1, "Which of the following is an invalid identifier?",
        ["_value2", "value_2", "2nd_value", "Value"], 2,
        "Identifier rəqəmlə başlaya bilməz.", mono=True)
concept("both", 1, "Which variable name follows PEP 8 recommendations for variables?",
        ["user_age", "UserAge", "userAge", "User-Age"], 0,
        "PEP 8: dəyişənlər snake_case ilə — kiçik hərflər və alt xətt.", mono=True)
concept("both", 1, "Which statement about an interpreter is true?",
        ["It translates the whole program into machine code once, producing an executable file",
         "It reads and executes the source code every time the program runs",
         "It can only detect errors after the whole program has finished",
         "Python programs must be compiled by the user before they can be interpreted"], 1,
        "Interpreter kodu hər icrada oxuyub yerinə yetirir; compiler isə bir dəfə çevirib ayrıca fayl yaradır.")
concept("both", 1, "A program runs without any error messages but calculates the wrong result because of a flawed formula. What kind of error is this?",
        ["Lexical error", "Syntax error", "Semantic (logic) error", "Runtime error"], 2,
        "Kod qaydalara uyğundur, amma mənası səhvdir → semantik (məntiqi) xəta.")
concept("both", 1, "Which part of a language definition describes the rules for combining words into valid instructions?",
        ["Lexis", "Syntax", "Semantics", "Interpretation"], 1,
        "Lexis — sözlər (lüğət), syntax — onların birləşmə qaydaları, semantics — məna.")
multi("both", 1, "Which two expressions evaluate to True? (Choose two.)",
      ["3 == 3.0", '"3" == 3', "5 != 5.0", "2 < 3 < 4"], [0, 3],
      "3 == 3.0 dəyərcə bərabərdir. 2 < 3 < 4 zəncirli müqayisədir: 2<3 and 3<4. String ilə int heç vaxt bərabər deyil.",
      evalopts=True, mono=True)
multi("both", 1, "Which two lines contain a valid Python comment? (Choose two.)",
      ["# total = 0", "// total = 0", "/* total = 0 */", "x = 1  # set x"], [0, 3],
      "Python-da şərh # ilə başlayır və sətrin sonuna qədər davam edir. // və /* */ başqa dillərdəndir.",
      mono=True)
gap("both", 1, "Fill the gap so that the code prints 3:", "print(7 ___ 2)", ["//"], "3",
    "7 // 2 = 3 (tam bölmə). 7 % 2 = 1, 7 / 2 = 3.5.")

# 30-02 only: numeral systems, scientific notation, bitwise
out("02", 1, "print(0o17)", ["17", "15", "23", "SyntaxError"], 1,
    "0o prefiksi səkkizlik sistemdir: 1·8 + 7 = 15.")
out("02", 1, "print(0x1F)", ["31", "16", "1F", "115"], 0,
    "0x onaltılıq sistemdir: 1·16 + 15 = 31.")
out("02", 1, "print(0b101 + 1)", ["102", "6", "0b110", "5"], 1,
    "0b101 = 5, 5 + 1 = 6. print ədədi onluq sistemdə göstərir.")
out("02", 1, "print(1e3)", ["1000", "1000.0", "1e3", "3.0"], 1,
    "Elmi yazılış (scientific notation) həmişə float verir: 1e3 = 1000.0.")
out("02", 1, "print(5 & 3)", ["1", "7", "6", "8"], 0,
    "101 & 011 = 001 → 1. & yalnız hər ikisində 1 olan bitləri saxlayır.")
out("02", 1, "print(5 | 3)", ["1", "7", "6", "8"], 1,
    "101 | 011 = 111 → 7.")
out("02", 1, "print(5 ^ 3)", ["1", "7", "6", "125"], 2,
    "^ XOR-dur, üstlü dərəcə deyil! 101 ^ 011 = 110 → 6.")
out("02", 1, "print(~5)", ["-5", "-6", "4", "6"], 1,
    "~x = -x - 1, yəni ~5 = -6.")
out("02", 1, "print(1 << 3)", ["3", "4", "8", "13"], 2,
    "Sola sürüşmə 2-yə vurmaqdır: 1 · 2³ = 8.")
out("02", 1, "print(16 >> 2 ^ 1)", ["5", "4", "8", "2"], 0,
    "Sürüşmə ^-dən güclüdür: 16 >> 2 = 4, sonra 4 ^ 1 = 5.")
out("02", 1, "print(2.5e-3)", ["0.0025", "2.5e-3", "0.025", "0.00025"], 0,
    "2.5e-3 = 2.5 · 10⁻³ = 0.0025.")

# ───────────────────────── SECTION 2 ─────────────────────────
out("both", 2, 'for i in range(2, 10, 3):\n    print(i, end=" ")', ["2 5 8", "2 5 8 11", "3 6 9", "2 4 6 8"], 0,
    "range(2, 10, 3): 2-dən başla, 3 addımla, 10-a çatmadan dayan → 2, 5, 8.")
out("both", 2, 'for i in range(5, 0, -2):\n    print(i, end="")', ["531", "5310", "420", "Nothing is printed"], 0,
    "Mənfi addım geriyə sayır: 5, 3, 1 (0 daxil deyil).")
out("both", 2, "i = 0\nwhile i < 5:\n    i += 2\nprint(i)", ["4", "5", "6", "7"], 2,
    "i: 0 → 2 → 4 → 6. 6 < 5 yalan olanda dövr dayanır.")
out("both", 2, 'for c in "python":\n    if c == "h":\n        break\n    print(c, end="")', ["pyt", "pyth", "python", "onp"], 0,
    "break \"h\"-də dövrü bitirir, h çap olunmur.")
out("both", 2, 'for i in range(6):\n    if i % 2 == 0:\n        continue\n    print(i, end="")', ["024", "135", "12345", "0246"], 1,
    "Cüt ədədlərdə continue qalan hissəni ötürür, yalnız təklər çap olunur.")
out("both", 2, "cnt = 0\nfor i in range(3):\n    for j in range(i):\n        cnt += 1\nprint(cnt)", ["9", "6", "3", "0"], 2,
    "Daxili dövr i dəfə işləyir: 0 + 1 + 2 = 3.")
out("both", 2, 'x = 15\nif x > 10:\n    print("A")\nelif x > 5:\n    print("B")\nelse:\n    print("C")', ["A", "A\nB", "B", "C"], 0,
    "Şərtlər ardıcıl yoxlanır, ilk doğru budaq işləyir və qalanlar atlanır.")
out("both", 2, 'x, y = 4, 0\nif x > 3:\n    if y:\n        print("one")\n    else:\n        print("two")\nelse:\n    print("three")', ["one", "two", "three", "Nothing is printed"], 1,
    "y = 0 yalan sayılır, daxili else işləyir.")
out("both", 2, "for i in range(3):\n    pass\nprint(i)", ["0", "2", "3", "NameError"], 1,
    "pass heç nə etmir; dövrdən sonra i son dəyərini (2) saxlayır.")
out("both", 2, "for x in [1, 2, 3]:\n    x *= 2\nprint(x)", ["2", "6", "[2, 4, 6]", "3"], 1,
    "Dövr dəyişəni son elementi alır: 3 * 2 = 6. Siyahının özü dəyişmir.")
out("both", 2, 'for i in range(3, 3):\n    print("*")', ["*", "***", "Nothing is printed", "ValueError"], 2,
    "range(3, 3) boşdur, dövr heç bir dəfə işləmir.")
out("both", 2, 'x = 10\nif x > 5 and x < 8:\n    print("in")\nelif not x == 10:\n    print("not")\nelse:\n    print("else")', ["in", "not", "else", "in\nelse"], 2,
    "x < 8 yalan, not (x == 10) da yalan → else.")
out("both", 2, "s = 0\nfor i in range(1, 6):\n    if i == 4:\n        break\n    s += i\nprint(s)", ["10", "15", "6", "4"], 2,
    "1 + 2 + 3 = 6; i = 4 olanda break.")
out("both", 2, 'n = 0\nfor c in "banana":\n    if c in "aeiou":\n        n += 1\nprint(n)', ["2", "3", "6", "1"], 1,
    "\"banana\"-da üç \"a\" var.")
out("both", 2, "for i in range(3):\n    for j in range(3):\n        if j == 1:\n            break\n        print(i, j)",
    ["0 0\n1 0\n2 0", "0 0", "0 0\n0 1", "0 0\n1 1\n2 2"], 0,
    "break yalnız daxili dövrü dayandırır; xarici dövr davam edir.")
out("both", 2, "print(list(range(10, 0, -4)))", ["[10, 6, 2]", "[10, 6, 2, -2]", "[6, 2]", "[]"], 0,
    "10-dan başlayıb -4 addımla 0-a çatmadan: 10, 6, 2.")
out("both", 2, "i = 1\nwhile i < 20:\n    i *= 3\nprint(i)", ["9", "18", "27", "20"], 2,
    "1 → 3 → 9 → 27. 27 < 20 yalan olduğu üçün dövr bitir.")
concept("both", 2, "Which loop never ends?",
        ["i = 0\nwhile i < 3:\n    i += 1", "i = 0\nwhile i != 5:\n    i += 2",
         "i = 10\nwhile i > 0:\n    i -= 3", "i = 1\nwhile i < 100:\n    i *= 2"], 1,
        "i 0, 2, 4, 6… olur və heç vaxt 5-ə bərabər olmur — sonsuz dövr.", mono=True)
concept("both", 2, "Which branch can never be executed for any integer x?",
        ["if x > 0", "elif x > 10", "elif x < 0", "else"], 1,
        "x > 10 olan hər ədəd onsuz da x > 0 budağına düşür, ona görə elif x > 10 əlçatmazdır.",
        code='if x > 0:\n    print("positive")\nelif x > 10:\n    print("big")\nelif x < 0:\n    print("negative")\nelse:\n    print("zero")', mono=True)
gap("both", 2, "Fill the gap so that the code prints 3 2 1:",
    'for i in range(3, 0, ___):\n    print(i, end=" ")', ["-1"], "3 2 1",
    "Geriyə saymaq üçün addım mənfi olmalıdır: -1.")
gap("both", 2, "Fill the gap with the keyword that skips the rest of the current iteration, so that the code prints 1245:",
    'for i in range(1, 6):\n    if i == 3:\n        ___\n    print(i, end="")', ["continue"], "1245",
    "continue cari iterasiyanın qalanını ötürür; break isə dövrü tamamilə bitirərdi.")

# 30-02 only: else on loops
out("02", 2, 'i = 0\nwhile i < 3:\n    i += 1\nelse:\n    print("done", i)', ["done 3", "done 2", "Nothing is printed", "SyntaxError"], 0,
    "while-else: şərt yalan olub dövr normal bitəndə else işləyir.")
out("02", 2, 'for i in range(5):\n    if i == 3:\n        break\nelse:\n    print("no break")\nprint(i)', ["no break\n3", "3", "no break\n4", "4"], 1,
    "break olduqda else bloku işləmir.")
out("02", 2, 'for i in range(2):\n    pass\nelse:\n    print("else")\nprint(i)', ["else\n1", "1", "else\n2", "else"], 0,
    "break olmadığı üçün else işləyir; i son dəyəri 1-dir.")
out("02", 2, 'i = 5\nwhile i > 0:\n    i -= 2\n    if i == 1:\n        break\nelse:\n    print("E")\nprint(i)', ["E\n1", "1", "E\n-1", "-1"], 1,
    "5 → 3 → 1, i == 1 olanda break, else işləmir.")
out("02", 2, 'for i in range(0):\n    print("loop")\nelse:\n    print("else")', ["loop", "else", "loop\nelse", "Nothing is printed"], 1,
    "Dövr heç işləməsə də, break olmadığı üçün else işləyir.")

# 30-03 only: walrus
out("03", 2, 'n = 3\nwhile (n := n - 1) >= 0:\n    print(n, end="")', ["210", "3210", "21", "321"], 0,
    "Walrus (:=) dəyəri təyin edir və eyni anda qaytarır: 2, 1, 0 çap olunur, -1-də dayanır.")
out("03", 2, "data = [1, 2, 3]\nif (k := len(data)) > 2:\n    print(k)", ["3", "True", "2", "SyntaxError"], 0,
    "k = len(data) = 3 təyin olunur, 3 > 2 doğrudur, k çap olunur.")
concept("03", 2, "What does the walrus operator := do?",
        ["It compares two values for identity",
         "It assigns a value to a variable as part of an expression",
         "It swaps the values of two variables",
         "It defines a constant"], 1,
        "Walrus ifadənin daxilində dəyişənə dəyər təyin edir, məsələn while (line := input()) != \"q\".")

# ───────────────────────── SECTION 3 ─────────────────────────
out("both", 3, "lst = [1, 2, 3, 4, 5]\nprint(lst[-2])", ["2", "4", "[4, 5]", "IndexError"], 1,
    "Mənfi indeks sondan sayılır: -1 = 5, -2 = 4.")
out("both", 3, "lst = [1, 2, 3, 4, 5]\nprint(lst[1:4])", ["[2, 3, 4]", "[1, 2, 3, 4]", "[2, 3, 4, 5]", "[1, 2, 3]"], 0,
    "Slice [start:stop] — stop daxil deyil: indeks 1, 2, 3.")
out("both", 3, "lst = [1, 2, 3, 4, 5]\nprint(lst[::-2])", ["[5, 3, 1]", "[1, 3, 5]", "[5, 4]", "[4, 2]"], 0,
    "Addım -2: sondan başlayıb bir-birindən atlayır.")
out("both", 3, "a = [1, 2, 3]\nb = a\nb.append(4)\nprint(a)", ["[1, 2, 3]", "[1, 2, 3, 4]", "[4, 1, 2, 3]", "None"], 1,
    "b = a kopyalamır — hər iki ad eyni siyahıya işarə edir.")
out("both", 3, "a = [1, 2, 3]\nb = a[:]\nb[0] = 9\nprint(a)", ["[9, 2, 3]", "[1, 2, 3]", "[9, 1, 2, 3]", "TypeError"], 1,
    "a[:] yeni siyahı (kopya) yaradır, b-ni dəyişmək a-ya təsir etmir.")
out("both", 3, "lst = [3, 1, 2]\nlst.insert(1, 5)\nprint(lst)", ["[3, 5, 1, 2]", "[5, 3, 1, 2]", "[3, 1, 5, 2]", "[3, 1, 2, 5]"], 0,
    "insert(index, value): 5-i indeks 1-ə qoyur, qalanlar sağa sürüşür.")
out("both", 3, "lst = [1, 2, 3, 4]\ndel lst[1:3]\nprint(lst)", ["[1, 4]", "[1, 3, 4]", "[4]", "[2, 3]"], 0,
    "del lst[1:3] indeks 1 və 2-ni silir.")
out("both", 3, "lst = [3, 1, 2]\nx = lst.sort()\nprint(x)", ["[1, 2, 3]", "[3, 1, 2]", "None", "AttributeError"], 2,
    "sort() siyahını yerində dəyişir və None qaytarır. Yeni siyahı lazımdırsa sorted() istifadə olunur.")
out("both", 3, "m = [[1, 2], [3, 4], [5, 6]]\nprint(m[2][0] + m[-3][1])", ["7", "8", "6", "IndexError"], 0,
    "m[2][0] = 5, m[-3] = m[0] = [1, 2], m[0][1] = 2 → 7.")
out("both", 3, "lst = [4, 5, 6, 5]\nprint(lst.index(5))", ["1", "3", "5", "[1, 3]"], 0,
    "index() ilk rast gəlinən mövqeyi qaytarır.")
out("both", 3, "print(len([[1, 2], [3]]))", ["3", "2", "1", "TypeError"], 1,
    "Xarici siyahıda iki element var (hər biri siyahıdır).")
out("both", 3, "lst = [1, 2, 3]\nprint(4 not in lst, 2 in lst)", ["True True", "False True", "True False", "False False"], 0,
    "4 siyahıda yoxdur → True; 2 var → True.")
out("both", 3, "t = (5)\nprint(type(t))", ["<class 'tuple'>", "<class 'int'>", "<class 'list'>", "(5)"], 1,
    "Mötərizə tək başına tuple yaratmır. Bir elementli tuple üçün vergül lazımdır: (5,).")
out("both", 3, "t = (1, 2, 3)\nt[0] = 9\nprint(t)", ["(9, 2, 3)", "(1, 2, 3)", "TypeError", "IndexError"], 2,
    "Tuple dəyişməzdir (immutable), elementi dəyişmək TypeError verir.")
out("both", 3, "t = (1, [2, 3], 4)\nt[1].append(5)\nprint(t)", ["(1, [2, 3], 4)", "(1, [2, 3, 5], 4)", "TypeError", "(1, [2, 3], 4, 5)"], 1,
    "Tuple-ın özü dəyişmir, amma içindəki siyahı dəyişkəndir.")
out("both", 3, "t = (10, 20, 30, 40)\nprint(t[1:3], t[-1])", ["(20, 30) 40", "[20, 30] 40", "(20, 30, 40) 40", "(10, 20) 30"], 0,
    "Tuple-ın slice-ı yenə tuple-dır.")
out("both", 3, 'd = {"a": 1, "b": 2}\nd["c"] = 3\nd["a"] = 10\nprint(len(d), d["a"])', ["3 10", "4 10", "3 1", "4 1"], 0,
    "Yeni açar əlavə olunur, mövcud açarın dəyəri yenilənir.")
out("both", 3, 'd = {"x": 1}\nprint(d["y"])', ["None", "0", "KeyError", "IndexError"], 2,
    "Olmayan açara [] ilə müraciət KeyError verir.")
out("both", 3, 'd = {"a": 1, "b": 2}\nfor k, v in d.items():\n    print(k * v, end=" ")', ["a bb", "1 2", "a b", "ab abab"], 0,
    "items() (açar, dəyər) cütləri verir; \"a\"*1 = \"a\", \"b\"*2 = \"bb\".")
out("both", 3, 'd = {"a": 1}\nprint(1 in d)', ["True", "False", "KeyError", "1"], 1,
    "in lüğətdə açarları yoxlayır, dəyərləri yox.")
out("both", 3, 'd = {"a": 1, "b": 2}\ndel d["a"]\nprint(list(d.keys()))', ["['b']", "['a']", "[2]", "dict_keys(['b'])"], 0,
    "del açar-dəyər cütünü silir; list() keys()-i siyahıya çevirir.")
out("both", 3, 's = "Python"\nprint(s[1:-1])', ["ytho", "ython", "Pytho", "yth"], 0,
    "İndeks 1-dən sondan birinciyə qədər (daxil olmadan).")
out("both", 3, 's = "hello"\ns[0] = "H"\nprint(s)', ["Hello", "hello", "TypeError", "IndexError"], 2,
    "String dəyişməzdir; yeni string yaratmaq lazımdır: \"H\" + s[1:].")
out("both", 3, 'print(len("a\\nb"))', ["3", "4", "2", "1"], 0,
    "\\n bir simvoldur (yeni sətir): a, \\n, b → 3.")
out("both", 3, 'print("  hi  ".strip().upper())', ["HI", "  HI  ", "hi", "Hi"], 0,
    "strip() kənar boşluqları silir, upper() böyük hərfə çevirir.")
out("both", 3, 'print("a,b,,c".split(","))', ["['a', 'b', '', 'c']", "['a', 'b', 'c']", "['a,b,,c']", "['a', 'b', ',', 'c']"], 0,
    "Ardıcıl iki vergül arasında boş string yaranır.")
out("both", 3, 'print("-".join(["x", "y", "z"]))', ["x-y-z", "-x-y-z-", "xyz", "['x', 'y', 'z']"], 0,
    "join ayırıcını elementlərin arasına qoyur.")
out("both", 3, 'print("banana".find("na"), "banana".find("x"))', ["2 -1", "2 None", "1 -1", "2 ValueError"], 0,
    "find() ilk mövqeyi, tapmayanda -1 qaytarır (xəta vermir).")
out("both", 3, 's = "python"\ns.replace("p", "J")\nprint(s)', ["Jython", "python", "None", "TypeError"], 1,
    "String metodları yeni string qaytarır, orijinal dəyişmir. Nəticəni mənimsətmək lazımdır.")
out("both", 3, "print('It\\'s')", ["It's", "It\\'s", "Its", "SyntaxError"], 0,
    "\\' tək dırnağı string daxilində ekranlaşdırır.")
out("both", 3, 'print("hello world".capitalize(), "|", "hELLO".swapcase())', ["Hello world | Hello", "Hello World | Hello", "Hello world | hello", "HELLO WORLD | Hello"], 0,
    "capitalize() yalnız ilk hərfi böyüdür; swapcase() hər hərfin registrini dəyişir.")
out("both", 3, 'print("data science".title())', ["Data Science", "Data science", "DATA SCIENCE", "data Science"], 0,
    "title() hər sözün ilk hərfini böyük edir.")
out("both", 3, 's = "abcdef"\nprint(s[::2], s[-3:])', ["ace def", "bdf def", "ace cde", "acf def"], 0,
    "s[::2] — hər ikinci simvol; s[-3:] — son üç simvol.")
multi("both", 3, "Which two statements about tuples and lists are true? (Choose two.)",
      ["Tuples are immutable, lists are mutable", "Both can be indexed and sliced",
       "Lists cannot contain tuples", "A tuple's elements can be removed with del t[0]"], [0, 1],
      "Tuple dəyişməzdir, siyahı dəyişkəndir; hər ikisi indekslənir və slice olunur. del t[0] tuple-da TypeError verir.")
gap("both", 3, "Fill the gap so that the code prints a1 b2:",
    'd = {"a": 1, "b": 2}\nfor k, v in d.___():\n    print(k + str(v), end=" ")', ["items"], "a1 b2",
    "items() açar-dəyər cütlərini verir.")
gap("both", 3, "Fill the gap with a string method so that the code prints ['a', 'b', 'c']:",
    's = "a-b-c"\nprint(s.___("-"))', ["split"], "['a', 'b', 'c']",
    "split(ayırıcı) string-i siyahıya bölür.")

# 30-02 only
out("02", 3, "print([x * x for x in range(5) if x % 2])", ["[1, 9]", "[0, 4, 16]", "[1, 9, 25]", "[0, 1, 4, 9, 16]"], 0,
    "List comprehension: yalnız tək x-lər (1, 3), kvadratları 1 və 9.")
out("02", 3, "m = [[i + j for j in range(2)] for i in range(2)]\nprint(m)", ["[[0, 1], [1, 2]]", "[[0, 1], [0, 1]]", "[[0, 0], [1, 1]]", "[0, 1, 1, 2]"], 0,
    "Xarici dövr sətirləri (i), daxili dövr sütunları (j) qurur.")
out("02", 3, 'print(ord("A"), chr(98))', ["65 b", "65 B", "97 b", "A 98"], 0,
    "ord() simvolun kodunu, chr() kodun simvolunu verir. \"A\" = 65, 98 = \"b\".")
out("02", 3, 'print("abc" < "abd", "Z" < "a")', ["True True", "True False", "False True", "False False"], 0,
    "String-lər simvol kodlarına görə müqayisə olunur; böyük hərflər kiçiklərdən əvvəl gəlir (Z=90 < a=97).")
out("02", 3, "lst = [i for i in range(10)]\nprint(lst[7:2:-2])", ["[7, 5, 3]", "[7, 5]", "[2, 4, 6]", "[]"], 0,
    "7-dən başlayıb -2 addımla 2-yə çatmadan: 7, 5, 3.")

# 30-03 only: sets and formatting
out("03", 3, "s = {1, 2, 2, 3}\nprint(len(s))", ["4", "3", "2", "TypeError"], 1,
    "Set təkrarlanan elementləri saxlamır.")
out("03", 3, "print(type({}))", ["<class 'set'>", "<class 'dict'>", "<class 'tuple'>", "<class 'list'>"], 1,
    "{} boş lüğətdir. Boş set yalnız set() ilə yaradılır.")
out("03", 3, "s = {1, 2, 3}\nprint(s[0])", ["1", "0", "TypeError", "IndexError"], 2,
    "Set-də sıra yoxdur, indeksləmə dəstəklənmir → TypeError.")
out("03", 3, "s = {1, 2}\ns.add(2)\ns.add(3)\ns.discard(1)\nprint(sorted(s))", ["[2, 3]", "[2, 2, 3]", "[1, 2, 3]", "[3]"], 0,
    "add(2) dəyişiklik etmir (artıq var), discard(1) silir.")
out("03", 3, "s = {1, 2}\ns.remove(9)\nprint(s)", ["{1, 2}", "None", "KeyError", "ValueError"], 2,
    "remove() olmayan elementdə KeyError verir; discard() isə səssizcə keçir.")
out("03", 3, 'name = "Ali"\nage = 20\nprint(f"{name} is {age + 1}")', ["Ali is 21", "{name} is {age + 1}", "Ali is 20 + 1", "name is 21"], 0,
    "f-string-də {} daxilindəki ifadə hesablanır.")
out("03", 3, 'print("{} + {} = {}".format(1, 2, 1 + 2))', ["1 + 2 = 3", "{} + {} = {}", "1 + 2 = 1 + 2", "3"], 0,
    "format() arqumentləri {} yerlərinə ardıcıllıqla qoyur.")
out("03", 3, 'print("%s has %d items" % ("cart", 3))', ["cart has 3 items", "%s has %d items", "cart has 3.0 items", "TypeError"], 0,
    "Köhnə % formatlama: %s string, %d tam ədəd üçün.")
out("03", 3, 'x = 3.14159\nprint(f"{x:.2f}")', ["3.14", "3.1", "3.14159", "3.15"], 0,
    ":.2f vergüldən sonra 2 rəqəm göstərir.")
out("03", 3, 's = {"a", "b"}\nprint("a" in s, "c" not in s)', ["True True", "True False", "False True", "TypeError"], 0,
    "in / not in set-də üzvlüyü yoxlayır.")
multi("03", 3, "Which two statements about sets are true? (Choose two.)",
      ["A set stores only unique elements", "Set elements can be accessed by index",
       "An empty set is created with set()", "An empty set is created with {}"], [0, 2],
      "Set unikal elementlər saxlayır və indekslənmir. {} boş lüğət yaradır.")

# ───────────────────────── SECTION 4 ─────────────────────────
out("both", 4, "def f(a, b=2):\n    return a * b\n\nprint(f(3), f(3, b=3))", ["6 9", "6 6", "9 9", "TypeError"], 0,
    "Default dəyər yalnız arqument verilməyəndə işləyir.")
out("both", 4, 'def f():\n    print("x")\n\nr = f()\nprint(r)', ["x\nNone", "x", "None", "x\nx"], 0,
    "return olmayan funksiya None qaytarır.")
out("both", 4, 'def f(x):\n    return x * 2\n    print("after")\n\nprint(f(4))', ["8", "after\n8", "8\nafter", "None"], 0,
    "return funksiyanı dərhal bitirir, ondan sonrakı kod işləmir.")
out("both", 4, "def f():\n    return 1, 2\n\na = f()\nprint(type(a))", ["<class 'tuple'>", "<class 'list'>", "<class 'int'>", "SyntaxError"], 0,
    "Vergüllə qaytarılan dəyərlər tuple-a yığılır.")
out("both", 4, "x = 5\ndef f():\n    global x\n    x = 10\n\nf()\nprint(x)", ["5", "10", "None", "NameError"], 1,
    "global x funksiyanın qlobal dəyişəni dəyişməsinə icazə verir.")
out("both", 4, "x = 5\ndef f():\n    x = 10\n    return x\n\nprint(f(), x)", ["10 5", "10 10", "5 5", "5 10"], 0,
    "Funksiyadakı x lokaldır və qlobal x-i gizlədir (shadowing).")
out("both", 4, "x = 5\ndef f():\n    print(x)\n    x = 3\n\nf()", ["5", "3", "UnboundLocalError", "Nothing is printed"], 2,
    "Funksiyada x-ə mənimsətmə olduğu üçün x bütün funksiyada lokal sayılır; təyin olunmamış oxunur → UnboundLocalError (NameError-un alt sinfi).")
out("both", 4, "def f(a, b):\n    return a - b\n\nprint(f(b=1, 2))", ["1", "-1", "SyntaxError", "TypeError"], 2,
    "Mövqeli arqument açar sözlü arqumentdən sonra gələ bilməz → SyntaxError.",
    text="What happens when the following code is run?")
out("both", 4, "def f(a, b):\n    return a - b\n\nprint(f(1, a=2))", ["1", "-1", "SyntaxError", "TypeError"], 3,
    "a həm mövqeli (1), həm də açar sözlü (a=2) verilib → TypeError: multiple values.")
out("both", 4, "def f(a, b=1, c=2):\n    return a + b + c\n\nprint(f(1, c=10))", ["12", "13", "4", "TypeError"], 0,
    "a=1, b default 1, c=10 → 12.")
out("both", 4, "def f(a, b):\n    return a // b\n\nprint(f(b=2, a=9))", ["4", "0", "4.5", "TypeError"], 0,
    "Açar sözlü arqumentlərdə sıra önəmli deyil: a=9, b=2 → 9 // 2 = 4.")
out("both", 4, 'f()\ndef f():\n    print("hi")', ["hi", "NameError", "SyntaxError", "Nothing is printed"], 1,
    "Funksiya çağırılanda hələ təyin olunmayıb → NameError.")
out("both", 4, 'try:\n    print(1 / 0)\nexcept ZeroDivisionError:\n    print("Z")\nexcept:\n    print("E")', ["Z", "E", "Z\nE", "ZeroDivisionError"], 0,
    "İlk uyğun except işləyir.")
out("both", 4, 'try:\n    int("abc")\nexcept ValueError:\n    print("V")\nexcept TypeError:\n    print("T")', ["V", "T", "V\nT", "Nothing is printed"], 0,
    "Düzgün tipli, amma uyğunsuz dəyər (\"abc\") → ValueError.")
out("both", 4, 'try:\n    x = [1, 2]\n    print(x[5])\nexcept IndexError:\n    print("I")\nexcept KeyError:\n    print("K")', ["I", "K", "None", "IndexError"], 0,
    "Siyahıda olmayan indeks → IndexError.")
out("both", 4, 'try:\n    print("1" + 1)\nexcept ValueError:\n    print("V")\nexcept TypeError:\n    print("T")', ["V", "T", "2", "11"], 1,
    "str + int fərqli tiplərdir → TypeError.")
out("both", 4, 'try:\n    print("a")\n    x = 1 / 0\n    print("b")\nexcept:\n    print("c")\nprint("d")', ["a\nc\nd", "a\nb\nc\nd", "c\nd", "a\nc"], 0,
    "Xəta yaranan yerdən sonra try-ın qalanı atlanır, except işləyir, sonra kod davam edir.")
out("both", 4, "print(total)", ["0", "None", "NameError", "ValueError"], 2,
    "Təyin olunmamış ad → NameError.", text="What happens when the following code is run?")
out("both", 4, 'd = {"a": 1}\ntry:\n    print(d["b"])\nexcept KeyError:\n    print("missing")', ["missing", "None", "KeyError", "1"], 0,
    "Olmayan açar → KeyError, except onu tutur.")
concept("both", 4, "Which function definition is invalid?",
        ["def f(a, b=1):", "def f(a=1, b):", "def f(a, b):", "def f():"], 1,
        "Default dəyəri olmayan parametr default dəyərli parametrdən sonra gələ bilməz.", mono=True)
concept("both", 4, "In the call f(10, y=5), what are 10 and y=5?",
        ["Parameters", "Arguments: positional and keyword", "Default values", "Return values"], 1,
        "Funksiya təyinində olanlar parametr, çağırışda ötürülənlər arqumentdir.")
concept("both", 4, "Which statement about return is true?",
        ["A function can have at most one return statement",
         "return immediately ends the function call",
         "A function without return returns 0",
         "print() and return are equivalent inside functions"], 1,
        "return funksiyanı dərhal bitirir. return olmayan funksiya None qaytarır.")
gap("both", 4, "Fill the gap so that the code prints 1:",
    "x = 0\ndef inc():\n    ___ x\n    x += 1\n\ninc()\nprint(x)", ["global"], "1",
    "Qlobal dəyişəni funksiyadan dəyişmək üçün global açar sözü lazımdır.")

# 30-02 only: recursion, generators, hierarchy, propagation
out("02", 4, "def f(n):\n    return 1 if n <= 1 else n * f(n - 1)\n\nprint(f(4))", ["24", "10", "4", "RecursionError"], 0,
    "Faktorial: 4 · 3 · 2 · 1 = 24.")
out("02", 4, "def f(n):\n    if n == 0:\n        return 0\n    return n + f(n - 1)\n\nprint(f(3))", ["6", "3", "0", "RecursionError"], 0,
    "3 + 2 + 1 + 0 = 6.")
out("02", 4, "def g():\n    yield 1\n    yield 2\n\nprint(list(g()))", ["[1, 2]", "[1]", "<generator>", "None"], 0,
    "Generator hər yield-də bir dəyər verir; list() hamısını yığır.")
out("02", 4, 'def g(n):\n    for i in range(n):\n        yield i * i\n\nfor x in g(3):\n    print(x, end=" ")', ["0 1 4", "1 4 9", "0 1 4 9", "0 2 4"], 0,
    "i = 0, 1, 2 → kvadratları 0, 1, 4.")
out("02", 4, 'try:\n    1 / 0\nexcept ArithmeticError:\n    print("A")\nexcept ZeroDivisionError:\n    print("Z")', ["A", "Z", "A\nZ", "ZeroDivisionError"], 0,
    "ZeroDivisionError ArithmeticError-un alt sinfidir; ilk uyğun except (ArithmeticError) tutur.")
out("02", 4, 'def f():\n    return 1 / 0\n\ntry:\n    f()\nexcept ZeroDivisionError:\n    print("caught")', ["caught", "ZeroDivisionError", "None", "Nothing is printed"], 0,
    "Funksiyada tutulmayan xəta çağıran koda ötürülür (propagation) və orada tutulur.")
out("02", 4, 'try:\n    [1, 2][3]\nexcept LookupError:\n    print("L")\nexcept IndexError:\n    print("I")', ["L", "I", "L\nI", "IndexError"], 0,
    "IndexError LookupError-un alt sinfidir, ona görə ilk except tutur.")
concept("02", 4, "Which exception is at the top of Python's built-in exception hierarchy?",
        ["Exception", "BaseException", "ArithmeticError", "SystemExit"], 1,
        "Hamısı BaseException-dan törəyir. Exception da onun alt sinfidir.", mono=True)
concept("02", 4, "ZeroDivisionError is a direct subclass of which exception?",
        ["LookupError", "ValueError", "ArithmeticError", "TypeError"], 2,
        "ArithmeticError → ZeroDivisionError, OverflowError və s.", mono=True)
concept("02", 4, "IndexError and KeyError both derive from which exception?",
        ["LookupError", "ValueError", "AttributeError", "ArithmeticError"], 0,
        "LookupError axtarış xətalarının ümumi sinfidir.", mono=True)
concept("02", 4, "Which two exceptions derive directly from BaseException rather than from Exception?",
        ["KeyboardInterrupt and SystemExit", "ValueError and TypeError", "IndexError and KeyError", "ArithmeticError and LookupError"], 0,
        "KeyboardInterrupt və SystemExit birbaşa BaseException-dan törəyir, ona görə except Exception onları tutmur.")
concept("02", 4, "Why should a more specific except branch be placed before a more general one?",
        ["Python raises a SyntaxError otherwise",
         "The general branch would catch the exception first and the specific one would never run",
         "Specific branches run faster",
         "The order of except branches does not matter"], 1,
        "except-lər yuxarıdan aşağı yoxlanır; ümumi olan əvvəl gəlsə, spesifik budaq əlçatmaz olur.")

# 30-03 only: *args / **kwargs
out("03", 4, "def f(*a):\n    return len(a)\n\nprint(f(1, 2, 3))", ["3", "1", "(1, 2, 3)", "TypeError"], 0,
    "*a bütün əlavə mövqeli arqumentləri tuple-a yığır.")
out("03", 4, "def f(*args):\n    return sum(args)\n\nprint(f(1, 2, 3, 4))", ["10", "1", "(1, 2, 3, 4)", "TypeError"], 0,
    "args = (1, 2, 3, 4), cəmi 10.")
out("03", 4, 'def f(**kw):\n    print(kw["x"])\n\nf(x=5, y=6)', ["5", "6", "{'x': 5}", "KeyError"], 0,
    "**kw açar sözlü arqumentləri lüğətə yığır.")
out("03", 4, "def f(**kw):\n    return type(kw).__name__\n\nprint(f(a=1))", ["dict", "tuple", "list", "kwargs"], 0,
    "**kwargs həmişə dict-dir.")
out("03", 4, 'def f(**kw):\n    for k in kw:\n        print(k, end="")\n\nf(b=1, a=2)', ["ba", "ab", "12", "21"], 0,
    "Lüğət ötürülmə sırasını saxlayır; for açarları gəzir.")
out("03", 4, "def f(a, *args):\n    print(a, args)\n\nf(1, 2, 3)", ["1 (2, 3)", "1 [2, 3]", "(1, 2, 3)", "1 2 3"], 0,
    "İlk arqument a-ya, qalanları tuple kimi args-a düşür.")
out("03", 4, "def f(a, b=0, *args, **kw):\n    return a + b + len(args) + len(kw)\n\nprint(f(1, 2, 3, 4, x=5))", ["6", "15", "5", "TypeError"], 0,
    "a=1, b=2, args=(3, 4) → len 2, kw={'x': 5} → len 1: 1 + 2 + 2 + 1 = 6.")
concept("03", 4, "Which function header is valid?",
        ["def f(**kw, *args):", "def f(*args, a, **kw, b):", "def f(a, b=1, *args, **kw):", "def f(**kw, a):"], 2,
        "Düzgün sıra: adi parametrlər, default-lar, *args, **kwargs.", mono=True)

# ───────────────────────── SECTION 5 (30-03 only) ─────────────────────────
concept("03", 5, "Which mode opens a text file for writing and erases its existing content?",
        ['"r"', '"w"', '"a"', '"x+"'], 1,
        "\"w\" faylı sıfırlayır (yoxdursa yaradır). \"a\" sonuna əlavə edir, \"r\" yalnız oxuyur.", mono=True)
concept("03", 5, "What is the main benefit of opening a file with the with statement?",
        ["The file is read faster", "The file is closed automatically, even if an error occurs",
         "The file is created if it does not exist", "It allows reading and writing at the same time"], 1,
        "with bloku bitəndə (xəta olsa belə) fayl avtomatik bağlanır.")
out("03", 5, 'with open("t.txt", "w") as f:\n    f.write("ab\\ncd")\nwith open("t.txt") as f:\n    print(len(f.readlines()))', ["2", "1", "5", "4"], 0,
    "readlines() sətirlərin siyahısını qaytarır: [\"ab\\n\", \"cd\"].")
out("03", 5, 'with open("t.txt", "w") as f:\n    f.write("x")\nwith open("t.txt", "a") as f:\n    f.write("y")\nwith open("t.txt") as f:\n    print(f.read())', ["xy", "y", "x", "x\ny"], 0,
    "\"a\" rejimi mövcud məzmunu silmir, sonuna əlavə edir.")
out("03", 5, 'with open("t.txt", "w") as f:\n    f.write("one")\nwith open("t.txt", "w") as f:\n    f.write("two")\nwith open("t.txt") as f:\n    print(f.read())', ["two", "onetwo", "one", "one\ntwo"], 0,
    "İkinci \"w\" faylı yenidən sıfırlayır.")
out("03", 5, 'with open("no_such_file.txt") as f:\n    print(f.read())', ["Nothing is printed", "None", "FileNotFoundError", "ValueError"], 2,
    "\"r\" rejimində olmayan faylı açmaq FileNotFoundError verir.",
    text="The file no_such_file.txt does not exist. What happens?")
out("03", 5, 'with open("t.txt", "w") as f:\n    f.write("a\\nb\\n")\nwith open("t.txt") as f:\n    for line in f:\n        print(line.strip(), end="|")', ["a|b|", "a\n|b\n|", "a|b", "ab|"], 0,
    "Faylı for ilə gəzmək sətir-sətir oxuyur; strip() \\n-i silir.")
out("03", 5, 'import csv\nwith open("d.csv", "w", newline="") as f:\n    csv.writer(f).writerow(["a", 1])\nwith open("d.csv", newline="") as f:\n    for row in csv.reader(f):\n        print(row)', ["['a', '1']", "['a', 1]", "a,1", "('a', '1')"], 0,
    "csv.reader hər sətri siyahı kimi qaytarır və bütün dəyərlər string olur.")
out("03", 5, 'import csv\nwith open("d.csv", "w", newline="") as f:\n    w = csv.writer(f)\n    w.writerow(["x", "y"])\n    w.writerow([1, 2])\n    w.writerow([3, 4])\nwith open("d.csv", newline="") as f:\n    rows = list(csv.reader(f))\nprint(len(rows), int(rows[2][1]) + 1)', ["3 5", "2 5", "3 41", "2 3"], 0,
    "Başlıq + 2 sətir = 3 sətir. rows[2][1] = \"4\", int-ə çevrilib +1 = 5.")
concept("03", 5, "What does csv.reader() yield for each row of a CSV file?",
        ["A dictionary", "A list of strings", "A tuple of numbers", "A single string"], 1,
        "Hər sətir string-lərdən ibarət siyahıdır; rəqəmləri özün çevirməlisən.")
out("03", 5, "import math\nprint(math.ceil(-2.5), math.floor(-2.5))", ["-2 -3", "-3 -2", "-2 -2", "-3 -3"], 0,
    "ceil yuxarı (-2), floor aşağı (-3) yuvarlaqlaşdırır — mənfi ədədlərdə diqqətli ol.")
out("03", 5, "import math\nprint(math.trunc(-2.7), math.trunc(2.7))", ["-2 2", "-3 2", "-3 3", "-2 3"], 0,
    "trunc kəsr hissəni atır (sıfıra doğru).")
out("03", 5, "import math\nprint(math.sqrt(16))", ["4", "4.0", "16", "256"], 1,
    "sqrt həmişə float qaytarır.")
out("03", 5, "import math\nprint(math.ceil(4.0001))", ["4", "5", "4.0", "5.0"], 1,
    "ceil ən kiçik böyük tam ədədi verir və int qaytarır.")
out("03", 5, "import random\nrandom.seed(5)\na = random.random()\nrandom.seed(5)\nb = random.random()\nprint(a == b)", ["True", "False", "None", "It depends on the computer"], 0,
    "Eyni seed eyni ardıcıllığı verir — nəticələr təkrarlana bilir.")
out("03", 5, "import random\nx = random.sample([1, 2, 3, 4], 2)\nprint(len(x), len(set(x)))", ["2 2", "2 1", "4 2", "1 2"], 0,
    "sample() təkrarsız (unikal) elementlər seçir, nəticə siyahıdır.")
concept("03", 5, "Which range of values can random.random() return?",
        ["0 to 1, both included", "0.0 included to 1.0 excluded", "Any integer", "-1.0 to 1.0"], 1,
        "random.random() → [0.0, 1.0): 0 ola bilər, 1 heç vaxt.")
concept("03", 5, "After import math, which call correctly computes the square root of 9?",
        ["sqrt(9)", "math.sqrt(9)", "math(sqrt(9))", "import.sqrt(9)"], 1,
        "import math ilə modulun obyektlərinə math. prefiksi ilə müraciət olunur.", mono=True)
concept("03", 5, "Which function returns one random element from a list?",
        ["random.sample()", "random.choice()", "random.seed()", "random.random()"], 1,
        "choice() bir element, sample() bir neçə unikal element qaytarır.", mono=True)
gap("03", 5, "Fill the gap so that the code prints 3:",
    "import math\nprint(math.___(2.1))", ["ceil"], "3",
    "ceil(2.1) = 3. floor(2.1) = 2 olardı.")
gap("03", 5, "Fill the gap with the file mode that adds text to the end of an existing file, so that the code prints ab:",
    'with open("t.txt", "w") as f:\n    f.write("a")\nwith open("t.txt", "___") as f:\n    f.write("b")\nwith open("t.txt") as f:\n    print(f.read())', ["a"], "ab",
    "\"a\" (append) rejimi mövcud məzmunu saxlayır.")


