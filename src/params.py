"""Parametric questions: numbers change on every attempt. Each variant is executed to get the real answer."""
from qlib import *

def rng(a, b, c):
    return " ".join(str(x) for x in range(a, b, c))

# ── Section 1 ──
pout("both", 1, "print($a ** $b ** $c)", dict(a=[2, 3], b=[2, 3], c=[2]),
     [lambda P: (P["a"] ** P["b"]) ** P["c"], lambda P: P["a"] * P["b"] * P["c"], lambda P: P["a"] ** P["b"] * P["c"],
      lambda P: P["a"] * P["b"] ** P["c"]],
     lambda P, o: f"`**` sağdan sola işləyir: əvvəl {P['b']} ** {P['c']} = {P['b']**P['c']}, sonra {P['a']} ** {P['b']**P['c']} = {o}.",
     replaces="print(2 ** 3 ** 2)", d=[6])
pout("both", 1, "print(-$a // $b)", dict(a=[7, 9, 11, 13, 17], b=[2, 3, 4]),
     [lambda P: -(P["a"] // P["b"]), lambda P: -P["a"] / P["b"], lambda P: P["a"] // P["b"], lambda P: -(P["a"] // P["b"]) + 2],
     lambda P, o: f"`//` nəticəni aşağıya, mənfi sonsuzluğa doğru yuvarlaqlaşdırır: -{P['a']} / {P['b']} = {-P['a']/P['b']:.2f} → {o}.",
     replaces="print(-7 // 2)", d=[6])
pout("both", 1, "print($a % -$b)", dict(a=[7, 8, 10, 11, 13], b=[3, 4]),
     [lambda P: P["a"] % P["b"], lambda P: -(P["a"] % P["b"]) if P["a"] % P["b"] else 1, lambda P: P["a"] // -P["b"], lambda P: P["b"] - P["a"] % P["b"]],
     lambda P, o: f"Qalığın işarəsi bölənlə eynidir: {P['a']} = ({-P['b']}) · ({P['a']//-P['b']}) + ({o}).",
     replaces="print(7 % -3)", d=[6])
pout("both", 1, 'x = "$n"\nprint(x * $k)', dict(n=[2, 4, 5, 7], k=[2, 3]),
     [lambda P: P["n"] * P["k"], lambda P: " ".join([str(P["n"])] * P["k"]), lambda P: "TypeError", lambda P: f"{P['n']}{P['k']}"],
     lambda P, o: f"String-i int-ə vurmaq onu təkrarlayır: \"{P['n']}\" * {P['k']} = \"{o}\".",
     replaces='x = "5"\nprint(x * 2)', d=[6, 24])
pout("both", 1, "print(1 + $a * $b - $c / 2)", dict(a=[2, 3, 4], b=[3, 5], c=[4, 6, 8]),
     [lambda P: int(1 + P["a"] * P["b"] - P["c"] / 2), lambda P: ((1 + P["a"]) * P["b"] - P["c"]) / 2,
      lambda P: float((1 + P["a"]) * P["b"] - P["c"] / 2), lambda P: 1 + P["a"] * (P["b"] - P["c"]) / 2],
     lambda P, o: f"Əvvəl * və /: {P['a']}*{P['b']} = {P['a']*P['b']}, {P['c']}/2 = {P['c']/2}. Sonra soldan sağa: {o}. `/` iştirak etdiyi üçün nəticə float-dur.",
     replaces="print(1 + 2 * 3 - 4 / 2)", d=[6])
pout("both", 1, "x = $a\nx += $b\nx *= $c\nprint(x)", dict(a=[2, 4, 5, 6], b=[3, 4], c=[2, 3]),
     [lambda P: P["a"] + P["b"] * P["c"], lambda P: P["a"] + P["b"] + P["c"], lambda P: P["a"] * P["c"] + P["b"], lambda P: P["a"] * P["c"]],
     lambda P, o: f"x = {P['a']} + {P['b']} = {P['a']+P['b']}, sonra {P['a']+P['b']} * {P['c']} = {o}.",
     replaces="x = 5\nx += 3\nx *= 2\nprint(x)", d=[5])
pout("both", 1, 'print(int("$a") + float("$b.5"))', dict(a=[12, 7, 20, 9], b=[3, 1, 4]),
     [lambda P: f"{P['a']}{P['b']}.5", lambda P: P["a"] + P["b"], lambda P: "TypeError", lambda P: float(P["a"] + P["b"])],
     lambda P, o: f"int(\"{P['a']}\") = {P['a']}, float(\"{P['b']}.5\") = {P['b']}.5; int + float = float {o}.",
     replaces='print(int("12") + float("3.5"))', d=[9])
pout("both", 1, "print(int(-$a.$b))", dict(a=[3, 7, 12], b=[2, 6, 9]),
     [lambda P: -(P["a"] + 1), lambda P: f"-{P['a']}.{P['b']}", lambda P: P["a"], lambda P: -(P["a"] + 1) if P["b"] >= 5 else -(P["a"] + 2)],
     lambda P, o: f"int() kəsr hissəni sadəcə atır (sıfıra doğru), yuvarlaqlaşdırmır: {o}.",
     replaces="print(int(-7.9))", d=[9])
pout("02", 1, "print(0o$a$b)", dict(a=[1, 2, 3], b=[5, 7, 4]),
     [lambda P: f"{P['a']}{P['b']}", lambda P: int(f"{P['a']}{P['b']}", 16), lambda P: P["a"] * 8 + P["b"] + 1, lambda P: P["a"] * 10 + P["b"] - 2],
     lambda P, o: f"0o səkkizlik sistemdir: {P['a']}·8 + {P['b']} = {o}.", replaces="print(0o17)", d=[4])
pout("02", 1, "print(0x$a$b)", dict(a=[1, 2], b=["F", "A", "C"]),
     [lambda P: f"{P['a']}{P['b']}", lambda P: P["a"] * 16 + 10, lambda P: P["a"] * 10 + int(P["b"], 16), lambda P: P["a"] * 16 + int(P["b"], 16) + 1],
     lambda P, o: f"0x onaltılıq sistemdir: {P['a']}·16 + {int(P['b'],16)} ({P['b']}) = {o}.", replaces="print(0x1F)", d=[4])
pout("02", 1, "print(0b$a + 1)", dict(a=["101", "110", "1001", "111"]),
     [lambda P: int(P["a"]) + 1, lambda P: "0b" + bin(int(P["a"], 2) + 1)[2:], lambda P: int(P["a"], 2), lambda P: int(P["a"], 2) + 2],
     lambda P, o: f"0b{P['a']} = {int(P['a'],2)}, üstəgəl 1 = {o}. print ədədi onluq sistemdə göstərir.",
     replaces="print(0b101 + 1)", d=[4])
pout("02", 1, "print($a & $b)", dict(a=[5, 6, 12, 13], b=[3, 7, 10]),
     [lambda P: P["a"] | P["b"], lambda P: P["a"] ^ P["b"], lambda P: P["a"] + P["b"], lambda P: int(P["a"] and P["b"])],
     lambda P, o: f"{P['a']:04b} & {P['b']:04b} = {P['a']&P['b']:04b} → {o}. & yalnız hər ikisində 1 olan bitləri saxlayır.",
     replaces="print(5 & 3)", d=[7])
pout("02", 1, "print($a | $b)", dict(a=[5, 6, 9, 12], b=[3, 10]),
     [lambda P: P["a"] & P["b"], lambda P: P["a"] ^ P["b"], lambda P: P["a"] + P["b"] + 1, lambda P: P["a"]],
     lambda P, o: f"{P['a']:04b} | {P['b']:04b} = {P['a']|P['b']:04b} → {o}.", replaces="print(5 | 3)", d=[7])
pout("02", 1, "print($a ^ $b)", dict(a=[5, 6, 9, 12], b=[2, 3]),
     [lambda P: P["a"] ** P["b"], lambda P: P["a"] | P["b"], lambda P: P["a"] & P["b"], lambda P: P["a"] * P["b"]],
     lambda P, o: f"^ XOR-dur, üstlü dərəcə deyil! {P['a']:04b} ^ {P['b']:04b} = {P['a']^P['b']:04b} → {o}.",
     replaces="print(5 ^ 3)", d=[7])
pout("02", 1, "print(~$a)", dict(a=[5, 3, 9, 12, -4]),
     [lambda P: -P["a"], lambda P: P["a"] - 1, lambda P: P["a"] + 1, lambda P: -P["a"] + 1],
     lambda P, o: f"~x = -x - 1, yəni ~{P['a']} = {o}.", replaces="print(~5)", d=[7])
pout("02", 1, "print($a << $b)", dict(a=[1, 3, 5], b=[2, 3]),
     [lambda P: P["a"] >> P["b"], lambda P: P["a"] * P["b"], lambda P: P["a"] + P["b"], lambda P: P["a"] * 2 * P["b"] + 1],
     lambda P, o: f"Sola sürüşmə 2-yə vurmaqdır: {P['a']} · 2^{P['b']} = {o}.", replaces="print(1 << 3)", d=[7])
pout("02", 1, "print($a >> 2 ^ 1)", dict(a=[16, 24, 32, 12]),
     [lambda P: P["a"] >> 3, lambda P: P["a"] >> 2, lambda P: (P["a"] >> 2) + 2, lambda P: P["a"] // 2 ^ 1],
     lambda P, o: f"Sürüşmə ^-dən güclüdür: {P['a']} >> 2 = {P['a']>>2}, sonra {P['a']>>2} ^ 1 = {o}.",
     replaces="print(16 >> 2 ^ 1)", d=[7])

# ── Section 2 ──
pout("both", 2, 'for i in range($a, $b, $c):\n    print(i, end=" ")', dict(a=[1, 2, 3], b=[10, 11, 12], c=[3, 4]),
     [lambda P: rng(P["a"], P["b"] + P["c"], P["c"]), lambda P: rng(P["a"] + 1, P["b"] + 1, P["c"]),
      lambda P: rng(P["a"], P["b"], P["c"] - 1), lambda P: rng(P["a"] + P["c"], P["b"], P["c"])],
     lambda P, o: f"range({P['a']}, {P['b']}, {P['c']}): {P['a']}-dən başla, {P['c']} addımla, {P['b']}-ə çatmadan dayan → {o}.",
     replaces='for i in range(2, 10, 3):\n    print(i, end=" ")', d=[13])
pout("both", 2, 'for i in range($a, 0, -$c):\n    print(i, end="")', dict(a=[5, 6, 7, 9], c=[2, 3]),
     [lambda P: "".join(str(x) for x in range(P["a"], -1, -P["c"])), lambda P: "".join(str(x) for x in range(P["a"] - 1, 0, -P["c"])),
      lambda P: "Nothing is printed", lambda P: "".join(str(x) for x in range(P["a"], 0, -1))],
     lambda P, o: f"Mənfi addım geriyə sayır: {P['a']}-dən {P['c']} addımla, 0 daxil deyil → {o}.",
     replaces='for i in range(5, 0, -2):\n    print(i, end="")', d=[13])
pout("both", 2, "i = 0\nwhile i < $a:\n    i += $b\nprint(i)", dict(a=[5, 7, 10, 11], b=[2, 3, 4]),
     [lambda P: P["a"], lambda P: P["a"] - 1, lambda P: ((P["a"] - 1) // P["b"]) * P["b"], lambda P: ((P["a"] - 1) // P["b"] + 2) * P["b"]],
     lambda P, o: f"i hər dəfə {P['b']} artır və şərt yalan olanda, yəni i ≥ {P['a']} olanda dayanır → {o}.",
     replaces="i = 0\nwhile i < 5:\n    i += 2\nprint(i)", d=[12])
pout("both", 2, "cnt = 0\nfor i in range($n):\n    for j in range(i):\n        cnt += 1\nprint(cnt)", dict(n=[3, 4, 5, 6]),
     [lambda P: P["n"] * P["n"], lambda P: P["n"] * (P["n"] + 1) // 2, lambda P: P["n"], lambda P: P["n"] * (P["n"] - 1)],
     lambda P, o: f"Daxili dövr i dəfə işləyir: 0 + 1 + … + {P['n']-1} = {o}.",
     replaces="cnt = 0\nfor i in range(3):\n    for j in range(i):\n        cnt += 1\nprint(cnt)", d=[16])
pout("both", 2, "s = 0\nfor i in range(1, $n):\n    if i == $k:\n        break\n    s += i\nprint(s)", dict(n=[6, 8, 10], k=[3, 4, 5]),
     [lambda P: sum(range(1, P["k"] + 1)), lambda P: sum(range(1, P["n"])), lambda P: P["k"], lambda P: sum(range(1, P["k"] - 1))],
     lambda P, o: f"1-dən {P['k']-1}-ə qədər toplanır, i = {P['k']} olanda break → {o}.",
     replaces="s = 0\nfor i in range(1, 6):\n    if i == 4:\n        break\n    s += i\nprint(s)", d=[14])
pout("both", 2, "i = 1\nwhile i < $a:\n    i *= $b\nprint(i)", dict(a=[20, 30, 50, 100], b=[2, 3]),
     [lambda P: P["a"], lambda P: next(x for x in (P["b"] ** k for k in range(10)) if x * P["b"] >= P["a"]),
      lambda P: next(x for x in (P["b"] ** k for k in range(10)) if x >= P["a"]) * P["b"], lambda P: P["a"] * P["b"]],
     lambda P, o: f"i hər dəfə {P['b']}-yə vurulur: 1, {P['b']}, {P['b']**2}, … {o} ≥ {P['a']} olanda dayanır.",
     replaces="i = 1\nwhile i < 20:\n    i *= 3\nprint(i)", d=[12])
pout("both", 2, "print(list(range($a, 0, -$b)))", dict(a=[10, 12, 9, 15], b=[3, 4]),
     [lambda P: list(range(P["a"], -P["b"], -P["b"])), lambda P: list(range(P["a"] - P["b"], 0, -P["b"])), lambda P: "[]",
      lambda P: list(range(P["a"], 0, -P["b"] + 1))],
     lambda P, o: f"{P['a']}-dən başlayıb -{P['b']} addımla 0-a çatmadan: {o}.",
     replaces="print(list(range(10, 0, -4)))", d=[13])
pout("02", 2, 'for i in range($n):\n    if i == $k:\n        break\nelse:\n    print("no break")\nprint(i)', dict(n=[3, 5, 6], k=[2, 3, 7]),
     [lambda P: f"no break\n{P['n']-1}", lambda P: f"no break\n{P['k']}", lambda P: str(P["k"]), lambda P: str(P["n"] - 1),
      lambda P: str(P["n"])],
     lambda P, o: "break işlədiyi üçün else bloku işləmir." if P["k"] < P["n"] else f"i heç vaxt {P['k']}-ə çatmır, break olmur, ona görə else işləyir.",
     replaces='for i in range(5):\n    if i == 3:\n        break\nelse:\n    print("no break")\nprint(i)', d=[15])

# ── Section 3 ──
LISTS = ["[1, 2, 3, 4, 5]", "[10, 20, 30, 40, 50]", "[3, 8, 1, 9, 4, 7]", "[5, 6, 7, 8, 9, 10]"]
pout("both", 3, "lst = $L\nprint(lst[-$k])", dict(L=LISTS, k=[1, 2, 3]),
     [lambda P: eval(P["L"])[P["k"]], lambda P: eval(P["L"])[-P["k"] + 1] if P["k"] > 1 else eval(P["L"])[0],
      lambda P: eval(P["L"])[-P["k"]:], lambda P: "IndexError"],
     lambda P, o: f"Mənfi indeks sondan sayılır: -1 sonuncu elementdir, -{P['k']} isə → {o}.",
     replaces="lst = [1, 2, 3, 4, 5]\nprint(lst[-2])", d=[17])
pout("both", 3, "lst = $L\nprint(lst[$a:$b])", dict(L=LISTS, a=[1, 2], b=[4, 5]),
     [lambda P: eval(P["L"])[P["a"]:P["b"] + 1], lambda P: eval(P["L"])[P["a"] - 1:P["b"]], lambda P: eval(P["L"])[P["a"] + 1:P["b"] + 1],
      lambda P: eval(P["L"])[P["a"] - 1:P["b"] - 1]],
     lambda P, o: f"Slice [start:stop] — stop daxil deyil: indeks {P['a']}…{P['b']-1} → {o}.",
     replaces="lst = [1, 2, 3, 4, 5]\nprint(lst[1:4])", d=[18])
pout("both", 3, "lst = $L\nprint(lst[::-$k])", dict(L=LISTS, k=[2, 3]),
     [lambda P: eval(P["L"])[::P["k"]], lambda P: eval(P["L"])[-2::-P["k"]], lambda P: eval(P["L"])[::-1][:P["k"]],
      lambda P: eval(P["L"])[::-(P["k"] - 1)]],
     lambda P, o: f"Addım -{P['k']}: sonuncu elementdən başlayıb geriyə doğru hər {P['k']}-cü element → {o}.",
     replaces="lst = [1, 2, 3, 4, 5]\nprint(lst[::-2])", d=[18])
pout("both", 3, "m = [[1, 2], [3, 4], [5, 6]]\nprint(m[$i][$j] + m[-$k][1])", dict(i=[0, 1, 2], j=[0, 1], k=[1, 2, 3]),
     [lambda P: [[1, 2], [3, 4], [5, 6]][P["j"]][P["i"] % 2] + [[1, 2], [3, 4], [5, 6]][-P["k"]][0],
      lambda P: [[1, 2], [3, 4], [5, 6]][P["i"]][P["j"]] + [[1, 2], [3, 4], [5, 6]][P["k"] % 3][1],
      lambda P: [[1, 2], [3, 4], [5, 6]][P["i"]][P["j"]] + [[1, 2], [3, 4], [5, 6]][-P["k"]][0], lambda P: "IndexError",
      lambda P: [[1, 2], [3, 4], [5, 6]][P["i"]][P["j"]] + 1],
     lambda P, o: f"m[{P['i']}][{P['j']}] = {[[1,2],[3,4],[5,6]][P['i']][P['j']]}, m[-{P['k']}] = {[[1,2],[3,4],[5,6]][-P['k']]}, onun [1] elementi {[[1,2],[3,4],[5,6]][-P['k']][1]} → {o}.",
     replaces="m = [[1, 2], [3, 4], [5, 6]]\nprint(m[2][0] + m[-3][1])", d=[21])
WORDS = ["Python", "Laptop", "Number", "String", "Kernel"]
pout("both", 3, 's = "$w"\nprint(s[1:-1])', dict(w=WORDS),
     [lambda P: P["w"][1:], lambda P: P["w"][:-1], lambda P: P["w"][1:-2]],
     lambda P, o: f"İndeks 1-dən sondan birinciyə qədər (daxil olmadan) → {o}.",
     replaces='s = "Python"\nprint(s[1:-1])', d=[18, 24])
pout("both", 3, 's = "$w"\nprint(s[::2], s[-$k:])', dict(w=["abcdef", "python", "kernel", "galaxy"], k=[2, 3]),
     [lambda P: f"{P['w'][1::2]} {P['w'][-P['k']:]}", lambda P: f"{P['w'][::2]} {P['w'][:P['k']]}", lambda P: f"{P['w'][::2]} {P['w'][-P['k']-1:]}",
      lambda P: f"{P['w'][::3]} {P['w'][-P['k']:]}"],
     lambda P, o: f"s[::2] — hər ikinci simvol (0, 2, 4…), s[-{P['k']}:] — son {P['k']} simvol → {o}.",
     replaces='s = "abcdef"\nprint(s[::2], s[-3:])', d=[18, 24])
pout("02", 3, "print([x * x for x in range($n) if x % 2])", dict(n=[4, 5, 6, 7]),
     [lambda P: [x * x for x in range(P["n"]) if x % 2 == 0], lambda P: [x * x for x in range(1, P["n"] + 1) if x % 2],
      lambda P: [x for x in range(P["n"]) if x % 2], lambda P: [x * x for x in range(P["n"])]],
     lambda P, o: f"x % 2 tək ədədlərdə 1 (True) olur, ona görə yalnız tək x-lərin kvadratları qalır → {o}.",
     replaces="print([x * x for x in range(5) if x % 2])", d=[21])

# ── Section 4 ──
pout("both", 4, "def f(a, b=$b):\n    return a * b\n\nprint(f($x), f($x, b=$y))", dict(b=[2, 3], x=[3, 4, 5], y=[3, 4, 10]),
     [lambda P: f"{P['x']*P['b']} {P['x']*P['b']}", lambda P: f"{P['x']*P['y']} {P['x']*P['y']}", lambda P: "TypeError",
      lambda P: f"{P['x']} {P['x']*P['y']}"],
     lambda P, o: f"Default b={P['b']} yalnız arqument verilməyəndə işləyir: f({P['x']}) = {P['x']*P['b']}, f({P['x']}, b={P['y']}) = {P['x']*P['y']}.",
     replaces="def f(a, b=2):\n    return a * b\n\nprint(f(3), f(3, b=3))", d=[26])
pout("both", 4, "def f(a, b=1, c=2):\n    return a + b + c\n\nprint(f($a, c=$c))", dict(a=[1, 2, 5], c=[10, 7, 4]),
     [lambda P: P["a"] + 2 + P["c"], lambda P: P["a"] + 3, lambda P: "TypeError", lambda P: P["a"] + P["c"]],
     lambda P, o: f"a={P['a']}, b default 1, c={P['c']} → {o}.",
     replaces="def f(a, b=1, c=2):\n    return a + b + c\n\nprint(f(1, c=10))", d=[26])
pout("both", 4, "def f(a, b):\n    return a // b\n\nprint(f(b=$b, a=$a))", dict(a=[9, 13, 17, 20], b=[2, 3, 4]),
     [lambda P: P["b"] // P["a"], lambda P: P["a"] / P["b"], lambda P: "TypeError", lambda P: P["a"] % P["b"]],
     lambda P, o: f"Açar sözlü arqumentlərdə sıra önəmli deyil: a={P['a']}, b={P['b']} → {P['a']} // {P['b']} = {o}.",
     replaces="def f(a, b):\n    return a // b\n\nprint(f(b=2, a=9))", d=[26])
pout("02", 4, "def f(n):\n    return 1 if n <= 1 else n * f(n - 1)\n\nprint(f($n))", dict(n=[3, 4, 5, 6]),
     [lambda P: sum(range(1, P["n"] + 1)), lambda P: P["n"], lambda P: "RecursionError", lambda P: __import__("math").factorial(P["n"] - 1)],
     lambda P, o: f"Faktorial: {' · '.join(str(x) for x in range(P['n'], 0, -1))} = {o}.",
     replaces="def f(n):\n    return 1 if n <= 1 else n * f(n - 1)\n\nprint(f(4))", d=[28])
pout("02", 4, "def f(n):\n    if n == 0:\n        return 0\n    return n + f(n - 1)\n\nprint(f($n))", dict(n=[3, 4, 5, 6]),
     [lambda P: P["n"], lambda P: 0, lambda P: "RecursionError", lambda P: sum(range(P["n"]))],
     lambda P, o: f"{' + '.join(str(x) for x in range(P['n'], -1, -1))} = {o}.",
     replaces="def f(n):\n    if n == 0:\n        return 0\n    return n + f(n - 1)\n\nprint(f(3))", d=[28])
pout("02", 4, 'def g(n):\n    for i in range(n):\n        yield i * i\n\nfor x in g($n):\n    print(x, end=" ")', dict(n=[3, 4, 5]),
     [lambda P: " ".join(str(i * i) for i in range(1, P["n"] + 1)), lambda P: " ".join(str(i * i) for i in range(P["n"] + 1)),
      lambda P: " ".join(str(i * 2) for i in range(P["n"]))],
     lambda P, o: f"i = 0…{P['n']-1}, hər birinin kvadratı yield olunur → {o}.",
     replaces='def g(n):\n    for i in range(n):\n        yield i * i\n\nfor x in g(3):\n    print(x, end=" ")', d=[29])
pout("03", 4, "def f(*args):\n    return sum(args)\n\nprint(f($a, $b, $c))", dict(a=[1, 2], b=[3, 5], c=[4, 6]),
     [lambda P: P["a"], lambda P: f"({P['a']}, {P['b']}, {P['c']})", lambda P: "TypeError", lambda P: P["a"] + P["b"]],
     lambda P, o: f"args = ({P['a']}, {P['b']}, {P['c']}) tuple-dır, cəmi {o}.",
     replaces="def f(*args):\n    return sum(args)\n\nprint(f(1, 2, 3, 4))")

# ── Section 5 ──
pout("03", 5, "import math\nprint(math.ceil(-$a.5), math.floor(-$a.5))", dict(a=[1, 2, 3, 7]),
     [lambda P: f"-{P['a']+1} -{P['a']}", lambda P: f"-{P['a']} -{P['a']}", lambda P: f"-{P['a']+1} -{P['a']+1}"],
     lambda P, o: f"ceil yuxarı, floor aşağı yuvarlaqlaşdırır. Mənfi ədəddə 'yuxarı' sıfıra doğrudur → {o}.",
     replaces="import math\nprint(math.ceil(-2.5), math.floor(-2.5))")
pout("03", 5, "import math\nprint(math.sqrt($n))", dict(n=[16, 25, 49, 81, 9]),
     [lambda P: int(P["n"] ** .5), lambda P: P["n"], lambda P: P["n"] ** 2],
     lambda P, o: "sqrt həmişə float qaytarır.", replaces="import math\nprint(math.sqrt(16))")
