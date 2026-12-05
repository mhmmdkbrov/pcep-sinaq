from qlib import *

# ════════════════════ GÜN 1 ════════════════════
lesson(1, "Proqramlaşdırma anlayışları", r'''
Bu gün kod yazmaqdan çox **anlayışları** öyrənirsən. İmtahanın 1-ci blokunda bu mövzudan nəzəri suallar gəlir: interpreter nədir, compiler nədir, lexis ilə syntax-ın fərqi nədir. Suallar asandır, amma tərifləri qarışdırmaq asandır.

## Proqram nədir?

Kompüter yalnız **maşın dilini** başa düşür, yəni 0 və 1-lərdən ibarət təlimatları. Biz isə Python kimi **yüksək səviyyəli dildə** yazırıq. Bizim yazdığımız mətnə **source code** (mənbə kodu) deyilir. Source code-u maşın dilinə çevirmək lazımdır və bunun iki yolu var.

## Compiler və interpreter

**Compiler (kompilyator)** bütün proqramı **bir dəfə** maşın koduna çevirir və ayrıca icra olunan fayl yaradır (məsələn Windows-da `.exe`). Sonra həmin faylı istədiyin qədər işlədirsən, source code artıq lazım deyil.

**Interpreter (interpretator)** isə source code-u **hər dəfə proqram işə düşəndə** oxuyur, təhlil edir və yerinə yetirir. Ayrıca icra faylı yaranmır, proqramı işlətmək üçün həmişə interpreter lazımdır.

Bir analogiya: Carrus üçün xarici təchizatçıdan gələn kataloqu düşün. Compiler — kataloqu bir dəfə tam tərcümə edib çap etdirməkdir, sonra hər dəfə hazır tərcüməni oxuyursan. Interpreter — yanında tərcüməçi oturur və hər dəfə kataloqu açanda sənə canlı tərcümə edir.

| | Compiler | Interpreter |
|---|---|---|
| Çevirmə | Bir dəfə, əvvəlcədən | Hər icrada |
| Nəticə | Ayrıca icra faylı | Fayl yoxdur |
| Sürət | Adətən daha sürətli işləyir | Bir az yavaş |
| Xətalar | Kompilyasiya zamanı | İcra zamanı, xəta olan sətrə çatanda |
| Paylaşmaq | İcra faylını verirsən | Source code və interpreter lazımdır |

**Python interpreted dildir.** Standart interpreter-in adı **CPython**-dur (C dilində yazılıb). İmtahanda "Python is an interpreted language" ifadəsini doğru kimi tanımalısan.

Python interpreter-i xəta olan sətrə çatana qədər əvvəlki sətirləri işlədir:

```python
print("Birinci sətir")
print("İkinci sətir")
# → Birinci sətir
# → İkinci sətir
```

Əgər üçüncü sətirdə xəta olsaydı (məsələn `print(x)` və `x` təyin olunmayıbsa), ilk iki sətir yenə də çap olunardı, sonra `NameError` çıxardı.

## Dilin üç qatı: lexis, syntax, semantics

Hər dil (insan dili də, proqramlaşdırma dili də) üç səviyyədə qurulur:

- **Lexis (leksika)** — dilin **lüğəti**, istifadə oluna bilən sözlər. Python-da: açar sözlər (`if`, `for`, `def`), operatorlar (`+`, `==`), adlar, literallar.
- **Syntax (sintaksis)** — sözlərin **birləşmə qaydaları**. Məsələn, `if` şərtindən sonra iki nöqtə `:` gəlməlidir.
- **Semantics (semantika)** — yazılan şeyin **mənası**. Kod qaydalara uyğun olsa da, mənasız və ya səhv nəticə verə bilər.

Bu üç qata uyğun üç növ xəta var:

| Xəta | Nümunə | Nə vaxt tapılır |
|---|---|---|
| Lexical | Dildə olmayan simvol: `x = 5 $ 3` | Kod oxunanda |
| Syntax | `if x > 5 print(x)` — `:` yoxdur | İcradan əvvəl, `SyntaxError` |
| Semantic (logic) | Ortalamanı `(a + b) / 3` hesablamaq | Heç vaxt avtomatik tapılmır |

Semantik xəta ən təhlükəlisidir: proqram heç bir xəta mesajı vermədən **səhv nəticə** çıxarır.

```python
a = 10
b = 20
avg = a + b / 2      # semantik xəta: əvvəl b / 2 hesablanır
print(avg)
avg = (a + b) / 2    # düzgün
print(avg)
# → 20.0
# → 15.0
```

## Python haqqında faktlar

- Python-u **Guido van Rossum** yaradıb, ilk versiya 1991-ci ildə çıxıb.
- Ad ilan növündən yox, **Monty Python** komediya şousundan gəlir.
- İmtahan **Python 3** üzərindədir. Python 2 ilə Python 3 uyğun deyil, məsələn Python 2-də `print` funksiya deyildi.
- Python faylları `.py` uzantısı ilə saxlanır.

## Python kodu necə işləyir?

1. Sən `.py` faylında source code yazırsan.
2. Interpreter faylı oxuyur, lexis və syntax-ı yoxlayır.
3. Kodu ara formaya (bytecode) çevirir.
4. Bytecode Python virtual maşınında sətir-sətir icra olunur.

İmtahan üçün bytecode detalları lazım deyil. Yadda saxlamalı olduğun budur: **Python kodu hər işə düşəndə interpreter tərəfindən oxunub icra olunur.**

## Tapşırıq

Öz sözlərinlə 3 cümlədə yaz: Python niyə interpreted dildir və compiler ilə fərqi nədir? Sonra günün kvizini həll et.

## Qısa xülasə

- Compiler: bir dəfə çevirir, icra faylı yaradır. Interpreter: hər dəfə oxuyub icra edir.
- Python interpreted dildir, standart interpreter CPython-dur.
- Lexis = sözlər, syntax = qaydalar, semantics = məna.
- Semantik xəta xəta mesajı vermir, sadəcə nəticə səhv olur.
''')

D = [1]
concept("both", 1, "Which statement best describes a compiler?", [
    "It translates the entire source code into machine code once, producing an executable file",
    "It executes the source code line by line every time the program runs",
    "It checks only the semantics of a program",
    "It is required every time a compiled program runs"], 0,
    "Compiler bütün kodu bir dəfə çevirir və ayrıca icra faylı yaradır. Sonra icra üçün compiler lazım olmur.", d=D)
concept("both", 1, "Python is best described as:", [
    "A compiled language that produces .exe files",
    "An interpreted language",
    "A machine language",
    "A markup language"], 1,
    "Python interpreted dildir: kod hər işə düşəndə interpreter tərəfindən icra olunur.", d=D)
concept("both", 1, "What is CPython?", [
    "A Python library for C programming",
    "The default, reference implementation of Python, written in C",
    "A compiler that converts Python into C code",
    "An older version of Python 2"], 1,
    "CPython — Python-un standart (reference) implementasiyasıdır və C dilində yazılıb.", d=D)
concept("both", 1, "The code `if x > 5 print(x)` is missing a colon. Which kind of error is this?", [
    "Lexical error", "Syntax error", "Semantic error", "No error"], 1,
    "Sözlər düzgündür, amma birləşmə qaydası pozulub (`:` yoxdur) → syntax error.", d=D)
concept("both", 1, "Which term refers to the set of words and symbols (the dictionary) of a programming language?", [
    "Syntax", "Semantics", "Lexis", "Bytecode"], 2,
    "Lexis — dilin lüğətidir: açar sözlər, operatorlar, adlar.", d=D)
multi("both", 1, "Which two statements about interpreters are true? (Choose two.)", [
    "The source code must be available every time the program runs",
    "They always produce an .exe file",
    "Lines before an error can still be executed",
    "They detect all semantic errors automatically"], [0, 2],
    "Interpreter hər dəfə source code-u oxuyur və xətaya qədər olan sətirləri icra edir. Semantik xətaları heç bir alət avtomatik tapmır.", d=D)
out("both", 1, "a = 10\nb = 20\nprint(a + b / 2)", ["15.0", "20.0", "15", "20"], 1,
    "Əvvəl b / 2 = 10.0, sonra 10 + 10.0 = 20.0. Ortalama üçün mötərizə lazımdır — bu semantik xəta nümunəsidir.", d=D)

# ════════════════════ GÜN 2 ════════════════════
lesson(2, "Sintaksis əsasları", r'''
Bu gün Python kodunun **quruluş qaydalarını** öyrənirsən: açar sözlər, girinti (indentation), şərhlər və təlimatlar. Python-da girinti sadəcə gözəllik üçün deyil, **kodun mənasını dəyişir**.

## Təlimat (instruction / statement)

Python proqramı təlimatlardan ibarətdir. Adətən **hər sətirdə bir təlimat** olur:

```python
x = 5
y = 10
print(x + y)
# → 15
```

Bir sətirdə bir neçə təlimat yazmaq üçün `;` istifadə etmək olar, amma PEP 8 bunu tövsiyə etmir:

```python
a = 1; b = 2; print(a + b)
# → 3
```

Uzun ifadəni bir neçə sətrə bölmək üçün mötərizə və ya `\` istifadə olunur:

```python
total = (1 + 2 +
         3 + 4)
print(total)
# → 10
```

## İfadə (expression) və təlimat fərqi

- **İfadə (expression)** dəyər qaytarır: `2 + 3`, `x * 10`, `len("abc")`.
- **Təlimat (statement)** bir iş görür: `x = 5` (mənimsətmə), `if`, `for`, `def`.

`print(2 + 3)` təlimatdır, içindəki `2 + 3` isə ifadədir.

## Açar sözlər (keywords)

Açar sözlər Python-un **rezerv etdiyi** sözlərdir. Onları dəyişən və ya funksiya adı kimi istifadə etmək **olmaz**. Python 3-də 35 açar söz var:

```text
False   None    True    and     as      assert  async
await   break   class   continue def    del     elif
else    except  finally for     from    global  if
import  in      is      lambda  nonlocal not    or
pass    raise   return  try     while   with    yield
```

İmtahanda tez-tez soruşulan tələlər:

- `True`, `False`, `None` **böyük hərflə** yazılır. `true` açar söz deyil, adi addır.
- `print`, `input`, `len`, `int` açar söz **deyil**, bunlar daxili (built-in) funksiyalardır. Texniki olaraq `print = 5` yazmaq mümkündür, amma sonra `print()` işləməyəcək.

```python
import keyword
print(keyword.iskeyword("for"), keyword.iskeyword("print"))
# → True False
```

## Girinti (indentation)

Başqa dillərdə blok `{ }` ilə ayrılır. Python-da blok **girinti** ilə müəyyən olunur. `:` ilə bitən sətirdən (`if`, `for`, `while`, `def` …) sonra gələn sətirlər içəri çəkilməlidir.

```python
x = 7
if x > 5:
    print("böyük")
    print("hələ blokun içindəyik")
print("blokdan çıxdıq")
# → böyük
# → hələ blokun içindəyik
# → blokdan çıxdıq
```

Qaydalar:

- PEP 8 tövsiyəsi: **4 boşluq**.
- Eyni blokdakı bütün sətirlər **eyni** girintidə olmalıdır.
- Tab və boşluqları qarışdırmaq olmaz (Python 3-də `TabError`).
- Səhv girinti `IndentationError` verir və kod **heç işə düşmür**.

```text
if True:
print("salam")          # IndentationError: expected an indented block

if True:
    print("bir")
      print("iki")      # IndentationError: unexpected indent
```

Girinti mənanı dəyişir. Bu iki kod fərqli nəticə verir:

```python
for i in range(3):
    print("A")
print("B")
# → A
# → A
# → A
# → B
```

```python
for i in range(3):
    print("A")
    print("B")
# → A
# → B
# → A
# → B
# → A
# → B
```

## Şərhlər (comments)

Şərh `#` ilə başlayır və sətrin sonuna qədər davam edir. Interpreter şərhləri tamamilə nəzərə almır.

```python
# Bu tam sətirlik şərhdir
x = 10  # bu sətrin sonundakı şərhdir
# print("bu sətir işləmir")
print(x)
# → 10
```

Şərhlər iki üçün istifadə olunur: kodu izah etmək və bir sətri müvəqqəti "söndürmək".

Python-da çoxsətirli şərh üçün xüsusi sintaksis **yoxdur**. Bəzən `"""..."""` istifadə olunur, amma bu əslində **string**-dir, şərh deyil. `//` və `/* */` başqa dillərdəndir, Python-da işləmir.

```python
s = "# bu şərh deyil, string-in hissəsidir"
print(s)
# → # bu şərh deyil, string-in hissəsidir
```

## Qısa xülasə

- Hər sətirdə bir təlimat; `;` ilə birləşdirmək olar, amma tövsiyə olunmur.
- Açar sözlər ad kimi istifadə oluna bilməz; `print` açar söz deyil.
- Blok girinti ilə müəyyən olunur, standart 4 boşluq. Səhv girinti → `IndentationError`.
- Şərh `#` ilə başlayır; string daxilindəki `#` şərh deyil.
''')

D = [2]
concept("both", 1, "Which of the following is a Python keyword?", ["true", "print", "None", "input"], 2,
        "None açar sözdür və böyük hərflə yazılır. true kiçik hərflə açar söz deyil; print və input daxili funksiyalardır.", mono=True, d=D)
concept("both", 1, "What is the PEP 8 recommendation for indentation?", [
    "2 spaces per level", "4 spaces per level", "1 tab per level", "Any amount, as long as it is consistent across the file"], 1,
    "PEP 8 hər səviyyə üçün 4 boşluq tövsiyə edir. Python ardıcıllığı tələb edir, PEP 8 isə 4 boşluğu tövsiyə edir.", d=D)
out("both", 1, 'for i in range(2):\n    print("A")\nprint("B")', ["A\nA\nB", "A\nB\nA\nB", "A\nB", "B"], 0,
    "print(\"B\") girintisiz olduğu üçün dövrdən kənardadır və bir dəfə işləyir.", d=D)
out("both", 1, 'for i in range(2):\n    print("A")\n    print("B")', ["A\nB\nA\nB", "A\nA\nB", "A\nA\nB\nB", "A\nB"], 0,
    "Hər iki print eyni girintidədir, dövrün içindədir və hər iterasiyada işləyir.", d=D)
out("both", 1, 'x = 3\n# x = 10\nprint(x)  # x = 20', ["3", "10", "20", "SyntaxError"], 0,
    "# ilə başlayan hər şey şərhdir və icra olunmur.", d=D)
out("both", 1, 'print("Hello") ; print("World")', ["Hello\nWorld", "Hello World", "HelloWorld", "SyntaxError"], 0,
    "; bir sətirdə iki ayrı təlimatı ayırır; hər print öz sətrini çap edir.", d=D)
concept("both", 1, "Which line correctly comments out code in Python?", [
    "// print(x)", "/* print(x) */", "# print(x)", "<!-- print(x) -->"], 2,
    "Python-da şərh yalnız # ilə yazılır.", mono=True, d=D)
concept("both", 1, "Which of the following is an expression rather than a statement?", [
    "x = 5", "x + 5", "if x > 5:", "def f():"], 1,
    "x + 5 dəyər qaytarır, yəni ifadədir. Mənimsətmə, if və def təlimatdır.", mono=True, d=D)

# ════════════════════ GÜN 3 ════════════════════
lesson(3, "Literallar", r'''
**Literal** — kodda birbaşa yazılan sabit dəyərdir. `5`, `3.14`, `"salam"`, `True` — hamısı literaldır. Bu gün əsas tipləri və onların yazılış qaydalarını öyrənirsən.

## int — tam ədədlər

```python
print(42, -7, 0)
print(type(42))
# → 42 -7 0
# → <class 'int'>
```

Böyük ədədləri oxumaq üçün **alt xətt** `_` istifadə etmək olar. Python onu nəzərə almır:

```python
print(1_000_000 + 1)
# → 1000001
```

Python-da tam ədədin ölçü həddi yoxdur, istənilən böyüklükdə ola bilər:

```python
print(2 ** 100)
# → 1267650600228229401496703205376
```

Tələ: ədədin əvvəlinə 0 yazmaq olmaz: `07` → `SyntaxError` (yalnız `0` özü və `00` icazəlidir).

## float — kəsr ədədlər

Nöqtə olan hər ədəd float-dur, hətta kəsr hissəsi olmasa belə:

```python
print(3.14, 2.0, .5, 4.)
print(type(2.0))
# → 3.14 2.0 0.5 4.0
# → <class 'float'>
```

`.5` = `0.5`, `4.` = `4.0`. Hər ikisi düzgün yazılışdır.

### Elmi yazılış (scientific notation)

`e` və ya `E` "10-un qüvvəti" deməkdir. Nəticə **həmişə float** olur:

```python
print(1e3)
print(3E2)
print(2.5e-3)
print(type(1e3))
# → 1000.0
# → 300.0
# → 0.0025
# → <class 'float'>
```

Çox böyük və çox kiçik float-ları Python özü də elmi yazılışla göstərir:

```python
print(0.0000001)
print(1e20, 1e16)
# → 1e-07
# → 1e+20 1e+16
```

### Float dəqiqliyi

Float ikilik sistemdə saxlanır və bəzi onluq kəsrlər **dəqiq** yazıla bilmir:

```python
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
# → 0.30000000000000004
# → False
```

İmtahanda bu sual çox gəlir. Float-ları `==` ilə müqayisə etmək risklidir.

## str — mətn

String tək `'...'` və ya qoşa `"..."` dırnaqla yazılır, ikisi eynidir:

```python
print('salam' == "salam")
print(len(""))
# → True
# → 0
```

`''` və `""` boş string-dir. String daxilində digər tip dırnaq rahat istifadə olunur:

```python
print("It's Python")
print('O dedi: "Salam"')
# → It's Python
# → O dedi: "Salam"
```

Rəqəm dırnaq içindədirsə, o artıq ədəd deyil, string-dir: `"5"` ≠ `5`.

```python
print("5" + "5", 5 + 5)
# → 55 10
```

## bool — məntiqi dəyərlər

Yalnız iki dəyər var: `True` və `False` (böyük hərflə!). bool əslində int-in alt tipidir: `True` = 1, `False` = 0.

```python
print(True + True, True * 10, False + 5)
print(type(True))
# → 2 10 5
# → <class 'bool'>
```

## None — "heç nə"

`None` dəyərin olmadığını bildirir. Onun tipi `NoneType`-dır:

```python
x = None
print(x, type(x))
# → None <class 'NoneType'>
```

## type() funksiyası

İstənilən dəyərin tipini öyrənmək üçün:

```python
print(type(5), type(5.0), type("5"), type(True))
# → <class 'int'> <class 'float'> <class 'str'> <class 'bool'>
```

## İmtahan tələləri

- `1e3` int deyil, **float**-dur: `1000.0`.
- `"True"` string-dir, `True` isə bool.
- `True + True` = `2`.
- `0.1 + 0.2 == 0.3` → `False`.
- `1_000` = `1000`, amma `1__000` (iki alt xətt) və `_1000` ədəd deyil.

## Qısa xülasə

| Tip | Nümunə | Qeyd |
|---|---|---|
| int | `42`, `-7`, `1_000` | Həddi yoxdur |
| float | `3.14`, `.5`, `1e3` | Elmi yazılış həmişə float |
| str | `"abc"`, `''` | Dırnaq növü fərq etmir |
| bool | `True`, `False` | int-in alt tipi |
| NoneType | `None` | Dəyər yoxdur |
''')

D = [3]
out("both", 1, "print(type(1e3))", ["<class 'int'>", "<class 'float'>", "<class 'str'>", "1000"], 1,
    "Elmi yazılış həmişə float verir.", d=D)
out("both", 1, "print(1_000 + 1)", ["1001", "1_001", "2", "SyntaxError"], 0,
    "Alt xətt yalnız oxunaqlılıq üçündür: 1_000 = 1000.", d=D)
out("both", 1, "print(.5 + 4.)", ["4.5", "0.54", "SyntaxError", "4.05"], 0,
    ".5 = 0.5, 4. = 4.0, cəmi 4.5.", d=D)
out("both", 1, 'print("3" + "4", 3 + 4)', ["34 7", "7 7", "34 34", "TypeError"], 0,
    "Dırnaq içindəki rəqəmlər string-dir və + onları birləşdirir.", d=D)
out("both", 1, "print(True * 3 + False)", ["3", "True", "TrueTrueTrue", "4"], 0,
    "True = 1, False = 0: 1 * 3 + 0 = 3.", d=D)
out("both", 1, "x = None\nprint(type(x))", ["<class 'NoneType'>", "<class 'None'>", "None", "<class 'null'>"], 0,
    "None-un tipi NoneType-dır.", d=D)
concept("both", 1, "Which of the following is NOT a valid numeric literal in Python?", ["1_000", ".5", "07", "3e2"], 2,
        "Sıfırdan sonra rəqəm gələn tam ədəd (07) SyntaxError verir. Qalanları düzgündür.", mono=True, d=D)
concept("both", 1, "Which literal represents a Boolean value?", ['"True"', "true", "True", "TRUE"], 2,
        "Yalnız böyük hərflə başlayan True bool-dur. \"True\" string-dir.", mono=True, d=D)

# ════════════════════ GÜN 4 ════════════════════
lesson(4, "Say sistemləri", r'''
Python tam ədədləri dörd say sistemində yazmağa imkan verir. İmtahanda `0o17` və ya `0x1F` kimi literalın onluq dəyərini soruşurlar. Bunu kağız-qələmlə tez hesablamağı bacarmalısan.

## Dörd sistem

| Sistem | Əsas | Prefiks | Rəqəmlər | Nümunə |
|---|---|---|---|---|
| Binary (ikilik) | 2 | `0b` və ya `0B` | 0, 1 | `0b1010` = 10 |
| Octal (səkkizlik) | 8 | `0o` və ya `0O` | 0–7 | `0o17` = 15 |
| Decimal (onluq) | 10 | yoxdur | 0–9 | `15` |
| Hexadecimal (onaltılıq) | 16 | `0x` və ya `0X` | 0–9, A–F | `0x1F` = 31 |

**Vacib:** prefiks yalnız **yazılış** üsuludur. `print()` həmişə **onluq** sistemdə göstərir:

```python
print(0b1010, 0o17, 0x1F)
# → 10 15 31
```

## Onluq dəyəri necə hesablamaq?

Hər rəqəmi öz mövqeyinin qüvvəti ilə vur və topla. Sağdan sola mövqelər 0, 1, 2… olur.

**Binary** `0b1011`:

1·2³ + 0·2² + 1·2¹ + 1·2⁰ = 8 + 0 + 2 + 1 = **11**

**Octal** `0o157`:

1·8² + 5·8¹ + 7·8⁰ = 64 + 40 + 7 = **111**

**Hex** `0x2A`: A = 10

2·16 + 10 = **42**

Hex hərfləri: A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.

```python
print(0b1011, 0o157, 0x2A)
print(0xFF, 0b11111111)
# → 11 111 42
# → 255 255
```

## İkilik sistemdə tez saymaq

Bitlərin dəyərlərini əzbərlə: **1, 2, 4, 8, 16, 32, 64, 128**. Hansı bitlər 1-dirsə, onların dəyərlərini topla:

`0b110101` → bitlər sağdan: 1, 0, 1, 0, 1, 1 → 1 + 4 + 16 + 32 = **53**

```python
print(0b110101)
# → 53
```

## Əks çevirmə: bin(), oct(), hex()

Onluq ədədi digər sistemlərdə **string** kimi almaq üçün:

```python
print(bin(10), oct(15), hex(255))
print(type(bin(10)))
# → 0b1010 0o17 0xff
# → <class 'str'>
```

Diqqət: bu funksiyalar string qaytarır, ədəd yox.

String-dən ədədə çevirmək üçün `int()`-ə ikinci arqument kimi əsas verilir:

```python
print(int("1010", 2), int("17", 8), int("1F", 16))
# → 10 15 31
```

## Hesablamalar

Prefiksli literallar adi int-dir, onlarla hesablama aparmaq olar:

```python
print(0b101 + 1)
print(0x10 * 2)
print(0o10 + 0b10 + 0x10)
# → 6
# → 32
# → 26
```

Sonuncu: 8 + 2 + 16 = 26.

## İmtahan tələləri

- `0o8` → `SyntaxError`: səkkizlikdə 8 rəqəmi yoxdur.
- `0b102` → `SyntaxError`: ikilikdə yalnız 0 və 1.
- `0x1F` və `0x1f` eynidir — hex hərfləri böyük-kiçik fərq etmir.
- `print(0b11)` → `3`, `0b11` deyil.
- `bin()` string qaytarır, `bin(5) + 1` → `TypeError`.

## Qısa xülasə

- `0b` ikilik, `0o` səkkizlik, `0x` onaltılıq.
- print həmişə onluq göstərir.
- Hesablama: rəqəm × əsasın qüvvəti, topla.
- bin/oct/hex → string; int(s, əsas) → ədəd.
''')

D = [4]
out("02", 1, "print(0b1011)", ["11", "1011", "13", "9"], 0, "8 + 2 + 1 = 11.", d=D)
out("02", 1, "print(0o157)", ["111", "157", "103", "SyntaxError"], 0, "1·64 + 5·8 + 7 = 111.", d=D)
out("02", 1, "print(0x2A)", ["42", "210", "32", "2A"], 0, "2·16 + 10 = 42.", d=D)
out("02", 1, "print(0o10 + 0b10 + 0x10)", ["26", "30", "101010", "36"], 0, "8 + 2 + 16 = 26.", d=D)
out("02", 1, "print(bin(5))", ["0b101", "101", "5", "0b5"], 0, "bin() prefiksli string qaytarır.", d=D)
out("02", 1, 'print(int("11", 2) + int("11", 8))', ["12", "22", "1111", "TypeError"], 0,
    "int(\"11\", 2) = 3, int(\"11\", 8) = 9 → 12.", d=D)
concept("02", 1, "Which of the following is NOT a valid integer literal?", ["0b101", "0o78", "0xAF", "0O17"], 1,
        "Səkkizlik sistemdə yalnız 0–7 rəqəmləri var; 0o78 SyntaxError verir.", mono=True, d=D)
out("02", 1, "print(0xFF == 255, 0b11111111 == 0xff)", ["True True", "True False", "False True", "False False"], 0,
    "0xFF = 255 və 0b11111111 = 255; hex hərflərinin böyük-kiçikliyi fərq etmir.", d=D)

# ════════════════════ GÜN 5 ════════════════════
lesson(5, "Dəyişənlər", r'''
**Dəyişən (variable)** — dəyərə verilən addır. Python-da dəyişən "qutu" deyil, daha çox **etiketdir**: dəyər yaddaşda yaşayır, ad isə ona işarə edir. Bu fikir sonra siyahıların kopyalanmasında (Gün 20) çox vacib olacaq.

## Dəyişən yaratmaq

Python-da ayrıca elan (declaration) yoxdur. Dəyər mənimsədəndə dəyişən yaranır:

```python
stock = 120
name = "Carrus"
price = 9.5
print(name, stock, price)
# → Carrus 120 9.5
```

Dəyişənin tipi sabit deyil, yeni dəyər mənimsədəndə dəyişə bilər:

```python
x = 10
x = "on"
print(x)
# → on
```

Təyin olunmamış dəyişəni oxumaq `NameError` verir:

```text
print(total)    # NameError: name 'total' is not defined
```

## Ad qaydaları (məcburi)

1. Hərf (a–z, A–Z), rəqəm (0–9) və alt xətt `_` ola bilər.
2. **Rəqəmlə başlaya bilməz.**
3. Açar söz ola bilməz.
4. Boşluq, `-`, `$`, `@` kimi simvollar olmaz.
5. **Böyük-kiçik hərf fərqlidir**: `Stock`, `stock`, `STOCK` üç ayrı dəyişəndir.

| Ad | Düzgündür? | Səbəb |
|---|---|---|
| `user_age` | Bəli | |
| `_temp` | Bəli | Alt xəttlə başlaya bilər |
| `age2` | Bəli | Rəqəm sonda ola bilər |
| `2age` | Xeyr | Rəqəmlə başlayır |
| `user-age` | Xeyr | `-` çıxma operatorudur |
| `for` | Xeyr | Açar söz |
| `For` | Bəli | Açar söz `for`-dur, `For` başqa addır |
| `print` | Bəli, amma pis | Daxili funksiyanı "örtür" |

```python
Stock = 5
stock = 10
print(Stock + stock)
# → 15
```

## PEP 8 tövsiyələri (məcburi deyil, amma imtahanda soruşulur)

- Dəyişən və funksiya adları: **snake_case** → `total_price`, `user_name`.
- Sabitlər: **UPPER_CASE** → `MAX_SIZE`, `PI`.
- Siniflər: **CamelCase** → `StockItem`.
- Tək hərfli `l`, `O`, `I` adlarından qaç (1 və 0 ilə qarışır).
- `=` ətrafında bir boşluq: `x = 5`, `x=5` yox.

## Mənimsətmə növləri

### Sadə və zəncirli

```python
a = b = c = 0
print(a, b, c)
# → 0 0 0
```

### Çoxlu mənimsətmə

```python
x, y, z = 1, 2, 3
print(x, y, z)
# → 1 2 3
```

Sol və sağda elementlərin sayı uyğun olmalıdır, əks halda `ValueError`.

### Dəyərləri yerdəyişmə (swap)

Python-da müvəqqəti dəyişən lazım deyil:

```python
a = 5
b = 9
a, b = b, a
print(a, b)
# → 9 5
```

Sağ tərəf əvvəlcə tam hesablanır (`(9, 5)`), sonra sola paylanır.

## Qısaldılmış (augmented) operatorlar

`x = x + 3` əvəzinə `x += 3` yazılır. Bütün arifmetik operatorların belə forması var:

```python
x = 10
x += 3    # 13
x -= 1    # 12
x *= 2    # 24
x //= 5   # 4
x **= 2   # 16
x %= 7    # 2
print(x)
# → 2
```

Tələ: `x += 1` yalnız `x` artıq varsa işləyir. Yoxdursa `NameError`.

Diqqət: `x =+ 3` səhv yazılış deyil — bu `x = +3` deməkdir, yəni x sadəcə 3 olur:

```python
x = 10
x =+ 3
print(x)
# → 3
```

## Qısa xülasə

- Ad rəqəmlə başlamır, açar söz olmur, böyük-kiçik hərf fərqlidir.
- PEP 8: dəyişənlər snake_case, sabitlər UPPER_CASE.
- `a, b = b, a` dəyərləri yerdəyişir.
- `+=`, `-=`, `*=`, `//=`, `**=`, `%=` — qısaldılmış operatorlar.
''')

D = [5]
out("both", 1, "a = 3\nb = 8\na, b = b, a\nprint(a, b)", ["8 3", "3 8", "8 8", "3 3"], 0,
    "Sağ tərəf əvvəlcə (8, 3) kimi hesablanır, sonra a və b-yə paylanır.", d=D)
out("both", 1, "x = 10\nx =+ 4\nprint(x)", ["4", "14", "SyntaxError", "10"], 0,
    "x =+ 4 əslində x = +4 deməkdir, yəni x sadəcə 4 olur.", d=D)
out("both", 1, "a = b = 5\nb += 1\nprint(a, b)", ["5 6", "6 6", "5 5", "6 5"], 0,
    "int dəyişməzdir; b += 1 b-yə yeni dəyər verir, a 5 qalır.", d=D)
out("both", 1, "Total = 4\ntotal = 6\nprint(Total * total)", ["24", "16", "36", "NameError"], 0,
    "Total və total fərqli dəyişənlərdir: 4 * 6 = 24.", d=D)
out("both", 1, "x = 7\nx //= 2\nx **= 2\nprint(x)", ["9", "12.25", "49", "6"], 0,
    "7 // 2 = 3, sonra 3 ** 2 = 9.", d=D)
concept("both", 1, "Which of the following variable names is valid?", ["my-var", "2nd", "_count", "class"], 2,
        "_count düzgündür. my-var içində - var, 2nd rəqəmlə başlayır, class açar sözdür.", mono=True, d=D)
concept("both", 1, "According to PEP 8, how should a constant be named?", ["maxSize", "max_size", "MAX_SIZE", "MaxSize"], 2,
        "PEP 8: sabitlər böyük hərflə və alt xətlə yazılır.", mono=True, d=D)
out("both", 1, "x, y, z = 1, 2\nprint(x)", ["1", "None", "ValueError", "SyntaxError"], 2,
    "Sağda 2 dəyər, solda 3 ad var → ValueError (not enough values to unpack).",
    text="What happens when the following code is run?", d=D)
