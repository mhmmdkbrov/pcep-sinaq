from qlib import *

# ════════════════════ GÜN 25 ════════════════════
lesson(25, "Funksiya yaratmaq", r'''
**4-cü blok** başlayır: funksiyalar və xətalar (30-02-də 28%). Funksiya — ada malik, təkrar istifadə olunan kod blokudur. Carrus WhatsApp botunda "qiyməti hesabla" məntiqini hər mesajda yenidən yazmırsan — bir funksiya yazıb çağırırsan.

## Təyin etmək və çağırmaq

```python
def greet():
    print("Salam!")
    print("Carrus-a xoş gəldin")

greet()
greet()
# → Salam!
# → Carrus-a xoş gəldin
# → Salam!
# → Carrus-a xoş gəldin
```

- `def` açar sözü, ad, mötərizə, `:`.
- Gövdə girintilidir.
- `def` funksiyanı **yalnız yaradır**, kodu işlətmir. Kod çağırılanda işləyir.

## Sıra vacibdir

Python kodu yuxarıdan aşağı oxuyur. Funksiya çağırılmazdan **əvvəl** təyin olunmalıdır:

```text
hello()              # NameError: name 'hello' is not defined
def hello():
    print("hi")
```

Amma funksiyanın **daxilində** sonra təyin olunan funksiyanı çağırmaq olar — vacib olan çağırış anıdır:

```python
def a():
    b()
def b():
    print("b işlədi")
a()
# → b işlədi
```

İcra sırası sualı:

```python
print("1")
def f():
    print("2")
print("3")
f()
# → 1
# → 3
# → 2
```

## Ad qaydaları

Dəyişənlərlə eynidir: rəqəmlə başlamır, açar söz olmur. PEP 8: `snake_case` — `calc_price`, `send_message`.

## return

`return` funksiyadan nəticəni geri qaytarır:

```python
def square(x):
    return x * x
r = square(4)
print(r, square(3) + 1)
# → 16 10
```

`return` funksiyanı **dərhal bitirir**. Ondan sonrakı kod işləmir:

```python
def check(n):
    if n < 0:
        return "mənfi"
    return "müsbət və ya sıfır"
    print("bu heç vaxt işləmir")
print(check(-3), check(5))
# → mənfi müsbət və ya sıfır
```

## None — return olmayanda

`return` yoxdursa və ya boş `return` yazılıbsa, funksiya **None** qaytarır:

```python
def f():
    print("işlədim")
def g():
    return
x = f()
print(x, g())
# → işlədim
# → None None
```

## print ilə return fərqi

Bu imtahanın sevimli mövzusudur:

```python
def p(x):
    print(x * 2)
def r(x):
    return x * 2
a = p(5)
b = r(5)
print(a, b)
# → 10
# → None 10
```

- `print` nəticəni **ekrana** çıxarır, funksiya None qaytarır.
- `return` nəticəni **geri verir**, ekrana heç nə çıxmır.

`print(p(5))` iki sətir verir: əvvəl `10`, sonra `None`.

## Bir neçə dəyər qaytarmaq

Vergüllə qaytarılan dəyərlər **tuple**-a yığılır:

```python
def stats(nums):
    return min(nums), max(nums), sum(nums) / len(nums)
lo, hi, avg = stats([4, 8, 6])
t = stats([1, 3])
print(lo, hi, avg)
print(t, type(t).__name__)
# → 4 8 6.0
# → (1, 3, 2.0) tuple
```

## Funksiya da obyektdir

```python
def hi():
    return "hi"
print(hi())
print(type(hi).__name__)
say = hi
print(say())
# → hi
# → function
# → hi
```

`hi` funksiyanın özüdür, `hi()` onu çağırır.

## Qısa xülasə

- `def ad():` — təyin; `ad()` — çağırış. Çağırış təyindən sonra olmalıdır.
- `return` nəticəni qaytarır və funksiyanı bitirir.
- return yoxdursa → None. `print` göstərir, `return` qaytarır.
- `return a, b` → tuple.
''')

D = [25]
out("both", 4, 'print("1")\ndef f():\n    print("2")\nprint("3")\nf()', ["1\n3\n2", "1\n2\n3", "3\n2\n1", "1\n3"], 0,
    "def yalnız funksiyanı yaradır; 2 çağırış anında çap olunur.", d=D)
out("both", 4, "def p(x):\n    print(x * 2)\n\nprint(p(5))", ["10\nNone", "10", "None", "10\n10"], 0,
    "p 10 çap edir və None qaytarır; xarici print None çap edir.", d=D)
out("both", 4, 'def check(n):\n    if n < 0:\n        return "neg"\n    return "pos"\n\nprint(check(-1), check(0))', ["neg pos", "neg neg", "pos pos", "neg None"], 0,
    "return funksiyanı dərhal bitirir.", d=D)
out("both", 4, "def g():\n    return\n\nprint(g())", ["None", "0", "Nothing is printed", "SyntaxError"], 0,
    "Boş return None qaytarır.", d=D)
out("both", 4, "def stats(nums):\n    return min(nums), max(nums)\n\nt = stats([4, 8, 6])\nprint(t)", ["(4, 8)", "[4, 8]", "4 8", "4"], 0,
    "Vergüllə qaytarılan dəyərlər tuple olur.", d=D)
out("both", 4, 'def a():\n    b()\n\ndef b():\n    print("ok")\n\na()', ["ok", "NameError", "Nothing is printed", "None"], 0,
    "b a() çağırılan anda artıq təyin olunub.", d=D)
out("both", 4, 'def hi():\n    return "hi"\n\nprint(type(hi).__name__, type(hi()).__name__)', ["function str", "str str", "function function", "NoneType str"], 0,
    "hi funksiyanın özüdür, hi() isə onun qaytardığı string-dir.", d=D)

# ════════════════════ GÜN 26 ════════════════════
lesson(26, "Parametrlər və arqumentlər", r'''
Funksiyanın girişləri. Bu mövzuda imtahanda "hansı çağırış düzgündür" və "hansı xəta çıxır" sualları gəlir.

## Parametr və arqument

- **Parametr** — funksiya təyinində olan ad: `def f(x, y):` → `x`, `y`.
- **Arqument** — çağırışda ötürülən dəyər: `f(3, 5)` → `3`, `5`.

```python
def total(price, qty):
    return price * qty
print(total(2.5, 4))
# → 10.0
```

## Mövqeli (positional) arqumentlər

Sıraya görə paylanır:

```python
def sub(a, b):
    return a - b
print(sub(10, 3), sub(3, 10))
# → 7 -7
```

Say uyğun olmalıdır: `sub(1)` və `sub(1, 2, 3)` → `TypeError`.

## Açar sözlü (keyword) arqumentlər

Adla verilir, sıra fərq etmir:

```python
def sub(a, b):
    return a - b
print(sub(b=3, a=10))
# → 7
```

## Qarışıq — qayda: əvvəl mövqeli, sonra keyword

```python
def f(a, b, c):
    return a * 100 + b * 10 + c
print(f(1, c=3, b=2))
print(f(1, 2, c=3))
# → 123
# → 123
```

Səhv hallar:

```text
f(a=1, 2, 3)      # SyntaxError: positional argument follows keyword argument
f(1, a=1, b=2)    # TypeError: f() got multiple values for argument 'a'
f(1, 2, d=3)      # TypeError: unexpected keyword argument 'd'
f(1, 2)           # TypeError: missing 1 required positional argument: 'c'
```

Diqqət: birincisi **SyntaxError**-dur (kod heç işə düşmür), digərləri **TypeError**.

## Default dəyərlər

Parametrə default dəyər vermək olar. Arqument verilməsə, default istifadə olunur:

```python
def price(amount, discount=0, tax=18):
    return amount * (100 - discount) / 100 * (100 + tax) / 100
print(price(100))
print(price(100, 10))
print(price(100, tax=0))
# → 118.0
# → 106.2
# → 100.0
```

**Qayda:** default-u olan parametrlər default-u olmayanlardan **sonra** gəlməlidir:

```text
def f(a=1, b):      # SyntaxError: non-default argument follows default argument
    pass
```

Düzgün: `def f(b, a=1):`.

## Keyword argumentlər daxili funksiyalarda

`print()`-in `sep` və `end` parametrləri keyword argumentdir (Gün 10). `sorted(lst, reverse=True)` da elədir.

## Arqument kimi dəyişkən obyekt

Siyahı ötürülürsə, funksiya onu dəyişə bilər (Gün 20):

```python
def add(item, cart):
    cart.append(item)
my = []
add("yağ", my)
add("filtr", my)
print(my)
# → ['yağ', 'filtr']
```

Ədəd və string isə dəyişməzdir — funksiya daxilində yeni dəyər vermək xaricə təsir etmir:

```python
def inc(n):
    n += 1
    return n
x = 5
y = inc(x)
print(x, y)
# → 5 6
```

## Düzgün çağırışları tanımaq

```python
def f(a, b=2, c=3):
    return a + b + c
print(f(1))
print(f(1, 1))
print(f(1, c=1))
print(f(c=1, a=1))
print(f(1, 1, 1))
# → 6
# → 5
# → 4
# → 4
# → 3
```

Hər çağırış üçün a, b, c-nin nəyə bərabər olduğunu yaz, sonra topla.

## Qısa xülasə

- Parametr — təyinində, arqument — çağırışda.
- Mövqeli arqumentlər keyword-lərdən əvvəl; əks halda SyntaxError.
- Eyni parametrə iki dəyər, olmayan ad, çatışmayan arqument → TypeError.
- Default-lu parametrlər sonda.
''')

D = [26]
out("both", 4, "def f(a, b, c):\n    return a * 100 + b * 10 + c\n\nprint(f(1, c=3, b=2))", ["123", "132", "TypeError", "SyntaxError"], 0,
    "a=1, b=2, c=3 → 123.", d=D)
out("both", 4, "def f(a, b, c):\n    return a + b + c\n\nprint(f(1, 2, d=3))", ["6", "TypeError", "SyntaxError", "NameError"], 1,
    "d adlı parametr yoxdur → TypeError: unexpected keyword argument.", text="What happens when the following code is run?", d=D)
out("both", 4, "def f(a, b=2, c=3):\n    return a + b + c\n\nprint(f(1, c=1), f(1, 1, 1))", ["4 3", "5 3", "4 6", "6 3"], 0,
    "f(1, c=1): 1+2+1 = 4; f(1,1,1) = 3.", d=D)
out("both", 4, "def inc(n):\n    n += 1\n    return n\n\nx = 5\ny = inc(x)\nprint(x, y)", ["5 6", "6 6", "5 5", "6 5"], 0,
    "int dəyişməzdir; funksiyadakı n += 1 x-ə təsir etmir.", d=D)
out("both", 4, 'def add(item, cart):\n    cart.append(item)\n\nmy = []\nadd("a", my)\nadd("b", my)\nprint(my)', ["['a', 'b']", "[]", "['b']", "None"], 0,
    "Siyahı eyni obyekt kimi ötürülür və yerində dəyişir.", d=D)
concept("both", 4, "Which function call is invalid for def f(a, b):?", [
    "f(1, 2)", "f(b=2, a=1)", "f(1, b=2)", "f(a=1, 2)"], 3,
    "Mövqeli arqument keyword-dən sonra gələ bilməz → SyntaxError.", mono=True, d=D)
concept("both", 4, "Which function header is valid?", [
    "def f(a=1, b):", "def f(a, b=1):", "def f(a=1, b, c=2):", "def f(=1, b):"], 1,
    "Default-u olan parametrlər sonda olmalıdır.", mono=True, d=D)

# ════════════════════ GÜN 27 ════════════════════
lesson(27, "Scope və global", r'''
**Scope (görünmə sahəsi)** — dəyişənin harada görünüb-istifadə oluna biləcəyidir. İmtahanda "funksiyadan sonra x nəyə bərabərdir" tipli sualların əsası budur.

## Lokal və qlobal

- **Qlobal** dəyişən — funksiyalardan kənarda yaradılır, hər yerdə **oxuna** bilər.
- **Lokal** dəyişən — funksiyanın daxilində yaradılır, yalnız orada mövcuddur.

```python
company = "Carrus"
def show():
    city = "Bakı"
    print(company, city)
show()
print(company)
# → Carrus Bakı
# → Carrus
```

`print(city)` funksiyadan kənarda → `NameError`. Lokal dəyişən funksiya bitəndə yox olur.

Parametrlər də lokal dəyişəndir.

## Qlobal dəyişəni oxumaq olar

```python
rate = 1.7
def to_azn(usd):
    return usd * rate
print(to_azn(10))
# → 17.0
```

## Shadowing (gizlətmə)

Funksiyada eyni adla dəyişən yaratsan, o **yeni lokal** dəyişəndir və qlobalı gizlədir:

```python
x = 5
def f():
    x = 100
    print("daxildə:", x)
f()
print("xaricdə:", x)
# → daxildə: 100
# → xaricdə: 5
```

## UnboundLocalError tələsi

Python funksiyanı **bütöv** təhlil edir. Funksiyada adı hər hansı yerdə mənimsədirsənsə, o ad **bütün funksiyada** lokal sayılır — mənimsətmədən əvvəlki sətirlərdə də:

```text
x = 5
def f():
    print(x)     # UnboundLocalError: cannot access local variable 'x'
    x = 10
f()
```

`x += 1` də mənimsətmədir:

```text
count = 0
def inc():
    count += 1   # UnboundLocalError
inc()
```

`UnboundLocalError` — `NameError`-un alt sinfidir.

## global açar sözü

Funksiyadan qlobal dəyişəni **dəyişmək** üçün:

```python
count = 0
def inc():
    global count
    count += 1
inc()
inc()
print(count)
# → 2
```

`global` funksiyada yeni qlobal dəyişən də yarada bilər:

```python
def setup():
    global mode
    mode = "test"
setup()
print(mode)
# → test
```

## Siyahı: global olmadan dəyişmək olar

`global` yalnız adı **yenidən mənimsətmək** üçün lazımdır. Obyektin özünü dəyişmək üçün yox:

```python
items = []
def add(x):
    items.append(x)
add(1)
add(2)
print(items)
# → [1, 2]
```

`items.append` — mənimsətmə deyil, ona görə `items` qlobal qalır. Amma `items = items + [x]` yazsaydın, UnboundLocalError olardı.

## Parametr eyni adlı qlobalı gizlədir

```python
x = 1
def f(x):
    x = x * 10
    return x
print(f(5), x)
# → 50 1
```

## Niyə global-dan az istifadə etməli?

- Funksiyanın nəticəsi kənar vəziyyətdən asılı olur, test etmək çətinləşir.
- Hansı funksiyanın dəyişəni dəyişdiyini izləmək çətindir.
- Daha yaxşı: dəyəri parametrlə ver, nəticəni `return` ilə qaytar.

## Qısa xülasə

- Funksiyada mənimsədilən ad lokaldır, bütün funksiya boyu.
- Qlobalı oxumaq olar; dəyişmək üçün `global`.
- Mənimsətmədən əvvəl oxumaq → UnboundLocalError.
- Siyahını `.append()` ilə dəyişmək global tələb etmir.
''')

D = [27]
out("both", 4, 'x = 5\ndef f():\n    x = 100\n    return x\n\nprint(f(), x)', ["100 5", "100 100", "5 5", "UnboundLocalError"], 0,
    "Funksiyadakı x lokaldır, qlobalı gizlədir.", d=D)
out("both", 4, "count = 0\ndef inc():\n    count += 1\n\ninc()\nprint(count)", ["1", "0", "UnboundLocalError", "NameError"], 2,
    "count += 1 mənimsətmədir → count lokal sayılır və oxunanda hələ dəyəri yoxdur.", d=D)
out("both", 4, "count = 0\ndef inc():\n    global count\n    count += 1\n\ninc()\ninc()\nprint(count)", ["2", "0", "1", "UnboundLocalError"], 0,
    "global qlobal dəyişəni dəyişməyə icazə verir.", d=D)
out("both", 4, "items = []\ndef add(x):\n    items.append(x)\n\nadd(1)\nadd(2)\nprint(items)", ["[1, 2]", "[]", "UnboundLocalError", "[2]"], 0,
    "append mənimsətmə deyil; global lazım deyil.", d=D)
out("both", 4, "x = 1\ndef f(x):\n    x = x * 10\n    return x\n\nprint(f(5), x)", ["50 1", "10 1", "50 50", "10 10"], 0,
    "Parametr x lokaldır və qlobal x-i gizlədir.", d=D)
out("both", 4, 'def setup():\n    global mode\n    mode = "test"\n\nsetup()\nprint(mode)', ["test", "NameError", "None", "UnboundLocalError"], 0,
    "global funksiyada yeni qlobal dəyişən yarada bilər.", d=D)
out("both", 4, 'def f():\n    city = "Baku"\n\nf()\nprint(city)', ["Baku", "None", "NameError", "UnboundLocalError"], 2,
    "Lokal dəyişən funksiyadan kənarda mövcud deyil.", text="What happens when the following code is run?", d=D)

# ════════════════════ GÜN 28 ════════════════════
lesson(28, "Rekursiya", r'''
**Rekursiya** — funksiyanın **özünü çağırmasıdır**. Problemi eyni tipli, amma daha kiçik problemə bölür. Yalnız 30-02 sillabusundadır.

## İki məcburi hissə

1. **Baza halı (base case)** — rekursiyanın dayandığı sadə hal.
2. **Rekursiv hal** — funksiya özünü **daha kiçik** arqumentlə çağırır.

Baza halı yoxdursa və ya arqument kiçilmirsə → sonsuz rekursiya → `RecursionError`.

## Faktorial

`n! = n · (n-1) · … · 1`, `0! = 1`, `1! = 1`.

```python
def fact(n):
    if n <= 1:
        return 1
    return n * fact(n - 1)
print(fact(5), fact(1), fact(0))
# → 120 1 1
```

### Çağırışları izləmək

`fact(4)`:

```text
fact(4) = 4 * fact(3)
              fact(3) = 3 * fact(2)
                            fact(2) = 2 * fact(1)
                                          fact(1) = 1      ← baza halı
                            fact(2) = 2 * 1 = 2
              fact(3) = 3 * 2 = 6
fact(4) = 4 * 6 = 24
```

Çağırışlar aşağı enir, nəticələr yuxarı qayıdır.

## Cəm

```python
def total(n):
    if n == 0:
        return 0
    return n + total(n - 1)
print(total(4))
# → 10
```

## Fibonaççi

`0, 1, 1, 2, 3, 5, 8, 13…` — hər ədəd əvvəlki ikisinin cəmidir:

```python
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
print([fib(i) for i in range(8)])
# → [0, 1, 1, 2, 3, 5, 8, 13]
```

Bu versiya yavaşdır — eyni dəyərləri dəfələrlə hesablayır. `fib(30)` milyonlarla çağırış edir. İmtahan üçün işləmə prinsipini bilmək kifayətdir.

## Çap sırası — tələ

print rekursiv çağırışdan **əvvəl** və ya **sonra** olması nəticəni tərsinə çevirir:

```python
def down(n):
    if n == 0:
        return
    print(n, end=" ")
    down(n - 1)
def up(n):
    if n == 0:
        return
    up(n - 1)
    print(n, end=" ")
down(3)
print("|", end=" ")
up(3)
print()
# → 3 2 1 | 1 2 3
```

`up`-da print, bütün daxili çağırışlar bitəndən sonra, "geri qayıdış" zamanı işləyir.

## Baza halı olmayanda

```text
def bad(n):
    return n + bad(n - 1)     # baza halı yoxdur
bad(5)                         # RecursionError: maximum recursion depth exceeded
```

Python təxminən 1000 dərinlikdən sonra dayandırır.

Arqument kiçilməyəndə də eyni şey:

```text
def bad(n):
    if n == 0:
        return 0
    return bad(n + 1)          # n böyüyür, heç vaxt 0 olmur
```

## Rəqəmlərin cəmi — rekursiv

```python
def digit_sum(n):
    if n < 10:
        return n
    return n % 10 + digit_sum(n // 10)
print(digit_sum(4071))
# → 12
```

Gün 12-də `while` ilə etdiyimizi rekursiya ilə etdik.

## Rekursiya və dövr

Hər rekursiyanı dövrlə yazmaq olar. Rekursiya ağac kimi strukturlarda daha təbiidir, amma yaddaş və sürət baxımından dövr çox vaxt daha effektivdir.

## Qısa xülasə

- Baza halı + kiçilən rekursiv çağırış.
- Baza halı yoxdursa və ya arqument kiçilmirsə → RecursionError.
- Çağırışları kağızda pillə-pillə yaz.
- print rekursiv çağırışdan sonra gəlirsə, sıra tərsinə olur.
''')

D = [28]
out("02", 4, 'def up(n):\n    if n == 0:\n        return\n    up(n - 1)\n    print(n, end=" ")\n\nup(3)', ["1 2 3", "3 2 1", "0 1 2 3", "3"], 0,
    "print rekursiv çağırışdan sonradır, ona görə geri qayıdışda kiçikdən böyüyə çap olunur.", d=D)
out("02", 4, 'def down(n):\n    if n == 0:\n        return\n    print(n, end=" ")\n    down(n - 1)\n\ndown(3)', ["3 2 1", "1 2 3", "3 2 1 0", "0"], 0,
    "print çağırışdan əvvəldir — böyükdən kiçiyə.", d=D)
out("02", 4, "def fib(n):\n    if n < 2:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nprint(fib(6))", ["8", "5", "13", "6"], 0,
    "0, 1, 1, 2, 3, 5, 8 — fib(6) = 8.", d=D)
out("02", 4, "def digit_sum(n):\n    if n < 10:\n        return n\n    return n % 10 + digit_sum(n // 10)\n\nprint(digit_sum(352))", ["10", "352", "253", "5"], 0,
    "2 + 5 + 3 = 10.", d=D)
out("02", 4, "def bad(n):\n    return n + bad(n - 1)\n\nprint(bad(3))", ["6", "0", "RecursionError", "None"], 2,
    "Baza halı yoxdur → sonsuz rekursiya → RecursionError.", text="What happens when the following code is run?", d=D)
out("02", 4, "def f(n):\n    if n <= 0:\n        return 1\n    return f(n - 2) * 2\n\nprint(f(5))", ["8", "16", "4", "32"], 0,
    "f(5) = 2·f(3) = 4·f(1) = 8·f(-1) = 8·1 = 8.", d=D)
concept("02", 4, "What is required for a recursive function to terminate properly?", [
    "A global variable", "A base case that is eventually reached", "A for loop inside the function", "At least two parameters"], 1,
    "Baza halı olmalı və rekursiv çağırışlar ona doğru getməlidir.", d=D)

# ════════════════════ GÜN 29 ════════════════════
lesson(29, "Generatorlar (əsaslar)", r'''
**Generator** — dəyərləri **bir-bir, lazım olduqca** istehsal edən funksiyadır. `return` əvəzinə `yield` istifadə olunur. 30-02 sillabusunda var.

## yield

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1
for x in countdown(3):
    print(x, end=" ")
print()
# → 3 2 1
```

`yield` dəyəri verir və funksiyanı **dondurur**. Növbəti dəyər istənəndə, funksiya qaldığı yerdən davam edir. `return` isə funksiyanı tamamilə bitirir.

## Generator obyekti

`yield` olan funksiyanı çağırmaq kodu **işlətmir** — generator obyekti qaytarır:

```python
def gen():
    print("başladı")
    yield 1
    yield 2
g = gen()
print(type(g).__name__)
print(next(g))
print(next(g))
# → generator
# → başladı
# → 1
# → 2
```

Diqqət: `"başladı"` `gen()` çağırılanda yox, ilk `next()`-də çap olundu.

Dəyərlər bitəndə `next()` → `StopIteration`. `for` dövrü bunu özü idarə edir.

## list() ilə bütün dəyərləri yığmaq

```python
def evens(limit):
    for i in range(0, limit, 2):
        yield i
print(list(evens(9)))
print(sum(evens(9)))
# → [0, 2, 4, 6, 8]
# → 20
```

## Generator bir dəfəlikdir

Dəyərlər bir dəfə istehsal olunur. İkinci dəfə gəzəndə boşdur:

```python
def three():
    yield 1
    yield 2
    yield 3
g = three()
print(list(g))
print(list(g))
# → [1, 2, 3]
# → []
```

Yenidən lazımdırsa, funksiyanı təzədən çağır: `list(three())`.

## return və yield fərqi

```python
def with_return():
    for i in range(3):
        return i
def with_yield():
    for i in range(3):
        yield i
print(with_return())
print(list(with_yield()))
# → 0
# → [0, 1, 2]
```

`return` ilk iterasiyada funksiyanı bitirdi. `yield` hər iterasiyada bir dəyər verdi.

## Generatorda return

Generatorda `return` generatoru **dayandırır**:

```python
def first_two(items):
    count = 0
    for x in items:
        if count == 2:
            return
        yield x
        count += 1
print(list(first_two("abcde")))
# → ['a', 'b']
```

## Niyə lazımdır?

Yaddaş qənaəti. Bir milyon elementli siyahı yaddaşda bir milyon element saxlayır; generator isə hər an yalnız birini. Böyük faylları sətir-sətir oxumaq, sonsuz ardıcıllıqlar üçün idealdır. `range()` da oxşar prinsiplə — tənbəl (lazy) işləyir.

## Generator ifadəsi — bonus

List comprehension-un mötərizəli forması generator yaradır:

```python
sq = (x * x for x in range(4))
print(type(sq).__name__, list(sq))
# → generator [0, 1, 4, 9]
```

## Qısa xülasə

- `yield` olan funksiya generator qaytarır; çağırış kodu işlətmir.
- Hər `next()` növbəti `yield`-ə qədər işləyir.
- Generator bir dəfəlikdir.
- `list(gen)` hamısını yığır; `return` generatoru dayandırır.
''')

D = [29]
out("02", 4, 'def gen():\n    print("start")\n    yield 1\n\ng = gen()\nprint("created")', ["created", "start\ncreated", "start\n1\ncreated", "1"], 0,
    "Generator funksiyası çağırılanda kod işləmir; yalnız next() və ya dövr onu işə salır.", d=D)
out("02", 4, "def three():\n    yield 1\n    yield 2\n\ng = three()\nprint(list(g), list(g))", ["[1, 2] []", "[1, 2] [1, 2]", "[] []", "[1] [2]"], 0,
    "Generator bir dəfəlikdir; ikinci dəfə boşdur.", d=D)
out("02", 4, "def f():\n    for i in range(3):\n        return i\n\nprint(f())", ["0", "[0, 1, 2]", "2", "None"], 0,
    "return ilk iterasiyada funksiyanı bitirir.", d=D)
out("02", 4, "def evens(limit):\n    for i in range(0, limit, 2):\n        yield i\n\nprint(sum(evens(7)))", ["12", "6", "20", "[0, 2, 4, 6]"], 0,
    "0 + 2 + 4 + 6 = 12.", d=D)
out("02", 4, 'def first_two(items):\n    n = 0\n    for x in items:\n        if n == 2:\n            return\n        yield x\n        n += 1\n\nprint(list(first_two("abc")))', ["['a', 'b']", "['a', 'b', 'c']", "['a']", "None"], 0,
    "İki dəyərdən sonra return generatoru dayandırır.", d=D)
out("02", 4, "def g():\n    yield 1\n    yield 2\n\nit = g()\nprint(next(it) + next(it))", ["3", "1", "12", "StopIteration"], 0,
    "Hər next() növbəti yield-in dəyərini verir: 1 + 2 = 3.", d=D)

# ════════════════════ GÜN 30 ════════════════════
lesson(30, "Exceptions", r'''
Son mövzu: **xətalar (exceptions)**. 30-02 imtahanında try-except, except budaqlarının sırası və **xəta iyerarxiyası** soruşulur.

## Exception nədir?

İcra zamanı baş verən xəta. Tutulmasa, proqram dayanır və traceback çap olunur:

```text
print(10 / 0)          # ZeroDivisionError: division by zero
```

## Əsas daxili xətalar

| Xəta | Nə vaxt | Nümunə |
|---|---|---|
| `ZeroDivisionError` | sıfıra bölmə | `1 / 0`, `5 % 0` |
| `ValueError` | tip düzgün, dəyər yararsız | `int("abc")` |
| `TypeError` | uyğunsuz tip | `"a" + 1`, `len(5)` |
| `IndexError` | olmayan indeks | `[1, 2][5]` |
| `KeyError` | olmayan açar | `{}["x"]` |
| `NameError` | təyin olunmamış ad | `print(xyz)` |
| `AttributeError` | olmayan atribut/metod | `(1, 2).append(3)` |

## try-except

```python
try:
    x = int("abc")
    print("bu çap olunmur")
except ValueError:
    print("rəqəm deyil")
print("proqram davam edir")
# → rəqəm deyil
# → proqram davam edir
```

Xəta baş verən kimi `try`-ın **qalanı atlanır**, uyğun `except` işləyir, sonra kod davam edir. Xəta olmasa, `except` işləmir.

## Bir neçə except

```python
def safe(a, b):
    try:
        return int(a) / int(b)
    except ValueError:
        return "pis dəyər"
    except ZeroDivisionError:
        return "sıfıra bölmə"
print(safe("10", "2"), safe("x", "2"), safe("1", "0"))
# → 5.0 pis dəyər sıfıra bölmə
```

Bir except-də bir neçə tip — **tuple** ilə:

```python
try:
    [1][5]
except (IndexError, KeyError):
    print("axtarış xətası")
# → axtarış xətası
```

Adsız `except:` hər şeyi tutur. O, **sonuncu** olmalıdır, əks halda `SyntaxError`.

## Xəta iyerarxiyası

Xətalar sinif ağacı təşkil edir. Valideyn sinfi tutan except **bütün alt siniflərini** də tutur:

```text
BaseException
 ├── SystemExit
 ├── KeyboardInterrupt
 └── Exception
      ├── ArithmeticError
      │    ├── ZeroDivisionError
      │    └── OverflowError
      ├── LookupError
      │    ├── IndexError
      │    └── KeyError
      ├── NameError
      │    └── UnboundLocalError
      ├── TypeError
      └── ValueError
```

Yadda saxla:

- **BaseException** — ən üst.
- **KeyboardInterrupt** (Ctrl+C) və **SystemExit** birbaşa BaseException-dan gəlir — `except Exception` onları tutmur.
- **ArithmeticError** → ZeroDivisionError.
- **LookupError** → IndexError, KeyError.

```python
try:
    {"a": 1}["b"]
except LookupError:
    print("LookupError tutdu")
try:
    5 % 0
except ArithmeticError:
    print("ArithmeticError tutdu")
# → LookupError tutdu
# → ArithmeticError tutdu
```

## except-lərin sırası

Except-lər **yuxarıdan aşağı** yoxlanır, **ilk uyğun** işləyir. Ümumi xəta yuxarıda olarsa, spesifik budaq heç vaxt işləməz:

```python
try:
    1 / 0
except ArithmeticError:
    print("A")
except ZeroDivisionError:
    print("Z")
# → A
```

Düzgün sıra: **əvvəl spesifik, sonra ümumi**.

## Xətanın funksiyalardan keçməsi (propagation)

Funksiyada tutulmayan xəta çağıran koda ötürülür. Kim tutsa, orada işlənir:

```python
def level2():
    return [1, 2][9]
def level1():
    return level2()
try:
    level1()
except IndexError:
    print("ən yuxarıda tutuldu")
# → ən yuxarıda tutuldu
```

Bu, məsuliyyəti **ötürmək** deməkdir: aşağı səviyyəli funksiya xətanı özü həll etmir, onu çağırana həvalə edir.

Funksiya xətanı özü tutarsa, kənara çıxmır:

```python
def safe_div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return 0
print(safe_div(6, 3), safe_div(1, 0))
# → 2.0 0
```

## Axın sualları

```python
try:
    print("1")
    x = [1, 2][2]
    print("2")
except IndexError:
    print("3")
except:
    print("4")
print("5")
# → 1
# → 3
# → 5
```

## Qısa xülasə

- Xəta baş verəndə try-ın qalanı atlanır, ilk uyğun except işləyir.
- İyerarxiya: BaseException → Exception → ArithmeticError/LookupError → konkret xətalar.
- Spesifik except-ləri ümumilərdən əvvəl yaz; adsız except sonda.
- Tutulmayan xəta funksiyalardan yuxarı ötürülür.
''')

D = [30]
out("02", 4, 'try:\n    print("1")\n    x = [1, 2][2]\n    print("2")\nexcept IndexError:\n    print("3")\nexcept:\n    print("4")\nprint("5")', ["1\n3\n5", "1\n2\n3\n5", "1\n3\n4\n5", "3\n5"], 0,
    "Xətadan sonra try-ın qalanı atlanır, ilk uyğun except işləyir.", d=D)
out("02", 4, 'try:\n    {"a": 1}["b"]\nexcept IndexError:\n    print("I")\nexcept LookupError:\n    print("L")', ["L", "I", "KeyError", "I\nL"], 0,
    "KeyError IndexError deyil, amma LookupError-un alt sinfidir.", d=D)
out("02", 4, 'def level2():\n    return 1 / 0\n\ndef level1():\n    return level2()\n\ntry:\n    level1()\nexcept ArithmeticError:\n    print("caught")', ["caught", "ZeroDivisionError", "Nothing is printed", "None"], 0,
    "Xəta funksiyalardan yuxarı ötürülür və ArithmeticError kimi tutulur.", d=D)
out("02", 4, 'try:\n    len(5)\nexcept ValueError:\n    print("V")\nexcept TypeError:\n    print("T")', ["T", "V", "5", "1"], 0,
    "int-in uzunluğu yoxdur — uyğunsuz tip → TypeError.", d=D)
out("02", 4, 'def safe_div(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return 0\n\nprint(safe_div(6, 3), safe_div(1, 0))', ["2.0 0", "2 0", "2.0 ZeroDivisionError", "2.0 None"], 0,
    "Funksiya xətanı özü tutur və 0 qaytarır.", d=D)
concept("02", 4, "Which exception is NOT caught by except Exception:?", [
    "ValueError", "ZeroDivisionError", "KeyboardInterrupt", "KeyError"], 2,
    "KeyboardInterrupt birbaşa BaseException-dan törəyir, Exception-dan yox.", mono=True, d=D)
concept("02", 4, "What is wrong with placing a bare except: before except ValueError:?", [
    "Nothing, the order does not matter",
    "It causes a SyntaxError because a bare except must be last",
    "ValueError will be caught twice",
    "It only works in Python 2"], 1,
    "Adsız except sonuncu olmalıdır, əks halda kod SyntaxError verir.", d=D)
out("02", 4, 'try:\n    int("x")\nexcept (TypeError, ValueError):\n    print("bad")', ["bad", "ValueError", "TypeError", "Nothing is printed"], 0,
    "Tuple ilə bir except bir neçə xəta tipini tutur.", d=D)

# ════════════════════ GÜN 31 ════════════════════
lesson(31, "Məşq testləri və imtahan strategiyası", r'''
Bu gün yeni mövzu yoxdur. Məqsəd: real şəraitdə **tam 40 dəqiqəlik sınaqlar** keçmək və zəif yerləri bağlamaq. Aşağıdakı düymə ilə PCEP-30-02 imtahan simulyasiyasını başlat.

## İmtahan formatı (PCEP-30-02)

| | |
|---|---|
| Sual sayı | 30 |
| Vaxt | 40 dəqiqə (+ 5 dəq NDA/təlimat) |
| Keçid həddi | 70% |
| Bloklar | Əsaslar 7, İdarəetmə 8, Kolleksiyalar 7, Funksiyalar 8 |
| Sual tipləri | tək seçim, çoxlu seçim, boşluq doldurma, sürükləmə, kod sıralama |

Sual başına təxminən **80 saniyə** düşür.

## Bugünkü plan

1. **Sınaq 1** — tam imtahan rejimi, 40 dəqiqə, fasiləsiz.
2. Nəticədə **səhvləri** tək-tək oxu. Hər səhv üçün özündən soruş: qaydanı bilmədim, yoxsa diqqətsizlik etdim?
3. "Səhvləri məşq et" düyməsi ilə səhv sualları yenidən həll et.
4. Ən zəif bölmənin dərslərinə qayıt (məsələn, slicing → Gün 18).
5. **Sınaq 2** — yenə tam imtahan.

Hədəf: ardıcıl iki-üç sınaqda **80%+**.

## Strategiya

**Vaxt.** Çətin suala ilişib qalma. İşarələ, keç, sonda qayıt. Boş sual səhv sayılır — vaxt bitməzdən əvvəl hamısını cavablandır, təxmini də olsa.

**Kod suallarında.** Kodu başında icra etmə — kağızda yaz:
- Dəyişənlər üçün izləmə cədvəli qur (Gün 12).
- Dövrlərdə hər iterasiyanı ayrıca sətirdə yaz.
- `end=""` və `sep=` parametrlərinə diqqət.

**Tələ siyahısı — imtahandan əvvəl bir də bax:**

| Mövzu | Tələ |
|---|---|
| Operatorlar | `2 ** 3 ** 2 = 512`, `-2 ** 2 = -4`, `-7 // 2 = -4`, `^` qüvvət deyil |
| Tiplər | `/` həmişə float, `int("3.5")` → ValueError, `input()` string |
| Məntiq | `and`/`or` operand qaytarır, `not` > `and` > `or` |
| range | stop daxil deyil, uyğunsuz istiqamət → boş |
| Dövr-else | else = "break olmadısa", dövr heç işləməsə də işləyir |
| Slicing | IndexError vermir, `[::-1]` tərsinə |
| Siyahı | `b = a` kopya deyil, `sort()` None qaytarır |
| Tuple | `(5)` int, `(5,)` tuple |
| Lüğət | `in` açarları yoxlayır, olmayan açar → KeyError |
| Funksiya | return yoxdursa None, default-lu parametrlər sonda |
| Scope | funksiyada mənimsədilən ad lokaldır → UnboundLocalError |
| Xətalar | spesifik except əvvəl, KeyboardInterrupt Exception deyil |

## İmtahan günü

- Kimlik sənədini hazırla, internet və kameranı yoxla (onlayn imtahandırsa).
- İlk 5 dəqiqə NDA və təlimatdır — vaxtdan çıxılmır.
- Suallar arasında geri qayıtmaq olar, təhvildən əvvəl gözdən keçirmə ekranı var.
- Nəticə dərhal göstərilir.

Uğurlar, Maga. Hazırsan.
''')
