from qlib import *

# ════════════════════ GÜN 6 ════════════════════
lesson(6, "Arifmetik operatorlar və prioritet", r'''
Bu, 1-ci blokun **ən çox sual gələn** mövzusudur. İmtahanda `print(2 ** 3 ** 2)` və ya `print(-7 // 2)` kimi sualları başda hesablamalısan. Bugünkü qaydaları dəqiq bilmək bir neçə sualı qazandırır.

## Yeddi arifmetik operator

| Operator | Ad | Nümunə | Nəticə |
|---|---|---|---|
| `+` | toplama | `7 + 2` | `9` |
| `-` | çıxma | `7 - 2` | `5` |
| `*` | vurma | `7 * 2` | `14` |
| `/` | bölmə | `7 / 2` | `3.5` |
| `//` | tam bölmə (floor division) | `7 // 2` | `3` |
| `%` | qalıq (modulo) | `7 % 2` | `1` |
| `**` | qüvvət | `7 ** 2` | `49` |

## Nəticənin tipi

- `/` **həmişə float** qaytarır, hətta bölünmə tam olsa belə.
- Digər operatorlarda: hər iki operand int-dirsə → int; ən azı biri float-dırsa → float.

```python
print(6 / 3, 6 // 3, 6.0 // 3)
print(2 ** 3, 2.0 ** 3, 2 ** -1)
# → 2.0 2 2.0
# → 8 8.0 0.5
```

Diqqət: `2 ** -1` = `0.5` — mənfi qüvvət float verir.

## // — aşağıya yuvarlaqlaşdırma

`//` nəticəni **mənfi sonsuzluğa doğru** yuvarlaqlaşdırır (floor), sıfıra doğru yox. Müsbət ədədlərdə fərq görünmür, mənfidə isə görünür:

```python
print(7 // 2, -7 // 2, 7 // -2)
print(7.5 // 2)
# → 3 -4 -4
# → 3.0
```

`-7 / 2 = -3.5` → aşağıya, yəni **-4**. Bu imtahanın sevimli tələsidir.

## % — qalıq

Qayda: `a == (a // b) * b + (a % b)`. Buradan çıxır ki, **qalığın işarəsi bölənin işarəsi ilə eynidir**:

```python
print(7 % 3, -7 % 3, 7 % -3, -7 % -3)
# → 1 2 -2 -1
```

`-7 % 3`: `-7 // 3 = -3`, `-3 * 3 = -9`, `-7 - (-9) = 2`.

`%` float-larla da işləyir: `7.5 % 2` = `1.5`.

Praktik istifadə: cüt/tək yoxlamaq (`n % 2 == 0`), son rəqəmi almaq (`n % 10`).

## Unary və binary operatorlar

- **Binary** — iki operandla: `a - b`.
- **Unary** — bir operandla: `-a`, `+a`.

```python
x = 5
print(-x, +x, - -x)
# → -5 5 5
```

## Prioritet cədvəli (yuxarıdan aşağı)

| Səviyyə | Operator | İstiqamət |
|---|---|---|
| 1 (ən güclü) | `**` | sağdan sola |
| 2 | unary `+`, `-` | |
| 3 | `*`, `/`, `//`, `%` | soldan sağa |
| 4 | binary `+`, `-` | soldan sağa |

### ** sağdan sola işləyir

```python
print(2 ** 3 ** 2)
print((2 ** 3) ** 2)
# → 512
# → 64
```

`2 ** 3 ** 2` = `2 ** (3 ** 2)` = `2 ** 9` = 512.

### ** unary minusdan güclüdür

```python
print(-2 ** 2)
print((-2) ** 2)
print(2 ** -1)
# → -4
# → 4
# → 0.5
```

`-2 ** 2` = `-(2 ** 2)` = -4. Amma `**`-dan **sağdakı** minus əvvəl tətbiq olunur: `2 ** -1`.

### Eyni səviyyə — soldan sağa

```python
print(10 / 5 * 2)
print(10 // 3 * 3 + 10 % 3)
print(2 * 3 % 4)
# → 4.0
# → 10
# → 2
```

`10 / 5 * 2` = `(10 / 5) * 2` = 4.0, `10 / (5 * 2)` yox.

## Mötərizə hər şeydən güclüdür

Şübhə olanda mötərizə yaz. İmtahanda isə mötərizəsiz ifadələri addım-addım açmalısan:

`1 + 2 * 3 ** 2 // 4 - 1`
1. `3 ** 2` = 9
2. `2 * 9` = 18
3. `18 // 4` = 4
4. `1 + 4 - 1` = 4

```python
print(1 + 2 * 3 ** 2 // 4 - 1)
# → 4
```

## String operatorları

`+` string-ləri birləşdirir, `*` təkrarlayır. Amma string ilə ədədi toplamaq olmaz:

```python
print("ab" + "cd", "ab" * 3, 3 * "-")
# → abcd ababab ---
```

`"ab" + 3` → `TypeError`. `"ab" * 2.0` → `TypeError` (yalnız int ilə vurmaq olar).

## Qısa xülasə

- `/` həmişə float; `//` aşağıya yuvarlaqlaşdırır; `%`-in işarəsi bölənlə eynidir.
- `**` sağdan sola və unary minusdan güclü: `-2 ** 2 = -4`.
- `*`, `/`, `//`, `%` eyni səviyyədə, soldan sağa.
''')

D = [6]
out("both", 1, "print(-2 ** 2)", ["-4", "4", "0.25", "-0.25"], 0,
    "** unary minusdan güclüdür: -(2 ** 2) = -4.", d=D)
out("both", 1, "print(2 ** -1)", ["0.5", "-2", "-0.5", "1"], 0,
    "** sağındakı minus əvvəl tətbiq olunur: 2 ** (-1) = 0.5.", d=D)
out("both", 1, "print(10 / 5 * 2)", ["4.0", "1.0", "4", "1"], 0,
    "Eyni səviyyə, soldan sağa: (10 / 5) * 2 = 4.0.", d=D)
out("both", 1, "print(-7 % 3)", ["2", "-1", "1", "-2"], 0,
    "-7 // 3 = -3; -3 * 3 = -9; -7 - (-9) = 2. Qalıq bölənin (3) işarəsini alır.", d=D)
out("both", 1, "print(1 + 2 * 3 ** 2 // 4 - 1)", ["4", "40", "3", "4.5"], 0,
    "3**2=9, 2*9=18, 18//4=4, 1+4-1=4.", d=D)
out("both", 1, "print(7.5 // 2)", ["3.0", "3", "3.75", "4.0"], 0,
    "Float iştirak etdiyi üçün nəticə float-dur: 3.0.", d=D)
out("both", 1, 'print("ab" * 2.0)', ["abab", "ab2.0", "TypeError", "abab.0"], 2,
    "String yalnız int-ə vurula bilər.", d=D)

# ════════════════════ GÜN 7 ════════════════════
lesson(7, "Bitwise operatorlar", r'''
Bitwise operatorlar ədədləri **bit-bit**, yəni ikilik sistemdə işləyir. Yalnız int ilə işləyir. Bu mövzu yalnız **PCEP-30-02**-də var — sənin imtahanında çıxacaq.

Başlamazdan əvvəl ikilik yazılışı xatırla: 1, 2, 4, 8, 16… bitləri.

## Altı operator

| Operator | Ad | Qayda |
|---|---|---|
| `&` | AND | hər iki bit 1-dirsə → 1 |
| `\|` | OR | ən azı biri 1-dirsə → 1 |
| `^` | XOR | bitlər fərqlidirsə → 1 |
| `~` | NOT (inversiya) | `~x = -x - 1` |
| `<<` | sola sürüşmə | `x << n = x * 2ⁿ` |
| `>>` | sağa sürüşmə | `x >> n = x // 2ⁿ` |

## &, |, ^ — sütun-sütun hesabla

`12` = `1100`, `10` = `1010`:

```text
   1100  (12)        1100  (12)        1100  (12)
 & 1010  (10)      | 1010  (10)      ^ 1010  (10)
 ------            ------            ------
   1000  (8)         1110  (14)        0110  (6)
```

```python
print(12 & 10, 12 | 10, 12 ^ 10)
# → 8 14 6
```

**Ən böyük tələ:** `^` qüvvət **deyil**! `2 ^ 3` = 1 (`10 ^ 11 = 01`), 8 yox. Qüvvət `**`-dır.

```python
print(2 ^ 3, 2 ** 3)
# → 1 8
```

## ~ — inversiya

`~x` bütün bitləri çevirir. Python-da nəticə həmişə **`-x - 1`**-dir. Bunu əzbərlə, bit hesablamağa ehtiyac yoxdur:

```python
print(~5, ~0, ~-1, ~-6)
# → -6 -1 0 5
```

## << və >> — sürüşmə

Sola sürüşmə 2-yə vurmaq, sağa sürüşmə 2-yə tam bölməkdir:

```python
print(3 << 2, 1 << 4)
print(20 >> 2, 7 >> 1)
# → 12 16
# → 5 3
```

`3 << 2` = 3 · 4 = 12. `7 >> 1` = 7 // 2 = 3.

## Bitwise və məntiqi operatorların fərqi

`and`, `or`, `not` — **məntiqi** operatorlardır (Gün 8), bütöv dəyərlə işləyir. `&`, `|`, `~` isə bitlərlə:

```python
print(6 and 3, 6 & 3)
print(6 or 3, 6 | 3)
# → 3 2
# → 6 7
```

## Prioritet

Bitwise operatorların prioriteti arifmetikadan **aşağıdır**, müqayisədən yuxarıdır:

`~` (unary) → `**` ilə yanaşı yuxarıda, sonra arifmetika → `<<` `>>` → `&` → `^` → `|` → müqayisə (`==`, `<`…) → `not` → `and` → `or`

Ən vacib nəticələr:

```python
print(1 + 2 << 1)
print(16 >> 2 ^ 1)
print(5 & 3 | 8)
print(1 | 2 ^ 3 & 4)
# → 6
# → 5
# → 9
# → 3
```

- `1 + 2 << 1` = `(1 + 2) << 1` = 6 (toplama sürüşmədən güclüdür).
- `16 >> 2 ^ 1` = `(16 >> 2) ^ 1` = `4 ^ 1` = 5.
- `5 & 3 | 8` = `(5 & 3) | 8` = `1 | 8` = 9.
- `1 | 2 ^ 3 & 4`: əvvəl `3 & 4 = 0`, sonra `2 ^ 0 = 2`, sonra `1 | 2 = 3`.

## Qısaldılmış formalar

`&=`, `|=`, `^=`, `<<=`, `>>=` da var:

```python
x = 5
x <<= 1
x |= 1
print(x)
# → 11
```

## Qısa xülasə

- `&` AND, `|` OR, `^` XOR (qüvvət deyil!), `~x = -x - 1`.
- `x << n = x * 2ⁿ`, `x >> n = x // 2ⁿ`.
- Prioritet: arifmetika > sürüşmə > `&` > `^` > `|`.
''')

D = [7]
out("02", 1, "print(12 & 10, 12 | 10)", ["8 14", "14 8", "2 22", "6 14"], 0,
    "1100 & 1010 = 1000 (8); 1100 | 1010 = 1110 (14).", d=D)
out("02", 1, "print(2 ^ 3)", ["8", "1", "5", "6"], 1,
    "^ XOR-dur: 10 ^ 11 = 01 → 1. Qüvvət ** ilə yazılır.", d=D)
out("02", 1, "print(~-6)", ["5", "6", "-7", "7"], 0,
    "~x = -x - 1 → 6 - 1 = 5.", d=D)
out("02", 1, "print(1 + 2 << 1)", ["6", "5", "4", "3"], 0,
    "Toplama sürüşmədən güclüdür: (1 + 2) << 1 = 6.", d=D)
out("02", 1, "print(5 & 3 | 8)", ["9", "1", "8", "11"], 0,
    "& |-dən güclüdür: (5 & 3) | 8 = 1 | 8 = 9.", d=D)
out("02", 1, "print(6 and 3, 6 & 3)", ["3 2", "True 2", "2 3", "6 2"], 0,
    "and son yoxlanan dəyəri (3) qaytarır; 110 & 011 = 010 = 2.", d=D)
out("02", 1, "x = 5\nx <<= 1\nx |= 1\nprint(x)", ["11", "10", "6", "3"], 0,
    "5 << 1 = 10 (1010), 1010 | 0001 = 1011 = 11.", d=D)

# ════════════════════ GÜN 8 ════════════════════
lesson(8, "Müqayisə və məntiq operatorları", r'''
Bu gün şərtlərin əsasını öyrənirsən: müqayisə operatorları `True`/`False` qaytarır, məntiqi operatorlar isə onları birləşdirir. Sabah `if`-lərə keçəndə bunlar hər yerdə olacaq.

## Müqayisə (relational) operatorları

| Operator | Mənası |
|---|---|
| `==` | bərabərdir |
| `!=` | bərabər deyil |
| `>` `<` | böyük, kiçik |
| `>=` `<=` | böyük-bərabər, kiçik-bərabər |

```python
print(5 == 5.0, 5 != 5, 3 >= 3, 2 < 1)
# → True False True False
```

`=` mənimsətmədir, `==` müqayisədir. `if x = 5:` → `SyntaxError`.

### Fərqli tiplər

- int və float müqayisə olunur: `1 == 1.0` → `True`.
- Ədəd və string heç vaxt bərabər deyil: `"5" == 5` → `False` (xəta yox!).
- Amma ədədi string ilə **böyük-kiçik** müqayisə etmək olmaz: `"5" < 6` → `TypeError`.
- `True == 1` → `True`, çünki bool int-in alt tipidir.

```python
print("5" == 5, True == 1, 0.5 == 1/2)
# → False True True
```

### Zəncirli müqayisə

Python riyaziyyatdakı kimi yazmağa icazə verir:

```python
x = 7
print(1 < x < 10)
print(1 < x > 5)
print(3 == 3 == 3.0)
# → True
# → True
# → True
```

`a < b < c` → `a < b and b < c`. Diqqət: `1 < x > 5` qəribə görünsə də düzgündür: `1 < 7 and 7 > 5`.

## Məntiqi operatorlar: not, and, or

| A | B | A and B | A or B |
|---|---|---|---|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

`not` tək operandla işləyir: `not True` → `False`.

### Prioritet

Müqayisə → `not` → `and` → `or`. Yəni `and` `or`-dan güclüdür:

```python
print(True or False and False)
print((True or False) and False)
print(not 1 == 2)
# → True
# → False
# → True
```

- `True or (False and False)` = `True or False` = `True`.
- `not 1 == 2` = `not (1 == 2)` = `not False` = `True`.

## Truthy və falsy

Python-da hər dəyər şərt kimi istifadə oluna bilər. **Falsy** (yalan sayılan) dəyərlər:

`False`, `None`, `0`, `0.0`, `""` (boş string), `[]`, `()`, `{}`, `set()`

Qalan hər şey **truthy**-dir: `"0"`, `" "`, `[0]`, `-1` də daxil.

```python
print(bool(0), bool(""), bool([]), bool("0"), bool(-1), bool([0]))
# → False False False True True True
```

## and / or əslində nə qaytarır?

Bu imtahanda çox gəlir. `and` və `or` **həmişə True/False qaytarmır** — operandlardan birini qaytarır:

- `a and b` → `a` falsy-dirsə **a**-nı, əks halda **b**-ni qaytarır.
- `a or b` → `a` truthy-dirsə **a**-nı, əks halda **b**-ni qaytarır.

```python
print(0 and 5, 3 and 5, 3 and 0)
print(0 or 5, 3 or 5, 0 or "")
# → 0 5 0
# → 5 3
```

Son `0 or ""` boş string qaytarır, ona görə ikinci sətrin sonunda heç nə görünmür.

`not` isə həmişə bool qaytarır: `not 5` → `False`, `not ""` → `True`.

## Short-circuit (qısa qapanma)

Nəticə bəlli olan kimi Python qalanını **hesablamır**:

- `False and X` → X yoxlanmır.
- `True or X` → X yoxlanmır.

```python
x = 0
print(x != 0 and 10 / x > 1)
print(x == 0 or 10 / x > 1)
# → False
# → True
```

`10 / x` heç vaxt hesablanmadı, ona görə `ZeroDivisionError` çıxmadı. Bu texnikadan stok sistemində "əgər say 0 deyilsə orta qiyməti hesabla" kimi yoxlamalarda istifadə olunur.

## Qısa xülasə

- `==` müqayisə, `=` mənimsətmə. `"5" == 5` → `False`, `"5" < 5` → `TypeError`.
- Zəncir: `a < b < c` = `a < b and b < c`.
- Prioritet: not > and > or.
- `and`/`or` operandlardan birini qaytarır; short-circuit qalanını hesablamır.
''')

D = [8]
out("both", 1, "print(True or False and False)", ["True", "False", "None", "SyntaxError"], 0,
    "and or-dan güclüdür: True or (False and False) = True.", d=D)
out("both", 1, "print(0 or 5, 3 and 0)", ["5 0", "True False", "5 3", "0 0"], 0,
    "or ilk truthy-ni (5), and ilk falsy-ni (0) qaytarır.", d=D)
out("both", 1, "x = 7\nprint(1 < x > 5)", ["True", "False", "SyntaxError", "TypeError"], 0,
    "Zəncir: 1 < 7 and 7 > 5 → True.", d=D)
out("both", 1, 'print(bool("0"), bool(0.0), bool([0]))', ["True False True", "False False True", "False False False", "True False False"], 0,
    "\"0\" boş olmayan string-dir (truthy), 0.0 falsy, [0] boş olmayan siyahıdır (truthy).", d=D)
out("both", 1, 'print("5" < 6)', ["True", "False", "TypeError", "ValueError"], 2,
    "String ilə int-i < ilə müqayisə etmək olmaz. == ilə isə sadəcə False olardı.",
    text="What happens when the following code is run?", d=D)
out("both", 1, "x = 0\nprint(x != 0 and 10 / x > 1)", ["False", "True", "ZeroDivisionError", "0"], 0,
    "Short-circuit: x != 0 False olduğu üçün 10 / x heç hesablanmır.", d=D)
out("both", 1, "print(not 1 == 2, not 5)", ["True False", "False False", "True True", "False True"], 0,
    "not (1 == 2) = True; not 5 = False (5 truthy-dir).", d=D)

# ════════════════════ GÜN 9 ════════════════════
lesson(9, "Type casting", r'''
**Type casting** — dəyərin tipini dəyişməkdir. Ən çox istifadə olunan yer: `input()` həmişə string qaytarır və onu hesablama üçün ədədə çevirmək lazımdır.

## int()

```python
print(int("42"), int(3.99), int(-3.99), int(True))
# → 42 3 -3 1
```

Qaydalar:

- Float-dan int: kəsr hissə **atılır** (sıfıra doğru), yuvarlaqlaşdırılmır. `int(3.99)` = 3, `int(-3.99)` = -3.
- String-dən: string **tam ədəd** formatında olmalıdır. Kənar boşluqlara icazə var.

```python
print(int("  12  "), int("-7"), int("+5"))
# → 12 -7 5
```

Xəta verən hallar (hamısı `ValueError`):

```text
int("3.5")     # ValueError — nöqtəli string int-ə birbaşa çevrilmir
int("12a")     # ValueError
int("")        # ValueError
int("1 000")   # ValueError — ortada boşluq
```

Nöqtəli string-i int-ə çevirmək üçün iki addım: `int(float("3.5"))` → 3.

`int(None)` və `int([1])` isə `TypeError` verir — çünki tip ümumiyyətlə uyğun deyil.

**ValueError ilə TypeError fərqi:** tip düzgündür, amma dəyər yararsızdır → `ValueError` (`int("abc")`). Tip ümumiyyətlə uyğun deyil → `TypeError` (`int(None)`, `"a" + 1`).

## float()

```python
print(float("3.5"), float(7), float("1e2"), float("  -2 "))
# → 3.5 7.0 100.0 -2.0
```

`float("abc")` → `ValueError`.

## str()

İstənilən dəyəri string-ə çevirir. Ədədi mətnə birləşdirmək üçün lazımdır:

```python
qty = 15
print("Stokda " + str(qty) + " ədəd")
print(str(3.0), str(True), str(None))
# → Stokda 15 ədəd
# → 3.0 True None
```

`"Stokda " + qty` → `TypeError`.

## bool()

Gün 8-dəki truthy/falsy qaydası:

```python
print(bool(0), bool(-2), bool(""), bool(" "), bool("False"))
# → False True False True True
```

Tələ: `bool("False")` → `True`, çünki boş olmayan string-dir.

## Avtomatik (implicit) çevirmə

Python bəzən tipi özü çevirir:

- int + float → float: `2 + 1.0` = `3.0`
- bool ədəd kimi: `True + 1` = 2
- Amma str ilə ədəd **heç vaxt** avtomatik çevrilmir.

```python
print(2 + 1.0, True + 1, 10 / 2)
# → 3.0 2 5.0
```

## Zəncirli çevirmələr

İmtahan sualları bir neçə çevirməni birləşdirir. İçdən çölə hesabla:

```python
print(int(float("7.8")) + 1)
print(str(int(9.9)) * 2)
print(float(str(5) + "5"))
print(int("1" + "0") ** 2)
# → 8
# → 99
# → 55.0
# → 100
```

- `float("7.8")` = 7.8 → `int` = 7 → +1 = 8.
- `int(9.9)` = 9 → `"9"` → `"9" * 2` = `"99"`.
- `"5" + "5"` = `"55"` → 55.0.
- `"10"` → 10 → 100.

## round() — bonus

`int()` kəsir, `round()` yuvarlaqlaşdırır:

```python
print(int(2.7), round(2.7), round(3.14159, 2))
# → 2 3 3.14
```

## Qısa xülasə

- `int(3.9)` = 3 (kəsir), `int("3.9")` → `ValueError`.
- `input()` string qaytarır → hesablama üçün `int()`/`float()`.
- Yararsız dəyər → `ValueError`; uyğunsuz tip → `TypeError`.
- `bool("False")` = `True`.
''')

D = [9]
out("both", 1, 'print(int(float("7.8")) + 1)', ["8", "9", "8.8", "ValueError"], 0,
    "7.8 → int 7 → +1 = 8.", d=D)
out("both", 1, 'print(int("3.5"))', ["3", "4", "3.5", "ValueError"], 3,
    "int() nöqtəli string-i qəbul etmir. Əvvəlcə float(), sonra int() lazımdır.",
    text="What happens when the following code is run?", d=D)
out("both", 1, "print(str(int(9.9)) * 2)", ["99", "18", "19.8", "9.99.9"], 0,
    "int(9.9) = 9 → \"9\" → \"9\" * 2 = \"99\".", d=D)
out("both", 1, 'print(bool("False"), bool(" "))', ["True True", "False False", "False True", "True False"], 0,
    "Hər ikisi boş olmayan string-dir, yəni truthy.", d=D)
out("both", 1, "print(int(None))", ["0", "None", "TypeError", "ValueError"], 2,
    "None tipi int-ə çevrilə bilmir → TypeError (ValueError yox).",
    text="What happens when the following code is run?", d=D)
out("both", 1, 'print(float(str(5) + "5"))', ["55.0", "10.0", "5.5", "TypeError"], 0,
    "\"5\" + \"5\" = \"55\" → 55.0.", d=D)
out("both", 1, 'print(int("  -12 ") * 2)', ["-24", "24", "ValueError", "-12-12"], 0,
    "Kənar boşluqlar nəzərə alınmır: -12 * 2 = -24.", d=D)

# ════════════════════ GÜN 10 ════════════════════
lesson(10, "Input / Output", r'''
Bu gün konsolla işləməyi öyrənirsən: `print()` ilə çıxış, `input()` ilə giriş. `print()`-in `sep` və `end` parametrləri imtahanda demək olar ki, hər dəfə çıxır.

## print() əsasları

`print()` istənilən sayda arqument qəbul edir və onları **boşluqla** ayırır, sonunda **yeni sətrə** keçir:

```python
print("Carrus", 2026, 9.5, True)
print()
print("son")
# → Carrus 2026 9.5 True
# →
# → son
```

Boş `print()` sadəcə boş sətir çap edir.

## sep — ayırıcı

`sep` arqumentlər **arasına** qoyulur (default `" "`):

```python
print("a", "b", "c", sep="-")
print("a", "b", "c", sep="")
print(2026, 12, 4, sep="/")
print("tək", sep="***")
# → a-b-c
# → abc
# → 2026/12/4
# → tək
```

Tək arqument olanda `sep` heç nə etmir — arasına qoyulacaq yer yoxdur.

## end — son

`end` ən sona qoyulur (default `"\n"` — yeni sətir). Dəyişsən, növbəti print eyni sətirdə davam edir:

```python
print("Salam", end=" ")
print("dünya", end="!")
print()
for i in range(3):
    print(i, end=",")
print("son")
# → Salam dünya!
# → 0,1,2,son
```

`sep` və `end` birlikdə:

```python
print(1, 2, 3, sep="+", end="=6\n")
# → 1+2+3=6
```

Diqqət: `sep` və `end` **keyword argument**-dir, adla yazılmalıdır. `print("a", "b", "-")` sadəcə üç dəyər çap edir.

## input()

`input()` istifadəçidən mətn oxuyur. İstəyə görə əvvəlcə mesaj göstərir:

```text
name = input("Adın nədir? ")
print("Salam,", name)
```

**Ən vacib qayda: input() HƏMİŞƏ string qaytarır.** İstifadəçi `5` yazsa da, `"5"` alırsan:

```text
a = input()          # istifadəçi 2 yazır
b = input()          # istifadəçi 3 yazır
print(a + b)         # 23  — string birləşməsi!
print(int(a) + int(b))  # 5
```

Ədəd lazımdırsa, çevirmək lazımdır:

```text
qty = int(input("Say: "))
price = float(input("Qiymət: "))
print("Cəmi:", qty * price)
```

İstifadəçi `int()`-ə uyğun olmayan şey yazsa (`"3.5"`, `"abc"`), `ValueError` çıxır.

## Bir sətirdə bir neçə dəyər

```python
line = "4 7"
a, b = line.split()
print(int(a) * int(b))
# → 28
```

(Real proqramda `line = input()` olardı; `split()` Gün 24-də ətraflı gələcək.)

## İmtahan tipli nümunələr

```python
print("A", "B", sep="", end="")
print("C")
print(1, 2, sep="\n")
# → ABC
# → 1
# → 2
```

```python
x = "10"
print(x * 2, int(x) * 2)
print(x + "1", int(x) + 1)
# → 1010 20
# → 101 11
```

## Qısa xülasə

- `print(a, b)` → arqumentlər boşluqla, sonda yeni sətir.
- `sep` arqumentlərin arasına, `end` ən sona qoyulur.
- `input()` həmişə string qaytarır → hesablamadan əvvəl `int()`/`float()`.
- Bu proqram axını: giriş → çevirmə → hesablama → çıxış.
''')

D = [10]
out("both", 1, 'print("A", "B", sep="", end="")\nprint("C")', ["ABC", "AB\nC", "A B C", "A BC"], 0,
    "sep=\"\" ayırıcını silir, end=\"\" yeni sətri silir, C eyni sətirdə davam edir.", d=D)
out("both", 1, 'print(1, 2, sep="\\n")', ["1\n2", "1 2", "1\\n2", "12"], 0,
    "\\n ayırıcı kimi yeni sətir yaradır.", d=D)
out("both", 1, 'for i in range(3):\n    print(i, end=",")\nprint("end")', ["0,1,2,end", "0,1,2\nend", "0\n1\n2\nend", "0,1,2,\nend"], 0,
    "end=\",\" yeni sətri vergüllə əvəz edir, son print də eyni sətirdə davam edir.", d=D)
out("both", 1, 'print("one", sep="***")', ["one", "***one", "one***", "***one***"], 0,
    "Tək arqumentdə sep istifadə olunmur.", d=D)
out("both", 1, "a = input()\nb = input()\nprint(a * 2 + b)", ["443", "11", "4 4 3", "TypeError"], 0,
    "a = \"4\", b = \"3\" string-dir: \"4\" * 2 + \"3\" = \"443\".",
    text="The user enters 4 and then 3. What is the output?", inp=["4", "3"], d=D)
out("both", 1, "n = int(input())\nprint(n // 2, n % 2)", ["3 1", "3.5 1", "3 0", "ValueError"], 0,
    "n = 7: 7 // 2 = 3, 7 % 2 = 1.", text="The user enters 7. What is the output?", inp=["7"], d=D)
out("both", 1, 'print(1, 2, 3, sep="+", end="=6\\n")', ["1+2+3=6", "1 2 3=6", "1+2+3+=6", "6"], 0,
    "Arqumentlərin arasına +, sona =6 qoyulur.", d=D)
