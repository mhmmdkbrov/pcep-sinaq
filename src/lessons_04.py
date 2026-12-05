from qlib import *

# ════════════════════ GÜN 17 ════════════════════
lesson(17, "List əsasları", r'''
**3-cü blok** başlayır: məlumat kolleksiyaları. Siyahı (list) Python-un ən çox istifadə olunan strukturudur. Carrus stokundakı məhsulların siyahısını düşün — hər məhsul bir element, sıra vacibdir, siyahı dəyişə bilər.

## Siyahı yaratmaq

```python
products = ["yağ", "antifriz", "şampun"]
prices = [12.5, 8, 4.75]
mixed = [1, "iki", 3.0, True, None]
empty = []
print(len(products), len(mixed), len(empty))
# → 3 5 0
```

- Kvadrat mötərizə `[ ]`, elementlər vergüllə.
- Fərqli tiplər eyni siyahıda ola bilər.
- `len()` elementlərin sayını verir.

`list()` funksiyası ilə də yaratmaq olar:

```python
print(list("abc"), list(range(4)), list())
# → ['a', 'b', 'c'] [0, 1, 2, 3] []
```

## İndeksləmə

İlk elementin indeksi **0**-dır, sonuncunun `len - 1`:

```python
a = ["A", "B", "C", "D", "E"]
print(a[0], a[2], a[4])
print(a[len(a) - 1])
# → A C E
# → E
```

### Mənfi indekslər

Sondan sayır: `-1` sonuncu, `-2` sondan ikinci:

```python
a = ["A", "B", "C", "D", "E"]
print(a[-1], a[-2], a[-5])
# → E D A
```

İndeks cədvəli:

| Element | A | B | C | D | E |
|---|---|---|---|---|---|
| Müsbət | 0 | 1 | 2 | 3 | 4 |
| Mənfi | -5 | -4 | -3 | -2 | -1 |

### IndexError

Mövcud olmayan indeks xəta verir:

```text
a = [1, 2, 3]
print(a[3])     # IndexError: list index out of range
print(a[-4])    # IndexError
```

Ən çox səhv: `a[len(a)]` — son indeks `len(a) - 1`-dir.

## Elementi dəyişmək

Siyahı **dəyişkəndir (mutable)** — elementləri yerində dəyişmək olar:

```python
stock = [5, 0, 12]
stock[1] = 20
stock[-1] += 3
print(stock)
# → [5, 20, 15]
```

## in və not in

Elementin siyahıda olub-olmadığını yoxlayır:

```python
cart = ["yağ", "filtr"]
print("yağ" in cart, "şam" in cart, "filtr" not in cart)
# → True False False
```

`in` bütöv elementi axtarır: `"ya" in ["yağ"]` → `False` (string-də isə alt-sətir axtarır — Gün 24).

## Siyahını gəzmək

```python
prices = [10, 25, 7]
total = 0
for p in prices:
    total += p
print(total, total / len(prices))
# → 42 14.0
```

İndekslə:

```python
names = ["Ali", "Nər"]
for i in range(len(names)):
    names[i] = names[i].upper()
print(names)
# → ['ALI', 'NƏR']
```

Diqqət: `for x in lst: x = ...` siyahını **dəyişmir** (x sadəcə kopyadır). Dəyişmək üçün indeks lazımdır.

```python
nums = [1, 2, 3]
for x in nums:
    x *= 10
print(nums)
# → [1, 2, 3]
```

## + və * siyahılarda

```python
print([1, 2] + [3], [0] * 4, ["a"] * 2 + ["b"])
# → [1, 2, 3] [0, 0, 0, 0] ['a', 'a', 'b']
```

## Daxili funksiyalar

```python
nums = [4, 9, 1, 7]
print(len(nums), min(nums), max(nums), sum(nums))
# → 4 1 9 21
```

## Qısa xülasə

- İndeks 0-dan başlayır; -1 sonuncudur; sərhəddən kənar → `IndexError`.
- Siyahı mutable-dır: `lst[i] = yeni`.
- `in` / `not in` bütöv elementi yoxlayır.
- `for x in lst` ilə x-i dəyişmək siyahını dəyişmir.
''')

D = [17]
out("both", 3, 'a = ["A", "B", "C", "D", "E"]\nprint(a[-5], a[len(a) - 1])', ["A E", "E A", "IndexError", "A D"], 0,
    "a[-5] birinci, a[len - 1] sonuncu elementdir.", d=D)
out("both", 3, "a = [1, 2, 3]\nprint(a[3])", ["3", "None", "IndexError", "[]"], 2,
    "Son indeks 2-dir; 3 → IndexError.", text="What happens when the following code is run?", d=D)
out("both", 3, "nums = [1, 2, 3]\nfor x in nums:\n    x *= 10\nprint(nums)", ["[1, 2, 3]", "[10, 20, 30]", "[1, 2, 30]", "None"], 0,
    "x sadəcə elementin dəyərini alır; onu dəyişmək siyahıya təsir etmir.", d=D)
out("both", 3, "stock = [5, 0, 12]\nstock[1] = 20\nstock[-1] += 3\nprint(stock)", ["[5, 20, 15]", "[5, 20, 12]", "[5, 0, 15]", "TypeError"], 0,
    "Siyahı mutable-dır: indeks 1 → 20, sonuncu 12 + 3 = 15.", d=D)
out("both", 3, 'print("ya" in ["yağ", "filtr"])', ["False", "True", "TypeError", "ya"], 0,
    "Siyahıda in bütöv elementi axtarır; \"ya\" adlı element yoxdur.", d=D)
out("both", 3, 'print([0] * 3 + [1], len(["a"] * 4))', ["[0, 0, 0, 1] 4", "[1, 1, 1] 4", "[0, 3, 1] 1", "[0, 0, 0, 1] 1"], 0,
    "[0] * 3 = [0, 0, 0], + [1] birləşdirir; [\"a\"] * 4 dörd elementlidir.", d=D)
out("both", 3, "nums = [4, 9, 1, 7]\nprint(max(nums) - min(nums), sum(nums))", ["8 21", "3 21", "8 20", "5 21"], 0,
    "9 - 1 = 8, cəmi 21.", d=D)

# ════════════════════ GÜN 18 ════════════════════
lesson(18, "Slicing", r'''
**Slicing (kəsik)** — ardıcıllığın bir hissəsini götürməkdir. List, string və tuple-da eyni işləyir. İmtahanda demək olar ki, hər dəfə 1–2 slicing sualı gəlir, xüsusən mənfi addımla.

## Sintaksis

`ardıcıllıq[start:stop:step]`

- `start` — daxildir (default: əvvəl).
- `stop` — **daxil deyil** (default: son).
- `step` — addım (default: 1).

```python
a = [0, 1, 2, 3, 4, 5, 6, 7]
print(a[2:5])
print(a[:3])
print(a[5:])
print(a[:])
# → [2, 3, 4]
# → [0, 1, 2]
# → [5, 6, 7]
# → [0, 1, 2, 3, 4, 5, 6, 7]
```

Faydalı qayda: `a[:n]` ilk n element, `a[n:]` ilk n-dən sonrakılar. `a[:n] + a[n:]` həmişə bütöv siyahıdır.

## Mənfi indekslərlə

```python
a = [0, 1, 2, 3, 4, 5, 6, 7]
print(a[-3:])
print(a[:-2])
print(a[1:-1])
print(a[-4:-1])
# → [5, 6, 7]
# → [0, 1, 2, 3, 4, 5]
# → [1, 2, 3, 4, 5, 6]
# → [4, 5, 6]
```

## Addım (step)

```python
a = [0, 1, 2, 3, 4, 5, 6, 7]
print(a[::2])
print(a[1::3])
print(a[1:6:2])
# → [0, 2, 4, 6]
# → [1, 4, 7]
# → [1, 3, 5]
```

## Mənfi addım — geriyə

Addım mənfidirsə, start **sağda**, stop **solda** olmalıdır. Defaultlar da dəyişir: start = son, stop = əvvəlin də əvvəli.

```python
a = [0, 1, 2, 3, 4, 5, 6, 7]
print(a[::-1])
print(a[::-2])
print(a[6:2:-1])
print(a[-2:-6:-2])
# → [7, 6, 5, 4, 3, 2, 1, 0]
# → [7, 5, 3, 1]
# → [6, 5, 4, 3]
# → [6, 4]
```

`a[6:2:-1]`: 6-dan başla, geriyə get, 2-yə çatmadan dayan → 6, 5, 4, 3.

## Slicing heç vaxt IndexError vermir

İndeksləmədən fərqli olaraq, sərhəddən kənar slice sadəcə mövcud hissəni qaytarır:

```python
a = [1, 2, 3]
print(a[1:100])
print(a[5:])
print(a[2:1])
print(a[0:3:-1])
# → [2, 3]
# → []
# → []
# → []
```

Son ikisi boşdur: istiqamət uyğun deyil. `a[0:3:-1]` — 0-dan 3-ə **geriyə** getmək olmur.

`step = 0` isə `ValueError` verir.

## String-də slicing

Tamamilə eyni qaydalar:

```python
s = "Python"
print(s[1:4], s[-3:], s[::-1], s[::2])
# → yth hon nohtyP Pto
```

Palindrom yoxlaması: `s == s[::-1]`.

```python
w = "level"
print(w == w[::-1])
# → True
```

## Slice yeni obyekt yaradır

`a[:]` siyahının **kopyasını** yaradır (Gün 20-də ətraflı):

```python
a = [1, 2, 3]
b = a[:]
b[0] = 99
print(a, b)
# → [1, 2, 3] [99, 2, 3]
```

## Slice ilə dəyişmək və silmək

```python
a = [0, 1, 2, 3, 4, 5]
a[1:3] = ["x", "y", "z"]
print(a)
del a[::2]
print(a)
# → [0, 'x', 'y', 'z', 3, 4, 5]
# → ['x', 'z', 4]
```

## Necə hesablamalı (imtahan üçün)

1. İndeksləri elementlərin altına yaz.
2. Addımın işarəsinə bax: müsbət → soldan sağa, mənfi → sağdan sola.
3. start-dan başla, step əlavə et, stop-a **çatmadan** dayan.

## Qısa xülasə

- `[start:stop:step]` — stop daxil deyil.
- Mənfi addım: start sağda, stop solda; `[::-1]` tərsinə çevirir.
- Slicing IndexError vermir, uyğunsuzluqda boş qaytarır.
- `a[:]` kopya yaradır.
''')

D = [18]
out("both", 3, "a = [0, 1, 2, 3, 4, 5, 6, 7]\nprint(a[6:2:-1])", ["[6, 5, 4, 3]", "[6, 5, 4, 3, 2]", "[]", "[2, 3, 4, 5]"], 0,
    "6-dan geriyə, 2-yə çatmadan: 6, 5, 4, 3.", d=D)
out("both", 3, "a = [0, 1, 2, 3, 4, 5, 6, 7]\nprint(a[-2:-6:-2])", ["[6, 4]", "[6, 4, 2]", "[]", "[2, 4]"], 0,
    "İndeks -2 (6)-dan geriyə 2 addımla: 6, 4; -6 (2) daxil deyil.", d=D)
out("both", 3, "a = [1, 2, 3]\nprint(a[1:100], a[5:])", ["[2, 3] []", "IndexError", "[2, 3] None", "[1, 2, 3] []"], 0,
    "Slicing sərhəddən kənara çıxanda xəta vermir.", d=D)
out("both", 3, "a = [1, 2, 3, 4]\nprint(a[0:3:-1])", ["[]", "[3, 2, 1]", "[1, 2, 3]", "ValueError"], 0,
    "Mənfi addımla 0-dan 3-ə getmək olmur → boş.", d=D)
out("both", 3, 's = "Python"\nprint(s[-3:], s[::2])', ["hon Pto", "hon yhn", "tho Pto", "on Pto"], 0,
    "Son 3 simvol hon; hər ikinci simvol P, t, o.", d=D)
out("both", 3, "a = [0, 1, 2, 3, 4, 5]\ndel a[::2]\nprint(a)", ["[1, 3, 5]", "[0, 2, 4]", "[2, 3, 4, 5]", "[]"], 0,
    "Cüt indekslər (0, 2, 4) silinir, 1, 3, 5 qalır.", d=D)
out("both", 3, 'w = "kayak"\nprint(w == w[::-1], w[1:-1])', ["True aya", "False aya", "True kaya", "True ayak"], 0,
    "kayak palindromdur; [1:-1] ilk və son hərfi atır.", d=D)

# ════════════════════ GÜN 19 ════════════════════
lesson(19, "List metodları", r'''
Siyahının öz funksiyaları — **metodlar** — var. Onlar nöqtə ilə çağırılır: `lst.append(x)`. Əksəriyyəti siyahını **yerində dəyişir** və **None qaytarır**. Bu, ən vacib tələdir.

## Əlavə etmək

```python
a = [1, 2]
a.append(3)
a.insert(0, 0)
a.insert(10, 99)
print(a)
# → [0, 1, 2, 3, 99]
```

- `append(x)` — sona bir element.
- `insert(i, x)` — i indeksinə; qalanlar sağa sürüşür. İndeks böyükdürsə, sona əlavə edir (xəta yox).

`append` ilə `extend` fərqi:

```python
a = [1, 2]
b = [1, 2]
a.append([3, 4])
b.extend([3, 4])
print(a, len(a))
print(b, len(b))
# → [1, 2, [3, 4]] 3
# → [1, 2, 3, 4] 4
```

## Silmək

```python
a = ["a", "b", "c", "b", "d"]
a.remove("b")
print(a)
x = a.pop()
print(x, a)
y = a.pop(0)
print(y, a)
del a[0]
print(a)
# → ['a', 'c', 'b', 'd']
# → d ['a', 'c', 'b']
# → a ['c', 'b']
# → ['b']
```

| Üsul | Nəyə görə silir | Nə qaytarır | Xəta |
|---|---|---|---|
| `remove(x)` | **dəyərə** görə, ilk rast gələni | None | yoxdursa `ValueError` |
| `pop()` | son elementi | silinən elementi | boşdursa `IndexError` |
| `pop(i)` | **indeksə** görə | silinən elementi | `IndexError` |
| `del a[i]` | indeksə görə (açar söz) | — | `IndexError` |
| `clear()` | hamısını | None | — |

## Axtarmaq və saymaq

```python
a = [3, 7, 3, 9, 3]
print(a.index(3), a.index(9), a.count(3), a.count(5))
# → 0 3 3 0
```

`index(x)` ilk mövqeyi qaytarır; element yoxdursa → `ValueError`.

## Sıralamaq və tərsinə çevirmək

```python
a = [4, 1, 3, 2]
a.sort()
print(a)
a.sort(reverse=True)
print(a)
a.reverse()
print(a)
# → [1, 2, 3, 4]
# → [4, 3, 2, 1]
# → [1, 2, 3, 4]
```

### sort() və sorted() fərqi

| | `lst.sort()` | `sorted(lst)` |
|---|---|---|
| Nədir | metod | funksiya |
| Orijinal | dəyişir | dəyişmir |
| Qaytarır | **None** | yeni siyahı |

```python
a = [3, 1, 2]
b = sorted(a)
c = a.sort()
print(a, b, c)
# → [1, 2, 3] [1, 2, 3] None
```

**Klassik tələ:** `a = a.sort()` → indi `a` None-dur!

```python
a = [3, 1, 2]
a = a.sort()
print(a)
# → None
```

Eyni şey `append`, `reverse`, `insert`, `remove`, `extend` üçün də keçərlidir — hamısı None qaytarır.

Fərqli tipləri sıralamaq olmaz: `[1, "a"].sort()` → `TypeError`. String-lər əlifba (simvol kodu) sırasıyla sıralanır, böyük hərflər kiçiklərdən əvvəl:

```python
print(sorted(["banana", "Apple", "cherry"]))
# → ['Apple', 'banana', 'cherry']
```

## Faydalı funksiyalar

```python
a = [5, 2, 8]
print(len(a), min(a), max(a), sum(a), sorted(a, reverse=True))
# → 3 2 8 15 [8, 5, 2]
```

## Addım-addım nümunə

```python
a = [1, 2, 3]
a.append(a[0] + a[-1])
a.insert(1, a.pop())
a.remove(3)
print(a)
# → [1, 4, 2]
```

1. `a[0] + a[-1]` = 4 → `[1, 2, 3, 4]`
2. `a.pop()` = 4, `insert(1, 4)` → `[1, 4, 2, 3]`
3. `remove(3)` → `[1, 4, 2]`

## Qısa xülasə

- append/insert/extend/remove/sort/reverse yerində dəyişir və **None** qaytarır.
- pop silinən elementi qaytarır.
- remove dəyərə, pop/del indeksə görə silir.
- `sorted()` yeni siyahı, `sort()` None.
''')

D = [19]
out("both", 3, "a = [1, 2]\na.insert(10, 99)\nprint(a)", ["[1, 2, 99]", "IndexError", "[99, 1, 2]", "[1, 2]"], 0,
    "insert böyük indeksdə xəta vermir, sona əlavə edir.", d=D)
out("both", 3, "a = [1, 2]\na.append([3, 4])\nprint(len(a))", ["3", "4", "2", "TypeError"], 0,
    "append siyahını bir element kimi əlavə edir: [1, 2, [3, 4]].", d=D)
out("both", 3, 'a = ["a", "b", "c", "b"]\na.remove("b")\nprint(a)', ["['a', 'c', 'b']", "['a', 'c']", "['a', 'b', 'c']", "ValueError"], 0,
    "remove yalnız ilk rast gələni silir.", d=D)
out("both", 3, "a = [3, 1, 2]\na = a.sort()\nprint(a)", ["None", "[1, 2, 3]", "[3, 1, 2]", "TypeError"], 0,
    "sort() None qaytarır; a-ya None mənimsədilir.", d=D)
out("both", 3, "a = [1, 2, 3]\nx = a.pop(0)\nprint(x, a)", ["1 [2, 3]", "3 [1, 2]", "None [2, 3]", "0 [1, 2, 3]"], 0,
    "pop(0) indeks 0-dakı elementi silib qaytarır.", d=D)
out("both", 3, "a = [3, 7, 3, 9]\nprint(a.index(3) + a.count(3))", ["2", "1", "3", "5"], 0,
    "index(3) = 0, count(3) = 2.", d=D)
out("both", 3, 'a = [1, 2]\na.remove(5)', ["Nothing is printed", "None", "ValueError", "IndexError"], 2,
    "remove olmayan dəyərdə ValueError verir.", text="What happens when the following code is run?", d=D)
out("both", 3, "a = [1, 2, 3]\na.append(a[0] + a[-1])\na.insert(1, a.pop())\na.remove(3)\nprint(a)", ["[1, 4, 2]", "[1, 2, 4]", "[4, 1, 2]", "[1, 4, 2, 3]"], 0,
    "[1,2,3,4] → pop 4, insert(1) → [1,4,2,3] → remove(3) → [1,4,2].", d=D)

# ════════════════════ GÜN 20 ════════════════════
lesson(20, "List-in kopyalanması", r'''
Bu gün Python-un ən çox çaşdıran mövzusudur. Gün 5-də dedik ki, dəyişən **etiketdir**. İndi bunun nəticəsini görəcəksən.

## b = a kopyalamır

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)
print(a is b)
# → [1, 2, 3, 4]
# → True
```

`b = a` yeni siyahı yaratmır. İndi **eyni siyahının iki adı** var. Biri ilə dəyişsən, digərində də görünür.

Analogiya: Carrus anbarının Google Sheets faylını həmkarınla **link** ilə paylaşırsan. Sən dəyişiklik edirsən, o da görür — çünki fayl birdir. Kopya isə faylı yükləyib ayrıca nüsxə göndərməkdir.

## is və ==

- `==` — **dəyərlər** eynidirmi?
- `is` — **eyni obyekt**dirmi (yaddaşda eyni yer)?

```python
a = [1, 2]
b = a
c = [1, 2]
print(a == b, a is b)
print(a == c, a is c)
# → True True
# → True False
```

## Kopya yaratmağın üç yolu

```python
a = [1, 2, 3]
b = a[:]
c = list(a)
d = a.copy()
b.append("b")
c.append("c")
d.append("d")
print(a, b, c, d)
# → [1, 2, 3] [1, 2, 3, 'b'] [1, 2, 3, 'c'] [1, 2, 3, 'd']
```

Hər üçü yeni siyahı yaradır. Orijinal dəyişmir.

## Yenidən mənimsətmə ilə dəyişmə fərqi

Bu ikisini qarışdırma:

```python
a = [1, 2]
b = a
b = [9, 9]
print(a)
a2 = [1, 2]
b2 = a2
b2[0] = 9
print(a2)
# → [1, 2]
# → [9, 2]
```

- `b = [9, 9]` — b etiketini **yeni** siyahıya keçirdik; a-ya təsir yoxdur.
- `b2[0] = 9` — **eyni** siyahını dəyişdik; a2 də dəyişdi.

## += siyahıda yerində işləyir

```python
a = [1, 2]
b = a
b += [3]
print(a)
c = [1, 2]
d = c
d = d + [3]
print(c)
# → [1, 2, 3]
# → [1, 2]
```

`b += [3]` mövcud siyahını genişləndirir (extend kimi). `d = d + [3]` isə yeni siyahı yaradıb d-yə verir.

## Dayaz (shallow) kopya

`a[:]` yalnız **xarici** siyahını kopyalayır. İçindəki siyahılar yenə paylaşılır:

```python
a = [[1, 2], [3, 4]]
b = a[:]
b[0].append(99)
b[1] = "yeni"
print(a)
print(b)
# → [[1, 2, 99], [3, 4]]
# → [[1, 2, 99], 'yeni']
```

- `b[0].append(99)` — daxili siyahı ortaqdır, a-da da görünür.
- `b[1] = "yeni"` — yalnız b-nin xarici siyahısı dəyişdi.

## Funksiyaya ötürmək

Siyahını funksiyaya verəndə də kopya yaranmır:

```python
def add_item(lst):
    lst.append("yeni")
stock = ["yağ"]
add_item(stock)
print(stock)
# → ['yağ', 'yeni']
```

## [[0] * 3] * 3 tələsi

```python
grid = [[0] * 3] * 3
grid[0][0] = 1
print(grid)
# → [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
```

`* 3` eyni daxili siyahının üç linkini yaradır. Düzgün yol — list comprehension (sabah):

```python
grid = [[0] * 3 for _ in range(3)]
grid[0][0] = 1
print(grid)
# → [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

## Qısa xülasə

- `b = a` — eyni siyahı, iki ad. `is` → True.
- Kopya: `a[:]`, `list(a)`, `a.copy()`.
- `b = yeni` a-ya təsir etmir; `b[i] = ...`, `b.append()`, `b += ...` təsir edir.
- Kopya dayazdır: daxili siyahılar paylaşılır.
''')

D = [20]
out("both", 3, "a = [1, 2]\nb = a\nb = [9, 9]\nprint(a)", ["[1, 2]", "[9, 9]", "[9, 2]", "None"], 0,
    "b-yə yeni siyahı mənimsədildi; a köhnə siyahıya işarə etməyə davam edir.", d=D)
out("both", 3, "a = [1, 2]\nb = a\nb += [3]\nprint(a)", ["[1, 2, 3]", "[1, 2]", "[1, 2, [3]]", "TypeError"], 0,
    "Siyahıda += yerində genişləndirir, a və b eyni siyahıdır.", d=D)
out("both", 3, "a = [1, 2]\nb = a\nb = b + [3]\nprint(a)", ["[1, 2]", "[1, 2, 3]", "[3]", "None"], 0,
    "b + [3] yeni siyahı yaradır; a dəyişmir.", d=D)
out("both", 3, "a = [1, 2]\nb = list(a)\nprint(a == b, a is b)", ["True False", "True True", "False False", "False True"], 0,
    "list(a) dəyərcə eyni, amma ayrı obyekt yaradır.", d=D)
out("both", 3, "a = [[1, 2], [3, 4]]\nb = a[:]\nb[0].append(9)\nprint(a[0])", ["[1, 2, 9]", "[1, 2]", "[9]", "[[1, 2, 9], [3, 4]]"], 0,
    "a[:] dayaz kopyadır; daxili siyahılar ortaqdır.", d=D)
out("both", 3, "grid = [[0] * 2] * 2\ngrid[0][0] = 1\nprint(grid)", ["[[1, 0], [1, 0]]", "[[1, 0], [0, 0]]", "[[1, 1], [0, 0]]", "[[1, 0]]"], 0,
    "* 2 eyni daxili siyahının iki linkini yaradır.", d=D)
out("both", 3, 'def f(lst):\n    lst.append(0)\n    lst = [5]\n\nx = [1]\nf(x)\nprint(x)', ["[1, 0]", "[5]", "[1]", "[1, 0, 5]"], 0,
    "append orijinal siyahını dəyişir; lst = [5] isə yalnız lokal adı yeni siyahıya keçirir.", d=D)

# ════════════════════ GÜN 21 ════════════════════
lesson(21, "List comprehension və matrislər", r'''
**List comprehension** — siyahını bir sətirdə qurmağın qısa yolu. Matrislər isə siyahıların siyahısıdır. Hər ikisi 30-02 imtahanında var (30-03-də comprehension yoxdur, amma matrislər var).

## Dövrdən comprehension-a

Adi dövr:

```python
squares = []
for x in range(5):
    squares.append(x * x)
print(squares)
# → [0, 1, 4, 9, 16]
```

Eyni şey comprehension ilə:

```python
squares = [x * x for x in range(5)]
print(squares)
# → [0, 1, 4, 9, 16]
```

Forma: `[ifadə for dəyişən in ardıcıllıq]`

## Şərtli comprehension (filtr)

`if` sonda gəlir və elementləri **süzür**:

```python
nums = [5, 12, 7, 20, 3]
big = [n for n in nums if n > 6]
evens = [n * 10 for n in range(10) if n % 2 == 0]
print(big)
print(evens)
# → [12, 7, 20]
# → [0, 20, 40, 60, 80]
```

`if-else` isə **əvvəldə** gəlir və hər elementi çevirir (süzmür):

```python
nums = [5, 12, 7, 20]
labels = ["çox" if n > 10 else "az" for n in nums]
print(labels)
# → ['az', 'çox', 'az', 'çox']
```

Qayda: filtr — `[x for x in a if şərt]`; çevirmə — `[A if şərt else B for x in a]`.

## String-lərlə

```python
words = ["yağ", "filtr", "şam"]
print([w.upper() for w in words])
print([len(w) for w in words])
print([ch for ch in "Carrus" if ch in "aeiou"])
# → ['YAĞ', 'FILTR', 'ŞAM']
# → [3, 5, 3]
# → ['a', 'u']
```

## Matrislər — siyahıların siyahısı

```python
m = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]
print(m[1])
print(m[1][2])
print(m[-1][0])
print(len(m), len(m[0]))
# → [4, 5, 6]
# → 6
# → 7
# → 3 3
```

`m[sətir][sütun]`. Əvvəl sətir, sonra sütun.

### Matrisi gəzmək

```python
m = [[1, 2, 3], [4, 5, 6]]
total = 0
for row in m:
    for x in row:
        total += x
print(total)
diag = [[1, 2], [3, 4]]
print(diag[0][0] + diag[1][1])
# → 21
# → 5
```

### Comprehension ilə matris

```python
grid = [[i * j for j in range(3)] for i in range(3)]
print(grid)
flat = [x for row in grid for x in row]
print(flat)
# → [[0, 0, 0], [0, 1, 2], [0, 2, 4]]
# → [0, 0, 0, 0, 1, 2, 0, 2, 4]
```

İç-içə comprehension: xarici `for` sətirləri, daxili sütunları qurur. "Flat" nümunəsində `for`-lar soldan sağa adi iç-içə dövrlər kimi oxunur.

### Transpoze

```python
m = [[1, 2, 3], [4, 5, 6]]
t = [[row[i] for row in m] for i in range(3)]
print(t)
# → [[1, 4], [2, 5], [3, 6]]
```

## Kub (3D)

```python
cube = [[[0] * 2 for _ in range(2)] for _ in range(2)]
cube[1][0][1] = 7
print(cube)
print(cube[1][0][1])
# → [[[0, 0], [0, 0]], [[0, 7], [0, 0]]]
# → 7
```

`_` — "dəyəri lazım olmayan" dövr dəyişəni üçün konvensiyadır.

## Comprehension dəyişəni kənarda görünmür

```python
x = 100
lst = [x for x in range(3)]
print(x, lst)
# → 100 [0, 1, 2]
```

Adi `for`-dan fərqli olaraq, comprehension-un dəyişəni öz daxilindədir.

## Qısa xülasə

- `[ifadə for x in a]`, filtr: `... if şərt` sonda.
- `A if şərt else B` əvvəldə — çevirir, süzmür.
- Matris: `m[sətir][sütun]`; `[[0]*n for _ in range(n)]` düzgün yaradır.
''')

D = [21]
out("02", 3, "nums = [5, 12, 7, 20, 3]\nprint([n for n in nums if n > 6])", ["[12, 7, 20]", "[12, 20]", "[5, 12, 7, 20]", "[True, False]"], 0,
    "Filtr 6-dan böyük elementləri saxlayır.", d=D)
out("02", 3, 'print(["big" if n > 10 else "small" for n in [5, 15]])', ["['small', 'big']", "['big']", "['big', 'small']", "SyntaxError"], 0,
    "if-else əvvəldə: hər elementi çevirir.", d=D)
out("02", 3, "grid = [[i * j for j in range(3)] for i in range(3)]\nprint(grid[2])", ["[0, 2, 4]", "[0, 1, 2]", "[2, 4, 6]", "[0, 0, 0]"], 0,
    "i = 2: j = 0, 1, 2 → 0, 2, 4.", d=D)
out("02", 3, "m = [[1, 2], [3, 4]]\nprint([x for row in m for x in row])", ["[1, 2, 3, 4]", "[[1, 2], [3, 4]]", "[1, 3, 2, 4]", "[4, 6]"], 0,
    "for-lar soldan sağa iç-içə dövr kimi oxunur.", d=D)
out("02", 3, "x = 100\nlst = [x for x in range(3)]\nprint(x)", ["100", "2", "3", "[0, 1, 2]"], 0,
    "Comprehension dəyişəni öz daxilindədir, xarici x-ə təsir etmir.", d=D)
out("both", 3, "m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\nprint(m[1][2] + m[-1][0])", ["13", "15", "11", "12"], 0,
    "m[1][2] = 6, m[-1][0] = 7 → 13.", d=D)
out("both", 3, "m = [[1, 2, 3], [4, 5, 6]]\nprint(len(m), len(m[0]))", ["2 3", "3 2", "6 3", "2 2"], 0,
    "2 sətir, hər sətirdə 3 element.", d=D)

# ════════════════════ GÜN 22 ════════════════════
lesson(22, "Tuple", r'''
**Tuple** — siyahıya oxşayır, amma **dəyişməzdir (immutable)**. Bir dəfə yaradıldısa, elementləri əlavə etmək, silmək və ya dəyişmək olmaz.

## Yaratmaq

```python
t = (1, 2, 3)
u = 4, 5, 6
empty = ()
print(t, u, empty, type(u))
# → (1, 2, 3) (4, 5, 6) () <class 'tuple'>
```

Tuple-ı əslində **vergül** yaradır, mötərizə yox.

### Bir elementli tuple — ən böyük tələ

```python
a = (5)
b = (5,)
c = 5,
print(type(a), type(b), type(c))
# → <class 'int'> <class 'tuple'> <class 'tuple'>
```

`(5)` sadəcə mötərizədəki 5-dir. Tuple üçün **vergül** məcburidir.

`tuple()` funksiyası:

```python
print(tuple([1, 2]), tuple("ab"), tuple())
# → (1, 2) ('a', 'b') ()
```

## Oxumaq — siyahı kimi

İndeksləmə, slicing, `len`, `in`, `for`, `count`, `index` — hamısı işləyir:

```python
t = (10, 20, 30, 40, 20)
print(t[0], t[-1], t[1:3], len(t))
print(20 in t, t.count(20), t.index(30))
# → 10 20 (20, 30) 5
# → True 2 2
```

Tuple-ın slice-ı yenə tuple-dır.

## Dəyişmək olmaz

```text
t = (1, 2, 3)
t[0] = 9        # TypeError: 'tuple' object does not support item assignment
t.append(4)     # AttributeError: 'tuple' object has no attribute 'append'
del t[0]        # TypeError
```

Amma dəyişəni **yeni** tuple-a yönəltmək olar:

```python
t = (1, 2)
t = t + (3,)
t += (4, 5)
print(t)
print(t * 2)
# → (1, 2, 3, 4, 5)
# → (1, 2, 3, 4, 5, 1, 2, 3, 4, 5)
```

Bu tuple-ı dəyişmək deyil — yeni tuple yaradılır.

`del t` isə bütün dəyişəni silir (icazəlidir).

## Tuple içində siyahı

Tuple dəyişməzdir, amma içindəki **dəyişkən** obyekt dəyişə bilər:

```python
t = (1, [2, 3], 4)
t[1].append(99)
print(t)
# → (1, [2, 3, 99], 4)
```

Tuple hələ də eyni üç obyektə işarə edir — sadəcə onlardan biri öz daxilində dəyişdi.

Siyahı içində tuple:

```python
data = [(1, "a"), (2, "b")]
data[0] = (9, "z")
print(data, data[1][1])
# → [(9, 'z'), (2, 'b')] b
```

## Unpacking (açma)

```python
point = (3, 7)
x, y = point
print(x, y)
a, b, c = "XYZ"
print(b)
# → 3 7
# → Y
```

Element sayı uyğun olmalıdır, əks halda `ValueError`. Gün 5-dəki `a, b = b, a` də əslində tuple açılmasıdır.

## Tuple və list — nə vaxt hansı?

| | list | tuple |
|---|---|---|
| Yazılış | `[1, 2]` | `(1, 2)` |
| Dəyişkənlik | mutable | immutable |
| Metodlar | çox (append, sort…) | yalnız `count`, `index` |
| İstifadə | dəyişən kolleksiya | sabit qeydlər, funksiyadan bir neçə dəyər qaytarmaq |
| Lüğət açarı ola bilər? | Xeyr | Bəli |

```python
print(len((1, 2, 3)) == len([1, 2, 3]), (1, 2) == [1, 2])
# → True False
```

Tuple ilə list eyni elementlərə malik olsa da, bərabər deyil.

## Qısa xülasə

- Tuple-ı vergül yaradır; `(5,)` tuple, `(5)` int.
- İndeks, slice, in, count, index işləyir; təyin etmə və append yox.
- `t + (x,)` yeni tuple yaradır.
- Tuple daxilindəki siyahı dəyişə bilər.
''')

D = [22]
out("both", 3, "a = (5)\nb = 5,\nprint(type(a).__name__, type(b).__name__)", ["int tuple", "tuple tuple", "int int", "tuple int"], 0,
    "Mötərizə tuple yaratmır, vergül yaradır.", d=D)
out("both", 3, "t = (1, 2)\nt += (3,)\nprint(t)", ["(1, 2, 3)", "TypeError", "(1, 2, (3,))", "(1, 2)"], 0,
    "Yeni tuple yaradılır və t-yə mənimsədilir — icazəlidir.", d=D)
out("both", 3, "t = (1, 2, 3)\nt.append(4)", ["(1, 2, 3, 4)", "TypeError", "AttributeError", "Nothing is printed"], 2,
    "Tuple-ın append metodu yoxdur → AttributeError.", text="What happens when the following code is run?", d=D)
out("both", 3, "t = (10, 20, 30, 40, 20)\nprint(t.count(20), t.index(30), t[1:3])", ["2 2 (20, 30)", "2 3 (20, 30)", "1 2 [20, 30]", "2 2 (20, 30, 40)"], 0,
    "count = 2, index(30) = 2, slice tuple qaytarır.", d=D)
out("both", 3, 'a, b, c = "XYZ"\nprint(c + a)', ["ZX", "XZ", "XYZ", "ValueError"], 0,
    "String də açıla bilər: a = X, b = Y, c = Z.", d=D)
out("both", 3, "print((1, 2) == [1, 2], (1, 2) == (1, 2))", ["False True", "True True", "False False", "TypeError"], 0,
    "Tuple və list fərqli tiplərdir, bərabər deyil.", d=D)
out("both", 3, 'data = [(1, "a"), (2, "b")]\ndata[0] = (9, "z")\nprint(data[0][0] + data[1][0])', ["11", "3", "TypeError", "10"], 0,
    "Siyahının elementi (tuple) bütöv dəyişdirilə bilər: 9 + 2 = 11.", d=D)

# ════════════════════ GÜN 23 ════════════════════
lesson(23, "Dictionary", r'''
**Dictionary (lüğət)** — açar-dəyər cütlərindən ibarət kolleksiyadır. Elementə indekslə yox, **açarla** müraciət olunur. Carrus stokunu düşün: `{"antifriz": 40, "yağ": 12}` — məhsulun adı açar, sayı dəyərdir.

## Yaratmaq

```python
stock = {"antifriz": 40, "yağ": 12, "filtr": 0}
empty = {}
d2 = dict(a=1, b=2)
print(stock, len(stock))
print(type(empty), d2)
# → {'antifriz': 40, 'yağ': 12, 'filtr': 0} 3
# → <class 'dict'> {'a': 1, 'b': 2}
```

Diqqət: `{}` boş **lüğətdir**, boş set deyil.

Açar **dəyişməz** tip olmalıdır: str, int, float, tuple, bool. Siyahı açar ola bilməz (`TypeError`). Dəyər isə istənilən şey ola bilər.

Açarlar **unikaldır**. Təkrar açar yazılsa, sonuncu qalır:

```python
d = {"a": 1, "b": 2, "a": 3}
print(d)
# → {'a': 3, 'b': 2}
```

## Oxumaq

```python
stock = {"antifriz": 40, "yağ": 12}
print(stock["yağ"])
print(stock.get("yağ"), stock.get("şam"), stock.get("şam", 0))
# → 12
# → 12 None 0
```

- `d[key]` — açar yoxdursa **KeyError**.
- `d.get(key)` — açar yoxdursa **None** (və ya verilən default).

```text
stock["şam"]   # KeyError: 'şam'
```

## Əlavə etmək və yeniləmək

Eyni sintaksis: açar yoxdursa əlavə edir, varsa yeniləyir:

```python
stock = {"yağ": 12}
stock["şam"] = 5
stock["yağ"] = 20
stock["yağ"] += 1
print(stock)
# → {'yağ': 21, 'şam': 5}
```

`update()` bir neçəsini birdən:

```python
d = {"a": 1}
d.update({"b": 2, "a": 10})
print(d)
# → {'a': 10, 'b': 2}
```

## Silmək

```python
d = {"a": 1, "b": 2, "c": 3}
del d["a"]
x = d.pop("b")
print(x, d)
d.clear()
print(d)
# → 2 {'c': 3}
# → {}
```

`del d["yox"]` və `d.pop("yox")` → `KeyError`.

## in — açarları yoxlayır

```python
d = {"a": 1, "b": 2}
print("a" in d, 1 in d, 2 in d.values())
# → True False True
```

`in` default olaraq **açarlarda** axtarır, dəyərlərdə yox.

## keys(), values(), items()

```python
d = {"x": 10, "y": 20}
print(list(d.keys()))
print(list(d.values()))
print(list(d.items()))
# → ['x', 'y']
# → [10, 20]
# → [('x', 10), ('y', 20)]
```

Bu metodlar xüsusi "view" obyektləri qaytarır; `print(d.keys())` → `dict_keys(['x', 'y'])`.

## Lüğəti gəzmək

```python
stock = {"yağ": 12, "filtr": 0, "şam": 5}
for k in stock:
    print(k, end=" ")
print()
for name, qty in stock.items():
    if qty == 0:
        print(name, "bitib")
print(sum(stock.values()))
# → yağ filtr şam
# → filtr bitib
# → 17
```

`for k in d` — açarları gəzir. Python 3.7-dən lüğətlər **əlavə olunma sırasını** saxlayır.

## Sayğac nümunəsi

```python
text = "banana"
counts = {}
for ch in text:
    counts[ch] = counts.get(ch, 0) + 1
print(counts)
# → {'b': 1, 'a': 3, 'n': 2}
```

## Lüğətin içində siyahı/lüğət

```python
db = {"yağ": {"qiymət": 12.5, "say": [3, 4]}}
print(db["yağ"]["qiymət"], db["yağ"]["say"][-1])
# → 12.5 4
```

## Qısa xülasə

- `d[key]` yoxdursa KeyError; `d.get(key, default)` təhlükəsizdir.
- `d[key] = v` — əlavə et və ya yenilə. Təkrar açarda sonuncu qalır.
- `in` açarları yoxlayır. keys/values/items + for.
- `{}` boş lüğətdir.
''')

D = [23]
out("both", 3, 'd = {"a": 1, "b": 2, "a": 3}\nprint(len(d), d["a"])', ["2 3", "3 1", "3 3", "2 1"], 0,
    "Təkrar açarda sonuncu dəyər qalır; 2 açar var.", d=D)
out("both", 3, 'd = {"x": 1}\nprint(d.get("y"), d.get("y", 0))', ["None 0", "KeyError", "0 0", "None None"], 0,
    "get() yoxdursa None və ya verilən default qaytarır.", d=D)
out("both", 3, 'd = {"a": 1, "b": 2}\nprint("a" in d, 2 in d)', ["True False", "True True", "False True", "False False"], 0,
    "in yalnız açarlarda axtarır.", d=D)
out("both", 3, 'counts = {}\nfor ch in "banana":\n    counts[ch] = counts.get(ch, 0) + 1\nprint(counts["a"], len(counts))', ["3 3", "3 6", "1 3", "KeyError"], 0,
    "3 dənə a, 3 fərqli hərf (b, a, n).", d=D)
out("both", 3, 'd = {"a": 1, "b": 2, "c": 3}\nx = d.pop("b")\nprint(x, list(d))', ["2 ['a', 'c']", "b ['a', 'c']", "2 [1, 3]", "KeyError"], 0,
    "pop silinən dəyəri qaytarır; list(d) açarları verir.", d=D)
out("both", 3, 'd = {"x": 10, "y": 20}\nfor k, v in d.items():\n    print(k, v, end="; ")', ["x 10; y 20;", "x y; 10 20;", "('x', 10); ('y', 20);", "10 x; 20 y;"], 0,
    "items() (açar, dəyər) cütləri verir.", d=D)
out("both", 3, "d = {[1, 2]: 'a'}", ["Nothing is printed", "KeyError", "TypeError", "SyntaxError"], 2,
    "Siyahı dəyişkəndir və lüğət açarı ola bilməz → TypeError.", text="What happens when the following code is run?", d=D)
out("both", 3, 'db = {"oil": {"price": 12, "qty": [3, 4]}}\nprint(db["oil"]["qty"][-1] * db["oil"]["price"])', ["48", "36", "84", "KeyError"], 0,
    "qty[-1] = 4, price = 12 → 48.", d=D)

# ════════════════════ GÜN 24 ════════════════════
lesson(24, "String", r'''
String-ləri artıq çox istifadə etmisən. Bu gün onları **ardıcıllıq** kimi dərindən öyrənirsən: immutable olması, escape simvolları, metodlar və müqayisə.

## Yaratmaq

```python
a = 'tək'
b = "qoşa"
c = """çox
sətirli"""
print(a, b)
print(c)
print(len(c))
# → tək qoşa
# → çox
# → sətirli
# → 11
```

Çoxsətirli string-də yeni sətir də bir simvoldur (`\n`), ona görə uzunluq 11-dir.

## Escape simvolları

Backslash `\` xüsusi simvollar yaradır:

| Yazılış | Mənası |
|---|---|
| `\n` | yeni sətir |
| `\t` | tab |
| `\\` | backslash özü |
| `\'` `\"` | dırnaq |

```python
print("A\nB")
print("C:\\new")
print('It\'s', "say \"hi\"")
print(len("\n"), len("\\"))
# → A
# → B
# → C:\new
# → It's say "hi"
# → 1 1
```

`\n` iki simvol kimi yazılsa da, **bir** simvoldur.

## İndeks və slicing

Siyahı ilə eynidir (Gün 17–18):

```python
s = "Carrus"
print(s[0], s[-1], s[1:4], s[::-1])
# → C s arr surraC
```

## String immutable-dır

```text
s = "hello"
s[0] = "H"        # TypeError: 'str' object does not support item assignment
```

Dəyişmək üçün yeni string yaradılır:

```python
s = "hello"
s = "H" + s[1:]
print(s)
# → Hello
```

## Metodlar yeni string qaytarır

Bu vacib nəticədir: metod orijinalı **dəyişmir**:

```python
s = "python"
s.upper()
print(s)
s = s.upper()
print(s)
# → python
# → PYTHON
```

## Əsas metodlar

### Registr

```python
s = "hELLO wORLD"
print(s.lower(), "|", s.upper())
print(s.capitalize(), "|", s.title(), "|", s.swapcase())
# → hello world | HELLO WORLD
# → Hello world | Hello World | Hello World
```

### Axtarış

```python
s = "banana"
print(s.find("an"), s.find("x"), s.count("a"))
print(s.startswith("ba"), s.endswith("na"), "nan" in s)
# → 1 -1 3
# → True True True
```

`find()` tapmayanda **-1**, `index()` isə `ValueError` verir.

### Təmizləmə və əvəzləmə

```python
s = "  Salam  "
print("[" + s.strip() + "]", "[" + s.lstrip() + "]", "[" + s.rstrip() + "]")
print("a-b-c".replace("-", "+"), "aaa".replace("a", "b", 2))
# → [Salam] [Salam  ] [  Salam]
# → a+b+c bba
```

### split və join

```python
line = "yağ,filtr,şam"
parts = line.split(",")
print(parts)
print(" | ".join(parts))
print("bir  iki üç".split())
# → ['yağ', 'filtr', 'şam']
# → yağ | filtr | şam
# → ['bir', 'iki', 'üç']
```

`split()` arqumentsiz istənilən sayda boşluğa görə bölür. `join` isə **ayırıcının** metodudur: `"-".join(lst)`. Siyahıda yalnız string olmalıdır: `"-".join([1, 2])` → `TypeError`.

### Yoxlama metodları

```python
print("123".isdigit(), "abc".isalpha(), "ab1".isalnum(), "  ".isspace())
# → True True True True
```

## String müqayisəsi

String-lər simvol-simvol, **Unicode kodlarına** görə müqayisə olunur. Böyük hərflər kiçiklərdən əvvəl gəlir (A = 65, a = 97):

```python
print("apple" < "banana", "Zebra" < "apple", "abc" < "abd", "ab" < "abc")
print(ord("A"), ord("a"), chr(66))
# → True True True True
# → 65 97 B
```

Diqqət: rəqəmli string-lər də simvol kimi müqayisə olunur: `"10" < "9"` → `True` (çünki "1" < "9").

```python
print("10" < "9", 10 < 9)
# → True False
```

## String operatorları

```python
print("ab" + "cd", "-" * 5, "a" in "cat", len("Azərbaycan"))
# → abcd ----- True 10
```

## Qısa xülasə

- String immutable-dır; metodlar **yeni** string qaytarır.
- `\n` bir simvoldur; `\\` backslash.
- find → -1, index → ValueError. split → siyahı, join → string.
- Müqayisə simvol kodlarına görədir: "Z" < "a", "10" < "9".
''')

D = [24]
out("both", 3, 's = "python"\ns.upper()\nprint(s)', ["python", "PYTHON", "None", "Python"], 0,
    "upper() yeni string qaytarır; nəticə mənimsədilmədiyi üçün s dəyişmir.", d=D)
out("both", 3, 'print(len("A\\nB\\\\C"))', ["5", "7", "6", "4"], 0,
    "A, \\n, B, \\\\, C — 5 simvol.", d=D)
out("both", 3, 'print("banana".find("x"), "banana".count("an"))', ["-1 2", "None 2", "-1 3", "ValueError"], 0,
    "find tapmayanda -1; \"an\" iki dəfə var.", d=D)
out("both", 3, 'print("10" < "9", "Zebra" < "apple")', ["True True", "False True", "False False", "True False"], 0,
    "String-lər simvol kodlarına görə: \"1\" < \"9\", \"Z\" (90) < \"a\" (97).", d=D)
out("both", 3, 'print("bir  iki üç".split())', ["['bir', 'iki', 'üç']", "['bir', '', 'iki', 'üç']", "['bir  iki üç']", "['bir', ' iki', 'üç']"], 0,
    "Arqumentsiz split istənilən sayda boşluğa görə bölür.", d=D)
out("both", 3, 'print("-".join([1, 2]))', ["1-2", "-1-2-", "TypeError", "[1, 2]"], 2,
    "join yalnız string elementləri birləşdirir.", text="What happens when the following code is run?", d=D)
out("both", 3, 'print("aaa".replace("a", "b", 2), "  x ".strip() + "!")', ["bba x!", "bbb x!", "abb x!", "bba   x !"], 0,
    "Üçüncü arqument əvəzləmə sayını məhdudlaşdırır; strip kənar boşluqları silir.", d=D)
out("both", 3, 's = "hello"\ns = "J" + s[1:]\nprint(s)', ["Jello", "hello", "Jhello", "TypeError"], 0,
    "Yeni string yaradılır və s-ə mənimsədilir.", d=D)
