from qlib import *

# ════════════════════ GÜN 11 ════════════════════
lesson(11, "if / elif / else", r'''
Bu gün **2-ci blok** başlayır: idarəetmə axını. Bu blok 30-02 imtahanının 29%-ni təşkil edir — ən ağır bloklardan biridir. Başlanğıc `if` ifadəsidir.

## if

Şərt doğrudursa (truthy), blok icra olunur:

```python
stock = 3
if stock < 5:
    print("Sifariş ver")
print("Yoxlama bitdi")
# → Sifariş ver
# → Yoxlama bitdi
```

Şərtdən sonra `:` və girintili blok **məcburidir**.

## if-else

İki yoldan biri seçilir:

```python
n = 7
if n % 2 == 0:
    print("cüt")
else:
    print("tək")
# → tək
```

## if-elif-else

Bir neçə şərt **yuxarıdan aşağı** yoxlanır. **İlk doğru** budaq işləyir, qalanları **yoxlanmır** belə:

```python
score = 85
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("F")
# → B
```

85 ≥ 80 doğru olduğu üçün `B`. `score >= 70` da doğrudur, amma artıq yoxlanmır.

`elif` istənilən sayda ola bilər, `else` isə ən çox **bir** dəfə və həmişə **sonda**. `else` olmaya da bilər — onda heç bir şərt doğru deyilsə, heç nə baş vermir.

## Sıralama tələsi

Şərtlərin sırası vacibdir. Bu kodda `"böyük"` heç vaxt çap olunmaz:

```python
x = 50
if x > 0:
    print("müsbət")
elif x > 10:
    print("böyük")
# → müsbət
```

`x > 10` olan hər ədəd onsuz da `x > 0`-dır. Belə budağa **unreachable** (əlçatmaz) deyilir. Düzgün sıra: əvvəl dar şərt (`x > 10`), sonra geniş (`x > 0`).

## Bir neçə ayrı if ilə if-elif fərqi

```python
x = 15
if x > 10:
    print("A")
if x > 5:
    print("B")
# → A
# → B
```

```python
x = 15
if x > 10:
    print("A")
elif x > 5:
    print("B")
# → A
```

Ayrı `if`-lər **hamısı** yoxlanır. `elif` zəncirində isə yalnız biri işləyir.

## İç-içə (nested) şərtlər

```python
age = 20
has_id = False
if age >= 18:
    if has_id:
        print("Daxil ol")
    else:
        print("Sənəd göstər")
else:
    print("Yaşın çatmır")
# → Sənəd göstər
```

`else` hansı `if`-ə aiddir? **Girintiyə** bax: eyni səviyyədəki `if`-ə.

İç-içə şərti çox vaxt `and` ilə sadələşdirmək olar:

```python
age, has_id = 20, True
if age >= 18 and has_id:
    print("Daxil ol")
# → Daxil ol
```

## Truthy şərtlər

Şərt `True`/`False` olmaq məcburiyyətində deyil:

```python
items = []
name = "Maga"
if items:
    print("siyahı dolu")
else:
    print("siyahı boş")
if name:
    print("ad var")
# → siyahı boş
# → ad var
```

## Boş blok: pass

Blok boş ola bilməz. Hələ kod yazmamısansa `pass` istifadə et:

```python
x = 1
if x > 0:
    pass
else:
    print("mənfi")
print("ok")
# → ok
```

## Bir sətirlik şərt (conditional expression)

```python
n = 4
kind = "cüt" if n % 2 == 0 else "tək"
print(kind)
# → cüt
```

## Qısa xülasə

- `if` → `elif` (istənilən sayda) → `else` (ən çox bir, sonda).
- elif zəncirində ilk doğru budaq işləyir, qalanları yoxlanmır.
- Sıra vacibdir: dar şərt əvvəl. Ayrı if-lər hamısı yoxlanır.
- else girintiyə görə öz if-inə aiddir.
''')

D = [11]
out("both", 2, 'x = 15\nif x > 10:\n    print("A")\nif x > 5:\n    print("B")', ["A\nB", "A", "B", "Nothing is printed"], 0,
    "İki ayrı if-dir, hər ikisi yoxlanır və hər ikisi doğrudur.", d=D)
out("both", 2, 'x = 15\nif x > 10:\n    print("A")\nelif x > 5:\n    print("B")', ["A", "A\nB", "B", "Nothing is printed"], 0,
    "elif zəncirində yalnız ilk doğru budaq işləyir.", d=D)
out("both", 2, 'score = 70\nif score >= 90:\n    print("A")\nelif score >= 70:\n    print("C")\nelif score >= 50:\n    print("D")\nelse:\n    print("F")', ["C", "C\nD", "D", "F"], 0,
    "70 >= 70 doğrudur; sonrakı budaqlar yoxlanmır.", d=D)
out("both", 2, 'age, ok = 16, True\nif age >= 18:\n    if ok:\n        print("1")\n    else:\n        print("2")\nelse:\n    print("3")', ["3", "1", "2", "2\n3"], 0,
    "Xarici şərt yalandır, birbaşa xarici else işləyir.", d=D)
out("both", 2, 'items = []\nif items:\n    print("full")\nelse:\n    print("empty")', ["empty", "full", "None", "SyntaxError"], 0,
    "Boş siyahı falsy-dir.", d=D)
out("both", 2, 'n = 9\nprint("even" if n % 2 == 0 else "odd")', ["odd", "even", "True", "SyntaxError"], 0,
    "9 % 2 = 1, şərt yalandır → else hissəsi.", d=D)
out("both", 2, 'x = 0\nif x:\n    print("A")\nelif x == 0:\n    print("B")\nelse:\n    print("C")', ["B", "A", "C", "A\nB"], 0,
    "0 falsy-dir, ilk şərt yalan; x == 0 doğrudur.", d=D)

# ════════════════════ GÜN 12 ════════════════════
lesson(12, "while dövrü", r'''
`while` — **şərt doğru olduqca** təkrarlanan dövrdür. Neçə dəfə təkrarlanacağını əvvəlcədən bilmirsənsə, `while` lazımdır.

## Quruluş

```python
i = 1
while i <= 3:
    print("addım", i)
    i += 1
print("bitdi, i =", i)
# → addım 1
# → addım 2
# → addım 3
# → bitdi, i = 4
```

Ardıcıllıq:
1. Şərt yoxlanır.
2. Doğrudursa, blok icra olunur və 1-ci addıma qayıdılır.
3. Yalandırsa, dövrdən sonrakı koda keçilir.

Diqqət: dövr bitəndə `i` = 4-dür, 3 yox. Şərt `4 <= 3` yalan olanda dayandı. İmtahanda "dövrdən sonra i nəyə bərabərdir" sualı çox gəlir.

## Sayğac nümunəsi: izləmə cədvəli

Dövr suallarını cədvəllə izlə. Kod:

```python
total = 0
n = 1
while n < 10:
    total += n
    n *= 2
print(total, n)
# → 15 16
```

| İterasiya | n (əvvəl) | şərt n < 10 | total | n (sonra) |
|---|---|---|---|---|
| 1 | 1 | True | 1 | 2 |
| 2 | 2 | True | 3 | 4 |
| 3 | 4 | True | 7 | 8 |
| 4 | 8 | True | 15 | 16 |
| — | 16 | False | dayanır | |

## Şərt əvvəldən yalandırsa

Blok **bir dəfə də** icra olunmur:

```python
x = 10
while x < 5:
    print("bu çap olunmur")
print("dövrdən sonra")
# → dövrdən sonra
```

## Sonsuz dövr

Şərt heç vaxt yalan olmursa, dövr əbədi davam edir:

```text
i = 0
while i < 5:
    print(i)        # i artmır → sonsuz dövr

i = 0
while i != 5:
    i += 2          # 0, 2, 4, 6, 8 ... heç vaxt 5 olmur → sonsuz

while True:
    print("həmişə") # break olmasa, sonsuz
```

İmtahan sualı: "Hansı dövr heç vaxt bitmir?" — sayğacın dəyişib-dəyişmədiyinə və şərtin həqiqətən yalan ola biləcəyinə bax.

`while True` + `break` real həyatda çox istifadə olunur (break sabahkı mövzudur):

```python
n = 0
while True:
    n += 3
    if n > 10:
        break
print(n)
# → 12
```

## Sentinel dəyər

"Xüsusi dəyər gələnə qədər oxu" nümunəsi. Burada siyahı istifadəçi girişini təqlid edir:

```python
data = [5, 8, 2, 0, 7]
i = 0
total = 0
while data[i] != 0:
    total += data[i]
    i += 1
print(total)
# → 15
```

0 — **sentinel**-dir, dayanma işarəsi. Real proqramda: `while (x := int(input())) != 0:` (walrus — 30-03 mövzusu).

## Rəqəmlərlə iş

`while` ilə ədədin rəqəmlərini ayırmaq klassik tapşırıqdır:

```python
n = 4071
digits = 0
s = 0
while n > 0:
    s += n % 10
    n //= 10
    digits += 1
print(digits, s)
# → 4 12
```

`n % 10` son rəqəmi verir, `n //= 10` onu silir.

## Qısa xülasə

- Şərt hər iterasiyadan **əvvəl** yoxlanır; əvvəldən yalandırsa, blok heç işləmir.
- Dövrdən sonra sayğac şərti pozan ilk dəyərdə olur.
- Sayğac dəyişmirsə və ya şərt heç vaxt yalan olmursa → sonsuz dövr.
- Suallarda izləmə cədvəli qur.
''')

D = [12]
out("both", 2, "i = 1\nwhile i <= 3:\n    i += 1\nprint(i)", ["4", "3", "5", "1"], 0,
    "Dövr i = 4 olanda (4 <= 3 yalan) dayanır.", d=D)
out("both", 2, "total = 0\nn = 1\nwhile n < 10:\n    total += n\n    n *= 2\nprint(total, n)", ["15 16", "7 8", "15 8", "31 16"], 0,
    "n: 1, 2, 4, 8 toplanır = 15; sonra n = 16 olur və dövr dayanır.", d=D)
out("both", 2, 'x = 10\nwhile x < 5:\n    print("in")\nprint("out")', ["out", "in\nout", "in", "Nothing is printed"], 0,
    "Şərt əvvəldən yalandır, blok heç işləmir.", d=D)
out("both", 2, "n = 4071\ns = 0\nwhile n > 0:\n    s += n % 10\n    n //= 10\nprint(s)", ["12", "4071", "1704", "4"], 0,
    "Rəqəmlərin cəmi: 1 + 7 + 0 + 4 = 12.", d=D)
out("both", 2, "n = 0\nwhile True:\n    n += 3\n    if n > 10:\n        break\nprint(n)", ["12", "9", "10", "11"], 0,
    "n: 3, 6, 9, 12; 12 > 10 olanda break.", d=D)
out("both", 2, "i = 10\nc = 0\nwhile i > 0:\n    i -= 3\n    c += 1\nprint(c, i)", ["4 -2", "3 1", "4 1", "3 -2"], 0,
    "i: 10 → 7 → 4 → 1 → -2, dörd iterasiya.", d=D)
concept("both", 2, "Which while loop runs exactly 3 times?", [
    "i = 0\nwhile i < 3:\n    i += 1", "i = 0\nwhile i <= 3:\n    i += 1", "i = 1\nwhile i < 3:\n    i += 1", "i = 3\nwhile i > 3:\n    i -= 1"], 0,
    "i = 0, 1, 2 üçün işləyir — 3 dəfə. <= 3 dörd dəfə, 1-dən < 3 iki dəfə, sonuncu heç dəfə işləmir.", mono=True, d=D)

# ════════════════════ GÜN 13 ════════════════════
lesson(13, "for dövrü və range()", r'''
`for` — **ardıcıllığın hər elementi üçün** bir dəfə işləyən dövrdür. Neçə dəfə təkrarlanacağı əvvəlcədən bəllidirsə, `for` daha rahatdır.

## for ... in

```python
for ch in "abc":
    print(ch)
for x in [10, 20]:
    print(x * 2)
# → a
# → b
# → c
# → 20
# → 40
```

Hər iterasiyada dövr dəyişəni (`ch`, `x`) növbəti elementi alır. Dövr string, list, tuple, dict, range və s. üzərində işləyir.

## range()

`range()` tam ədədlər ardıcıllığı yaradır. Üç forması var:

| Çağırış | Mənası | Nəticə |
|---|---|---|
| `range(5)` | 0-dan 5-ə qədər | 0, 1, 2, 3, 4 |
| `range(2, 6)` | 2-dən 6-ya qədər | 2, 3, 4, 5 |
| `range(1, 10, 3)` | 1-dən 3 addımla | 1, 4, 7 |

**Qızıl qayda: stop heç vaxt daxil deyil.**

```python
print(list(range(5)))
print(list(range(2, 6)))
print(list(range(1, 10, 3)))
# → [0, 1, 2, 3, 4]
# → [2, 3, 4, 5]
# → [1, 4, 7]
```

`list()` range-i görmək üçündür. `print(range(5))` sadəcə `range(0, 5)` çap edir.

## Mənfi addım

Geriyə saymaq üçün addım mənfi olmalıdır, start isə stop-dan **böyük**:

```python
print(list(range(5, 0, -1)))
print(list(range(10, 0, -3)))
print(list(range(0, 5, -1)))
# → [5, 4, 3, 2, 1]
# → [10, 7, 4, 1]
# → []
```

Sonuncu boşdur: 0-dan 5-ə **mənfi** addımla getmək mümkün deyil. Xəta yox, sadəcə boş ardıcıllıq.

## Boş range — dövr işləmir

```python
for i in range(3, 3):
    print("bu çap olunmur")
for i in range(5, 2):
    print("bu da")
print("son")
# → son
```

Xəta verənlər: `range(1.5)` → `TypeError` (yalnız int), `range(1, 5, 0)` → `ValueError` (addım 0 ola bilməz).

## Element sayını tez hesablamaq

Müsbət addım üçün: `len(range(a, b, c))` = (b - a) / c, yuxarı yuvarlaqlaşdırılmış:

```python
print(len(range(0, 10, 3)), len(range(2, 20, 5)))
# → 4 4
```

`range(0, 10, 3)` → 0, 3, 6, 9 (dörd ədəd).

## Dövrdən sonra dövr dəyişəni

Dövr bitəndə dəyişən **son dəyəri** saxlayır:

```python
for i in range(4):
    pass
print(i)
# → 3
```

## Toplama nümunələri

```python
s = 0
for i in range(1, 6):
    s += i
print(s)
evens = 0
for i in range(0, 11, 2):
    evens += i
print(evens)
# → 15
# → 30
```

## Dövr dəyişənini dəyişmək dövrü dəyişmir

```python
for i in range(3):
    print(i, end=" ")
    i = 100
print()
# → 0 1 2
```

Hər iterasiyada `i` range-dən yeni dəyər alır, `i = 100` təsir etmir. Bu, while-dan fərqlidir.

## Siyahını indekslə gəzmək

```python
names = ["Ali", "Aynur", "Rauf"]
for i in range(len(names)):
    print(i, names[i])
# → 0 Ali
# → 1 Aynur
# → 2 Rauf
```

## Qısa xülasə

- `for x in ardıcıllıq` — hər element üçün bir iterasiya.
- `range(stop)`, `range(start, stop)`, `range(start, stop, step)` — stop daxil deyil.
- Geriyə: start > stop və mənfi addım. Uyğunsuz istiqamət → boş range.
- Dövrdən sonra dəyişən son dəyəri saxlayır.
''')

D = [13]
out("both", 2, "print(list(range(0, 5, -1)))", ["[]", "[0, -1, -2, -3, -4]", "[4, 3, 2, 1, 0]", "ValueError"], 0,
    "0-dan 5-ə mənfi addımla getmək olmur → boş range.", d=D)
out("both", 2, "print(len(range(2, 20, 5)))", ["4", "3", "18", "5"], 0,
    "2, 7, 12, 17 — dörd ədəd.", d=D)
out("both", 2, "for i in range(4):\n    pass\nprint(i)", ["3", "4", "0", "NameError"], 0,
    "Dövr dəyişəni son dəyəri (3) saxlayır.", d=D)
out("both", 2, 'for i in range(3):\n    print(i, end=" ")\n    i = 100', ["0 1 2", "0 100", "0", "100 100 100"], 0,
    "for hər iterasiyada i-yə range-dən yeni dəyər verir.", d=D)
out("both", 2, "s = 0\nfor i in range(0, 11, 2):\n    s += i\nprint(s)", ["30", "20", "25", "55"], 0,
    "0 + 2 + 4 + 6 + 8 + 10 = 30.", d=D)
out("both", 2, "print(range(5))", ["range(0, 5)", "[0, 1, 2, 3, 4]", "0 1 2 3 4", "range(5)"], 0,
    "range obyekti tənbəldir; print onun təsvirini göstərir. Elementləri görmək üçün list() lazımdır.", d=D)
out("both", 2, "for i in range(1, 5, 0):\n    print(i)", ["Nothing is printed", "1", "ValueError", "TypeError"], 2,
    "Addım 0 ola bilməz → ValueError.", text="What happens when the following code is run?", d=D)
out("both", 2, 'c = 0\nfor ch in "hello":\n    if ch == "l":\n        c += 1\nprint(c)', ["2", "1", "3", "5"], 0,
    "\"hello\"-da iki l var.", d=D)

# ════════════════════ GÜN 14 ════════════════════
lesson(14, "break, continue, pass", r'''
Bu üç açar söz dövrün axınını idarə edir. Onları qarışdırmaq imtahanda ən çox xal itirdən səhvlərdəndir.

| Açar söz | Nə edir |
|---|---|
| `break` | Dövrü **tamamilə** dayandırır |
| `continue` | Cari iterasiyanın **qalanını ötürür**, növbəti iterasiyaya keçir |
| `pass` | **Heç nə** etmir, boş blok üçün yer tutucudur |

## break

```python
for n in [3, 8, 12, 5, 20]:
    if n > 10:
        print("tapıldı:", n)
        break
    print("yoxlandı:", n)
print("son")
# → yoxlandı: 3
# → yoxlandı: 8
# → tapıldı: 12
# → son
```

12-dən sonra 5 və 20 heç yoxlanmadı. Stokda "ilk bitən məhsulu tap" kimi axtarışlar üçün idealdır.

`break` `while`-da da işləyir:

```python
i = 0
while True:
    i += 1
    if i * i > 30:
        break
print(i)
# → 6
```

## continue

```python
for i in range(6):
    if i % 3 == 0:
        continue
    print(i, end=" ")
print()
# → 1 2 4 5
```

0 və 3-də `continue` print-i ötürdü, amma dövr davam etdi.

**while + continue tələsi:** sayğacı `continue`-dan **sonra** artırsan, sonsuz dövr alınır:

```text
i = 0
while i < 5:
    if i == 2:
        continue      # i heç vaxt 3 olmur → sonsuz dövr!
    i += 1
```

Düzgün variant — sayğacı əvvəl artır:

```python
i = 0
while i < 5:
    i += 1
    if i == 2:
        continue
    print(i, end=" ")
print()
# → 1 3 4 5
```

## pass

`pass` sintaktik olaraq blok tələb olunan yerdə "hələ heç nə" deməkdir:

```python
for i in range(3):
    pass
def todo():
    pass
if True:
    pass
print("hamısı işlədi")
# → hamısı işlədi
```

`pass` dövrü **dayandırmır** və **ötürmür**:

```python
for i in range(3):
    if i == 1:
        pass
    print(i, end=" ")
print()
# → 0 1 2
```

## Üçünün müqayisəsi

Eyni kod, fərqli açar söz:

```python
for w in ["a", "b", "c", "d"]:
    if w == "b":
        break
    print(w, end="")
print()
for w in ["a", "b", "c", "d"]:
    if w == "b":
        continue
    print(w, end="")
print()
for w in ["a", "b", "c", "d"]:
    if w == "b":
        pass
    print(w, end="")
print()
# → a
# → acd
# → abcd
```

## Cəm hesablamada

```python
total = 0
for x in [4, -1, 7, 0, -3, 9]:
    if x < 0:
        continue
    if x == 0:
        break
    total += x
print(total)
# → 11
```

4 əlavə olunur, -1 ötürülür, 7 əlavə olunur, 0-da dayanır: 4 + 7 = 11.

## Qısa xülasə

- `break` — dövrdən çıx. `continue` — növbəti iterasiyaya keç. `pass` — heç nə etmə.
- while-da continue-dan əvvəl sayğacı artır, yoxsa sonsuz dövr.
- break yalnız **ən yaxın** dövrdən çıxır (Gün 16-da iç-içə dövrlərdə vacib olacaq).
''')

D = [14]
out("both", 2, 'for w in ["a", "b", "c"]:\n    if w == "b":\n        pass\n    print(w, end="")', ["abc", "ac", "a", "bc"], 0,
    "pass heç nə etmir, bütün elementlər çap olunur.", d=D)
out("both", 2, "total = 0\nfor x in [4, -1, 7, 0, -3, 9]:\n    if x < 0:\n        continue\n    if x == 0:\n        break\n    total += x\nprint(total)", ["11", "16", "13", "10"], 0,
    "4 + 7 = 11; -1 ötürülür, 0-da break.", d=D)
out("both", 2, 'i = 0\nwhile i < 5:\n    i += 1\n    if i == 2:\n        continue\n    print(i, end=" ")', ["1 3 4 5", "1 2 3 4 5", "0 1 3 4", "1"], 0,
    "Sayğac continue-dan əvvəl artdığı üçün sonsuz dövr olmur; 2 ötürülür.", d=D)
out("both", 2, "i = 0\nwhile True:\n    i += 1\n    if i * i > 30:\n        break\nprint(i)", ["6", "5", "30", "36"], 0,
    "5 * 5 = 25, 6 * 6 = 36 > 30 → break, i = 6.", d=D)
concept("both", 2, "Which statement skips the rest of the current loop iteration and moves on to the next one?",
        ["break", "pass", "continue", "return"], 2,
        "continue cari iterasiyanın qalanını ötürür. break dövrü bitirir, pass heç nə etmir.", mono=True, d=D)
concept("both", 2, "Which loop never ends?", [
    "i = 0\nwhile i < 3:\n    if i == 1:\n        continue\n    i += 1",
    "i = 0\nwhile i < 3:\n    i += 1\n    if i == 1:\n        continue",
    "for i in range(3):\n    if i == 1:\n        continue",
    "i = 0\nwhile i < 3:\n    i += 1\n    if i == 1:\n        break"], 0,
    "Birinci variantda i = 1 olanda continue i += 1-i ötürür və i heç vaxt artmır.", mono=True, d=D)

# ════════════════════ GÜN 15 ════════════════════
lesson(15, "for-else / while-else", r'''
Bu Python-un **qeyri-adi** xüsusiyyətidir: dövrün də `else` bloku ola bilər. Başqa dillərdə yoxdur və ona görə imtahanda tələ kimi sevilir. Yalnız **30-02** sillabusunda var.

## Əsas qayda

**Dövrün else bloku dövr break OLMADAN bitəndə işləyir.**

- Dövr normal bitdi (bütün elementlər keçildi və ya while şərti yalan oldu) → `else` işləyir.
- Dövr `break` ilə dayandırıldı → `else` **işləmir**.

`else`-i "nobreak" kimi oxu — bu, yadda saxlamağın ən asan yoludur.

## for-else

```python
for n in [3, 5, 7]:
    if n % 2 == 0:
        print("cüt tapıldı")
        break
else:
    print("cüt yoxdur")
# → cüt yoxdur
```

```python
for n in [3, 4, 7]:
    if n % 2 == 0:
        print("cüt tapıldı:", n)
        break
else:
    print("cüt yoxdur")
# → cüt tapıldı: 4
```

Bu "axtarış" nümunəsidir: tapsan — break, tapmasan — else. Flag dəyişəni lazım olmur.

## while-else

```python
i = 0
while i < 3:
    i += 1
else:
    print("while bitdi, i =", i)
# → while bitdi, i = 3
```

```python
i = 0
while i < 10:
    i += 1
    if i == 4:
        break
else:
    print("bu çap olunmur")
print(i)
# → 4
```

## Dövr heç işləməsə?

Bu tələdir: dövr **bir dəfə də** işləməsə, yenə də break olmayıb, ona görə **else işləyir**:

```python
for x in []:
    print("dövr")
else:
    print("else işlədi")
while False:
    print("dövr")
else:
    print("while-else də işlədi")
# → else işlədi
# → while-else də işlədi
```

## continue else-ə təsir etmir

`continue` dövrü dayandırmır, yalnız iterasiyanı ötürür. Ona görə else yenə işləyir:

```python
for i in range(3):
    if i == 1:
        continue
    print(i)
else:
    print("else")
# → 0
# → 2
# → else
```

## Else həmişə dövrdən sonrakı koddan əvvəl

```python
for i in range(2):
    print("dövr", i)
else:
    print("else")
print("sonra")
# → dövr 0
# → dövr 1
# → else
# → sonra
```

## Sadə ədəd yoxlaması — klassik nümunə

```python
n = 17
for d in range(2, n):
    if n % d == 0:
        print(n, "sadə deyil")
        break
else:
    print(n, "sadədir")
# → 17 sadədir
```

## İç-içə dövrlərdə

`break` yalnız öz dövrünün else-inə təsir edir:

```python
for i in range(2):
    for j in range(3):
        if j == 1:
            break
    else:
        print("daxili else", i)
else:
    print("xarici else")
# → xarici else
```

Daxili dövr hər dəfə break ilə bitir → daxili else heç işləmir. Xarici dövrdə break yoxdur → xarici else işləyir.

## Qısa xülasə

- Dövrün else-i = "break olmadısa".
- Dövr heç işləməsə də else işləyir.
- continue else-ə mane olmur.
- break yalnız öz dövrünün else-ini ləğv edir.
''')

D = [15]
out("02", 2, 'for x in []:\n    print("loop")\nelse:\n    print("else")', ["else", "loop\nelse", "Nothing is printed", "SyntaxError"], 0,
    "Dövr işləmədi, break da olmadı → else işləyir.", d=D)
out("02", 2, 'for i in range(3):\n    if i == 1:\n        continue\n    print(i)\nelse:\n    print("else")', ["0\n2\nelse", "0\n2", "0\nelse", "0\n1\n2\nelse"], 0,
    "continue dövrü dayandırmır, ona görə else işləyir.", d=D)
out("02", 2, 'i = 0\nwhile i < 10:\n    i += 1\n    if i == 4:\n        break\nelse:\n    print("else")\nprint(i)', ["4", "else\n4", "else\n10", "10"], 0,
    "break ilə çıxıldı, else işləmir.", d=D)
out("02", 2, 'for i in range(2):\n    for j in range(3):\n        if j == 1:\n            break\n    else:\n        print("inner")\nelse:\n    print("outer")', ["outer", "inner\ninner\nouter", "inner\nouter", "Nothing is printed"], 0,
    "Daxili dövr həmişə break ilə bitir (daxili else yox), xarici dövrdə break yoxdur (xarici else var).", d=D)
out("02", 2, 'n = 15\nfor d in range(2, n):\n    if n % d == 0:\n        print("not prime", d)\n        break\nelse:\n    print("prime")', ["not prime 3", "prime", "not prime 5", "not prime 3\nprime"], 0,
    "15 % 3 == 0 → break; else işləmir.", d=D)
out("02", 2, 'while False:\n    print("A")\nelse:\n    print("B")\nprint("C")', ["B\nC", "C", "A\nB\nC", "A\nC"], 0,
    "Şərt əvvəldən yalandır, amma break olmadığı üçün else işləyir.", d=D)
concept("02", 2, "When is the else block of a for loop executed?", [
    "Only when the loop body never executes",
    "When the loop finishes without encountering break",
    "When the loop is terminated by break",
    "After every iteration"], 1,
    "Dövrün else-i break olmadan bitəndə işləyir (dövr heç işləməsə də).", d=D)

# ════════════════════ GÜN 16 ════════════════════
lesson(16, "İç-içə dövrlər", r'''
Dövrün içində başqa dövr — **nested loop**. Cədvəllər, matrislər, kombinasiyalar üçün lazımdır. İmtahanda "neçə dəfə çap olunacaq" və "break hansı dövrü dayandırır" sualları gəlir.

## Əsas mexanizm

Xarici dövrün **hər** iterasiyası üçün daxili dövr **tam** işləyir:

```python
for i in range(1, 3):
    for j in range(1, 4):
        print(i, j)
# → 1 1
# → 1 2
# → 1 3
# → 2 1
# → 2 2
# → 2 3
```

Ümumi iterasiya sayı = xarici × daxili = 2 × 3 = 6.

Saat analogiyası: xarici dövr saat əqrəbi, daxili dövr dəqiqə əqrəbidir. Dəqiqə əqrəbi tam dövr edəndə saat bir addım irəliləyir.

## Daxili dövr xarici dəyişəndən asılı ola bilər

```python
for i in range(1, 5):
    print("*" * i)
# → *
# → **
# → ***
# → ****
```

```python
count = 0
for i in range(4):
    for j in range(i):
        count += 1
print(count)
# → 6
```

Daxili dövr 0, 1, 2, 3 dəfə işləyir → 0 + 1 + 2 + 3 = 6. Belə suallarda hər i üçün daxili dövrün neçə dəfə işlədiyini yaz və topla.

```python
count = 0
for i in range(3):
    for j in range(i, 3):
        count += 1
print(count)
# → 6
```

i = 0: j = 0, 1, 2 (3), i = 1: 2 dəfə, i = 2: 1 dəfə → 6.

## break yalnız daxili dövrü dayandırır

```python
for i in range(3):
    for j in range(3):
        if j == 1:
            break
        print(i, j)
# → 0 0
# → 1 0
# → 2 0
```

`break` daxili dövrdən çıxır, xarici dövr davam edir.

### Hər iki dövrdən çıxmaq

Flag dəyişəni ilə:

```python
found = False
for i in range(3):
    for j in range(3):
        if i * j == 2:
            found = True
            break
    if found:
        break
print(i, j)
# → 1 2
```

## continue da yalnız öz dövrünə təsir edir

```python
for i in range(2):
    for j in range(3):
        if j == 1:
            continue
        print(i, j, end=" | ")
print()
# → 0 0 | 0 2 | 1 0 | 1 2 |
```

## while və for qarışığı

```python
i = 3
while i > 0:
    for j in range(i):
        print(j, end="")
    print()
    i -= 1
# → 012
# → 01
# → 0
```

## Cədvəl çapı — vurma cədvəli

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end="\t")
    print()
```

`end="\t"` dəyərləri tab ilə ayırır, daxili dövrdən sonrakı `print()` yeni sətrə keçir.

## Qısa xülasə

- Xarici dövrün hər iterasiyasında daxili dövr tam işləyir.
- Ümumi say: hər xarici iterasiya üçün daxili sayı topla.
- break və continue yalnız **ən yaxın** dövrə təsir edir.
- Hər iki dövrdən çıxmaq üçün flag dəyişəni.
''')

D = [16]
out("both", 2, "count = 0\nfor i in range(3):\n    for j in range(i, 3):\n        count += 1\nprint(count)", ["6", "9", "3", "5"], 0,
    "i=0: 3, i=1: 2, i=2: 1 → 6.", d=D)
out("both", 2, 'for i in range(1, 4):\n    print("*" * i, end=" ")', ["* ** ***", "*** ** *", "* * *", "******"], 0,
    "Hər sətirdə i ədəd ulduz.", d=D)
out("both", 2, "for i in range(3):\n    for j in range(3):\n        if j == 1:\n            break\n        print(i, j)", ["0 0\n1 0\n2 0", "0 0", "0 0\n0 2", "0 0\n1 1\n2 2"], 0,
    "break yalnız daxili dövrü dayandırır.", d=D)
out("both", 2, 'i = 3\nwhile i > 0:\n    for j in range(i):\n        print(j, end="")\n    print()\n    i -= 1', ["012\n01\n0", "0\n01\n012", "321\n21\n1", "012\n012\n012"], 0,
    "i = 3, 2, 1 üçün daxili dövr 0…i-1 çap edir.", d=D)
out("both", 2, 'found = False\nfor i in range(3):\n    for j in range(3):\n        if i * j == 2:\n            found = True\n            break\n    if found:\n        break\nprint(i, j)', ["1 2", "2 1", "2 2", "0 0"], 0,
    "İlk i * j == 2 cütü i = 1, j = 2-dir; flag hər iki dövrü dayandırır.", d=D)
out("both", 2, "c = 0\nfor i in range(2):\n    for j in range(3):\n        if j == 1:\n            continue\n        c += 1\nprint(c)", ["4", "6", "2", "3"], 0,
    "Hər xarici iterasiyada j = 0 və 2 sayılır: 2 × 2 = 4.", d=D)
