# Что мне удалось найти

Способ, которым я смог получить текст, заключается в том, что первые 3 страницы LP2 не должны расшифровываться как линейный текст. 

Вместо этого, руны образуют двумерную карту, в которой зашифрованный текст и ключи, которые способны его расшифровать, находятся в одном месте.

Страницы 0, 1, 2 содержат 262, 266, 201 рун. Вместе это образует 729 рун, что является квадратом 27 х 27. Именно в виде квадрата я и разместил руны, и начал исследовать их не так, как это делали другие.

Первый ключ может быть найден через симметрию: среди всех 625 окон 3 х 3, ровно одно представляет собой зеркало. Левая и правая руны отражены. Его средняя строка, **AE – J – EA**, и является этим первым ключом. 

Используя необычный подход исследования геометрии и отказа от линейного восприятия, мне удалось восстановить текст. Я считаю его очень убедительным по многим причинам. Все это читатель сам увидит в отчетах, если будет достаточно настойчив, чтобы прочитать это.

Всего получилось найти 39 зашифрованных блоков текста, к которым я нашел ключи.

## Proposed plaintext

<p align="center">
  <strong>
    As I go, the weather turns cold.<br>
    I may cry now.
  </strong>
</p>

<p align="center">
  <strong>
    The idea of the end is death.<br>
    See you soon, then.
  </strong>
</p>

<p align="center">
  <strong>
    The key is to go to the east of the map.
  </strong>
</p>

<p align="center">
  <strong>
    Life may be the death of you.<br>
    Go, do as I ask.
  </strong>
</p>

<p align="center">
  <strong>
    Die.
  </strong>
</p>

---

<p align="center">
  <strong>
    Я иду, и погода становится все холоднее.<br>
    Кажется, теперь я заплачу.
  </strong>
</p>

<p align="center">
  <strong>
    Сама мысль о конечности вещей, это тупик и духовное уродство.<br>
    А значит, на самом деле мы с тобой еще увидимся.
  </strong>
</p>

<p align="center">
  <strong>
    Разгадка в том, чтобы отправиться на восток карты.
    (По факту, это игра слов, ключ и MAP, то есть надо взглянуть на ключ, дающий MAPLIFE, на его GP, расположение, и так далее. Это все подсказка.)
  </strong>
</p>

<p align="center">
  <strong>
    Жизнь и живое, на самом деле могут принести тебе погибель.<br>
    Иди, и выполни мою просьбу.
  </strong>
</p>

<p align="center">
  <strong>
    Умри.
  </strong>
</p>

---

# Простыми словами, какой способ решения я предлагаю

Главная идея в том, что карта выполняет 2 задачи одновременно: она содержит зашифрованное сообщение, и она содержит данные, из которых выбираются ключи (эти ключи ищутся, их позиции зашифрованы; много ключей и нужно найти истинный).

Таким образом, ключ — это не поиск за пределами книги. Это взгляд на саму книгу. В методе, который я обнаружил, ключ это группа из 3 рун, имеющая центр и две равноудаленные от центра руны. 

Что любопытно, начальные маршруты простые, а сами ключи зеркальные. Остальные маршруты уже не простые, и ключи не зеркальные. Это говорит о том, что автор этого шифра явно хотел, чтобы в начале решающий смог понять устройство алгоритма. Это не бредовый шифр, а разумный и продуманный.

Я выделил две основные особенности этого шифрования:

1. **Расшифровка, уже зная все нужные данные.** Зная четко шифрклетки и четко ключ, то есть зная их точное расположение на карте, текст получается быстро и легко, так как это Виженер шифр. Вся суть в том, что ключи и шифрклетки находятся в одной и той же карте. Проблема именно в точном их нахождении.

2. **Как найти истинный маршрут?** Это основная проблема. Я опирался на нумерологические связи, в том числе и геометрию. Если автор хотел, чтобы его шифр поняли, то как бы он смог это сделать, не говоря ни слова об устройстве шифра, или даже банально ложности линейного подхода? Конечно же через числа. Здесь, в основном, это тотиент Эйлера, и GP суммы, и всякие другие разумные переплетения.




There are two different problems to solve:

1. **Decrypting a block:** once the three key cells, the ciphertext cells and their reading order are known, the arithmetic gives an exact sequence of runes.
2. **Finding the route:** determine which key and ciphertext cells to use next. This is the harder part. My original reconstruction uses geometric and numerical relationships; the decoder formalizes many of these as constraints on possible continuations.

### 1. Turn the three pages into a map

#### https://2retooz270703.github.io/Liber-Primus-27x27-Map-3-Rune-Nodes-Totient-Decryption/

I take the runes from page 0, followed by page 1 and page 2, in their original reading order. I leave out the separators (dots) when constructing the grid, but do not rearrange or remove any runes. I fill the first row with 27 runes, then the second row with the next 27, and so on.

```text
                  Columns
           1    2    3   ...   27
Row  1     1    2    3   ...   27
Row  2    28   29   30   ...   54
     ...
Row 14   352  353  354   ...  378
     ...
Row 27   703  704  705   ...  729
```

The numbers in this diagram are **positions**, not rune values. Every cell now has an address `(row, column)` and a position in the original sequence:

```text
position = 27 × (row − 1) + column
```

For example, `(13,12)` is position `27 × 12 + 12 = 336`. The exact center of the square is `(14,14)`, position 365. There are 13 cells on either side of it along either axis.

This layout makes relationships visible that cannot be described as simply in a single line of runes: horizontal and vertical symmetry, diagonal movement, equal distances and rotations of the entire square.

### 2. Give each rune a number

Liber Primus uses a 29-rune alphabet. For the cipher arithmetic I number the runes from 0 to 28 in Gematria Primus order.

| Rune  | Reading | Index | Rune  | Reading | Index |
| :---: | :-----: | ----: | :---: | :-----: | ----: |
| ᚠ     | F       | 0     | ᛋ     | S/Z     | 15    |
| ᚢ     | U/V     | 1     | ᛏ     | T       | 16    |
| ᚦ     | TH      | 2     | ᛒ     | B       | 17    |
| ᚩ     | O       | 3     | ᛖ     | E       | 18    |
| ᚱ     | R       | 4     | ᛗ     | M       | 19    |
| ᚳ     | C/K     | 5     | ᛚ     | L       | 20    |
| ᚷ     | G       | 6     | ᛝ     | NG/ING  | 21    |
| ᚹ     | W       | 7     | ᛟ     | OE      | 22    |
| ᚻ     | H       | 8     | ᛞ     | D       | 23    |
| ᚾ     | N       | 9     | ᚪ     | A       | 24    |
| ᛁ     | I       | 10    | ᚫ     | AE      | 25    |
| ᛄ     | J       | 11    | ᚣ     | Y       | 26    |
| ᛇ     | EO      | 12    | ᛡ     | IA/IO   | 27    |
| ᛈ     | P       | 13    | ᛠ     | EA      | 28    |
| ᛉ     | X       | 14    |       |         |       |

A rune such as TH or EA represents two Latin letters but occupies only one cell. This is why WEATHER, for example, consists of five runes rather than seven.

It is important not to confuse three different numbers:

- **Cell position:** where a rune is located in the map (1–729).
- **Rune index:** which rune it is (0–28), used in the cipher.
- **Gematria Primus prime value:** the corresponding prime number, used for numerical comparisons and checksums, not for the basic subtraction. For example, I has index 10 and prime value 31.

### 3. Understand the two mathematical functions

The method uses Euler's totient function, written `φ(n)`, and the Möbius function, written `μ(n)`. Neither requires advanced mathematics to calculate for these small numbers.

**Euler's totient φ** counts how many integers from 1 to n have no common divisor greater than 1 with n.

For example, the numbers 1, 3, 7 and 9 are coprime to 10. Therefore `φ(10) = 4`.

For a prime number p, every positive integer smaller than p is coprime to it, so `φ(p) = p − 1`. Thus `φ(11) = 10`.

**Möbius μ** gives one of three values. Factor the number into primes:

| Number | Prime factors | μ     | Why                     |
| -----: | ------------- | ----: | ----------------------- |
| 1      | None          | +1    | Defined this way        |
| 5      | 5             | −1    | One distinct prime      |
| 6      | 2 × 3         | +1    | Two distinct primes     |
| 30     | 2 × 3 × 5     | −1    | Three distinct primes   |
| 4      | 2 × 2         | 0     | A repeated prime factor |
| 12     | 2 × 2 × 3     | 0     | A repeated prime factor |

If any prime factor repeats, μ is zero. Otherwise, an even number of factors gives +1 and an odd number gives −1.

In my method, φ can change the center rune of a key.

### 4. Find a key node inside the map

**A node is a straight line of three equally spaced rune cells.** The middle cell is the center, and the two outer cells are the same distance from that center.

```text
Horizontal:      A --- B --- C

Vertical:        A
                 |
                 B
                 |
                 C

Diagonal:        A
                   \
                    B
                      \
                       C
```

The letters here stand for arbitrary rune cells, not literal plaintext. Nodes can be horizontal, vertical or diagonal, and their cells do not have to be adjacent. Their spacing is part of the geometry.

A node is the **source of a key**, not necessarily the place where the encrypted word is stored. The ciphertext may be somewhere else on the map. Some cells can even serve as ciphertext in one block and key material in another.

For a node with indices `(a,b,c)`, I either keep all three indices unchanged or transform the middle one with Euler's totient:

```text
Original node:    (a, b,    c)
Derived key:      (a, φ(b), c)    if center transformation is used
```

**The outside runes do not change.**

### 5. Align the key before using it

A three-rune key has three possible cyclic alignments:

```text
Phase 0:  a b c
Phase 1:  b c a
Phase 2:  c a b
```

Instead of selecting a rotation by looking at the English output, the alignment rule calculates:

```text
signature = ( μ(φ(a)), μ(φ(b)), μ(φ(c)) )
phase     = sum of the three signature values mod 3
```

Rotate left by the calculated phase. For instance, a signature `(1,0,1)` gives phase 2, so the first two key elements move to the end (c a b).

### 6. Read and decrypt a block

Once the key is aligned, repeat it over the chosen ciphertext cells. The cipher subtracts the matching key index from each ciphertext index, modulo 29:

```text
P = (C − K) mod 29
```

There are 29 possible rune indices, so a negative result wraps around. For example, `13 − 14 = −1`, which becomes `28` after adding 29. Index 28 is EA.

**Every block starts its own repeated key stream.** A five-rune block uses the first, second, third, first and second key components. A two-rune block can use just the first two components.

---

## Worked example 1: AS I GO, THE

This is the opening block of the proposed reading. I will show where its key comes from, how the location of the ciphertext is obtained in the original reconstruction, and how every rune is decrypted.

### A. The opening node

The first key does not have to be found by guessing words or calculating coordinates from the red heading. There is a much simpler way to locate its source: look for a small symmetric pattern inside the 27 × 27 map.

The symmetric illustrations on the original pages 0–2 inspired me to look for a similar principle in the arrangement of the runes. The following 3 × 3 window stands out:

| Row    | Column 11 | Column 12 | Column 13 |
| -----: | :-------: | :-------: | :-------: |
| 12     | M         | H         | M         |
| **13** | **AE**    | **J**     | **EA**    |
| 14     | EO        | AE        | OE        |

```text
          Reflection axis
                 │
         M       H       M
        AE       J       EA
        EO       AE      OE
                 │
```

Notice what happens when we compare the left and right cells in each row:

| Left rune | Right rune | Relationship                      |
| :-------: | :--------: | --------------------------------- |
| M         | M          | Identical                         |
| AE        | EA         | Same two letters in reverse order |
| EO        | OE         | Same two letters in reverse order |

Every row follows the same rule: the transliteration on the right is the transliteration on the left read backwards. A single-letter transliteration such as M stays unchanged. AE becomes EA, and EO becomes OE. Each of these two-letter transliterations represents **one rune**, not two cells.

This is a reversal symmetry in the rune **transliterations**, rather than a claim that the actual rune glyphs are exact geometric reflections. The middle column lies on the reflection axis and is not constrained by this test.

**This 3 × 3 window is unique in the entire map under that rule.** A 27 × 27 grid contains `(27 − 3 + 1)² = 625` overlapping 3 × 3 windows. Checking all 625 for this same left/right reversal in every row gives exactly one match: rows 12–14, columns 11–13, centered on **J(13,12)**. **No plaintext or dictionary is needed to find it.**

The result also agrees with a separate numerical clue. The red heading contains 13 runes, and the red delimiter contains 13 dots. Euler's totient gives `φ(13) = 12`, suggesting the coordinate `(13,12)`. The difference `13 − 12 = 1` gives the radius of the adjacent node, and `13 + 12 = 25` is the index of its left rune, AE.

Thus the symmetry and the numerical clue both point to the same location. I take the middle horizontal row as the opening source node: **AE – J – EA**. The symmetry test locates the window without arithmetic; selecting its middle row as the key and applying the center transformation are the next steps of my proposed method.

The center J has index 11. Since 11 is prime, `φ(11) = 10`, which is I.

```text
Node:         AE – J – EA     (25, 11, 28)
Derived key:  AE – I – EA     (25, 10, 28)
```

### B. Calculate the phase

| Derived rune | Index | φ(index) | μ(φ(index)) |
| :----------: | ----: | -------: | ----------: |
| AE           | 25    | 20       | 0           |
| I            | 10    | 4        | 0           |
| EA           | 28    | 12       | 0           |

All three totients have a repeated prime factor. The signature is `(0,0,0)` and the phase is 0. **No rotation is needed.**

### C. Find the encrypted block

For this opening, the recorded movement distance is obtained from the original center and the transformed center:

```text
φ(11) + ф(φ(11)) = 10 + 4 = 14
```

Starting from the leftmost node cell `(13,11)`, move 14 columns to the right, reaching `(13,25)`.

```text
Row 13:  ... AE  J  EA ...          L   AE  N
Column:      11 12  13             25  26  27
                                     ↓ continue on next row
Row 14:      TH  P   U   X ...
Column:       1  2   3   4
```

Read the seven consecutive runes beginning at `(13,25)`. This opening crosses the row boundary in the original linear order; later blocks follow straight segments.

### D. Decrypt every rune

| Cell    | Ciphertext | Key     | Calculation       | Output |
| :-----: | ---------- | :-----: | ----------------- | :----: |
| (13,25) | L = 20     | AE = 25 | 20 − 25 + 29 = 24 | **A**  |
| (13,26) | AE = 25    | I = 10  | 25 − 10 = 15      | **S**  |
| (13,27) | N = 9      | EA = 28 | 9 − 28 + 29 = 10  | **I**  |
| (14,1)  | TH = 2     | AE = 25 | 2 − 25 + 29 = 6   | **G**  |
| (14,2)  | P = 13     | I = 10  | 13 − 10 = 3       | **O**  |
| (14,3)  | U = 1      | EA = 28 | 1 − 28 + 29 = 2   | **TH** |
| (14,4)  | X = 14     | AE = 25 | 14 − 25 + 29 = 18 | **E**  |

The result is `A · S · I · G · O · TH · E`, or **AS I GO, THE**. The spaces and comma are added for readability; the seven output runes themselves are obtained directly by subtraction.

[Original opening worksheet](./plaintext-i-found/01-as-i-go-the.md)

## Worked example 2: WEATHER

The first block ends at `(14,4)`, which is also the first cell of the next recorded node. In row 14, columns 4–6 contain `X – OE – X`.

### A. Derive and rotate the key

The original indices are `(14,22,14)`. Transform the center: `φ(22) = 10`, so OE becomes I. The derived key is `X – I – X`.

| Rune  | Index | φ(index) | μ(φ(index)) |
| :---: | ----: | -------: | ----------: |
| X     | 14    | 6        | +1          |
| I     | 10    | 4        | 0           |
| X     | 14    | 6        | +1          |

The signature is `(+1,0,+1)`; the phase is `(1+0+1) mod 3 = 2`.

```text
X I X   original derived key
I X X   after one left rotation
X X I   after two left rotations
```

The aligned key is therefore `(14,14,10)`.

### B. Move to the center of the map

In the original reconstruction the distance for this node is `φ(22) = 10`. Move ten cells right from `(14,4)` to `(14,14)`, **the exact center of the 27 × 27 square.**

```text
Row 14:   X  OE  X  ...         NG  P   EO  O   E
Column:   4   5  6              14 15   16 17  18
          [key node]            [ciphertext block]
          |-------- +10 ------->|
```

### C. Decrypt the five cells

| Column | Ciphertext | Key    | Calculation       | Output |
| -----: | ---------- | :----: | ----------------- | :----: |
| 14     | NG = 21    | X = 14 | 21 − 14 = 7       | **W**  |
| 15     | P = 13     | X = 14 | 13 − 14 + 29 = 28 | **EA** |
| 16     | EO = 12    | I = 10 | 12 − 10 = 2       | **TH** |
| 17     | O = 3      | X = 14 | 3 − 14 + 29 = 18  | **E**  |
| 18     | E = 18     | X = 14 | 18 − 14 = 4       | **R**  |

`W · EA · TH · E · R` becomes **WEATHER**.

There is an additional geometric observation: W, EA and TH, the first three decrypted runes, also appear in the original cells immediately above their respective ciphertext cells. This is not needed to perform the subtraction, but it is one of the relationships I found interesting.

[Original WEATHER worksheet](./plaintext-i-found/02-weather.md)

---

## Why I believe this may be the intended plaintext

Readable English alone is not enough to establish a solution. What makes this particular route interesting to me is the combination of manuscript structure, geometric relationships and exact numerical correspondences.

### The manuscript marks out the square

The original red heading contains 13 runes, arranged in groups of 8 and 5, followed by a red delimiter of 13 dots. An analysis of the comparable red-delimited sections of LP2 found that the span from the page 0 title to the terminal red delimiter on page 2 is **the only one with a perfect-square rune count: 729.**

This gives a manuscript-based reason to examine a 27 × 27 grid. The numbers 13 and φ(13) = 12 also identify the opening node's center at row 13, column 12.

### The decoder recovers the same long route

Four different opening search modes, including a broad search with 87,115 admissible opening states, produce **the same 192 ranked readings at a depth of 39 blocks** under the documented continuation rules. These readings come from two routes, sharing their first 38 blocks and differing at the last block: **DIE** or **WINGING**.

[All 192 readings](./Start-reading-here/liber_primus_192_ranked_readings.md)

### The number 3301 connects to the ending

Starting from the recorded route through **YOU**, additional arithmetic constraints related to 3301 recover `GO | DO | AS | I ASK` without a dictionary filter on those blocks. The prime-value sum of this passage is 464, **exactly the number of primes up to 3301.**

For the final block **I ASK**, two of these constraints reduce 21,342 possible key-and-segment assignments to one.

### The opening key matches the final plaintext sum

The first cell of the opening key is at (13, 11), position 335 in the original rune order. Its reflection across the main diagonal is (11, 13), containing T, whose rune index is 16.

<p align="center">
  <strong>335 × 16 = 5,360</strong>
</p>

The Gematria Primus value of the complete plaintext ending in DIE is also exactly 5,360. Gematria Primus values here are prime weights, not the 0–28 indices used in decryption.

| Ending  | Total prime-value sum |
| :-----: | --------------------: |
| **DIE** | **5,360**             |
| WINGING | 5,350                 |

This correspondence is one reason I favor DIE. It was not used in the decoder's word-frequency ranking.

### Further numerical relationships

- [ODE and the F runes](./New-strongest-findings/02-ode-from-f-runes.md): the three ciphertext F runes visited by the first 38 blocks produce O, D and E when ordered by their original page positions, "ODE".
- [Matches with solved LP1 passages](./New-strongest-findings/03-dual-lp1-boundary-match.md): the first and last seven-word windows of the 22-word opening have matching rune counts and prime-value sums with two solved passages, and their index sums are related by Euler's totient.
- [Block 39 and the prime 167](./New-strongest-findings/05-die-39th-prime-167.md): the 39th prime is 167, a number connected with the archived 2013 puzzle. This applies to both final branches, so it does not distinguish their endings.

И еще настолько много всего. Все отчеты лежат в папках, они проверяемы и удивительны. Я уверен, что найденный мной текст настоящий. Слишком много доказательств указывают на это.

---

## Reproduce the result

The repository includes a C++ decoder, the rune matrix, a dictionary and word-frequency data. You need a C++20 compiler, zlib development headers and `unzip`.

From the repository root:

```bash
unzip liber_primus_decoder_cpp.zip
cd liber_primus_decoder
sh ./decode_cpp matrix.txt --top 1 --trace
```

Expected first line:

```text
#1  score=-117.143145  blocks=39  runes=118
```

The trace shows each source node, selected ciphertext cells, aligned key and resulting plaintext indices. To compare all ranked readings, use `--top 192` instead of `--top 1`.
