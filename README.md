**Shame on the Discord community.** They delete posts and behave disrespectfully. To the reasonable people who find this through GitHub search, all my hopes rest with **you.**

📌 I continued searching and found a new plaintext on page 3: “The thing I ask of you is to be free.”

[New repository — Pages 3–7](https://github.com/2retooz270703/Liber-Primus-LP2-Pages-3-7-Geometric-Decryption)

# Read this to understand the idea in just one minute.

The whole point of this cipher is to hide the keys and the plaintext in the same place. It's brilliantly simple. Everyone is looking outside, while the keys have always been inside, right in front of our eyes. It's a two-dimensional map in the form of a matrix. Why has no one even considered why "Cicada" gave us matrices? Why would they bother presenting numbers in the form of a matrix? The matrices are a clue to how the text should be read.
Three-rune nodes are analogous to Vigenère keys. Leftward rotation is used to conceal the encryption method, while alluding to the Left-Hand Path — the path of individualism. Then comes the Sudoku principle: when applied simultaneously, the rules eliminate 99% of the unsuitable cells, leaving the 1% that produces the actual plaintext. It's brilliant. Say there are 10 keys. Apply 0, and you have chaos. Apply 5, and you have nonsense. Apply all 10, and you have plaintext.
Without knowing the keys, it's nonsense multiplied by nonsense, not to mention that they disguised it as ordinary linear text. I'm simply convinced that this isn't linear text but a matrix containing both the keys and the ciphertext cells.
And to allow you to gradually discover these keys, they simply linked the plaintexts numerologically. That way, you gradually recover keys 1, 2, 3, 4, and so on, until you reach 10. The entry point also needs to stand out visually.
This type of encryption is very much in the spirit of GEB, because literally everything is right in front of your eyes: the matrix, the keys, the ciphertext cells, even the rules themselves. You just haven't understood them yet. The mirrored keys and the mirrored four-cycle phase-switching algorithm are supported by the mirror motifs in GEB and the illustrations.

# What I found

My hypothesis is that the first three pages of LP2 are not meant to be decrypted as a continuous line of text. Instead, their runes form a two-dimensional map in which the ciphertext itself contains the keys used to decrypt it.

Pages 0, 1 and 2 contain 262, 266 and 201 runes respectively. Together, they contain exactly:

<p align="center">
  <strong>262 + 266 + 201 = 729 = 27²</strong>
</p>

I arranged these runes into a 27 × 27 square, keeping their original order and excluding the separators (dots) from the grid.

The starting key can be found by looking for symmetry alone: among all 625 adjacent 3 × 3 windows in the map, exactly one has left and right rune transliterations that are reversals of one another in all three rows. Its middle row is **AE – J – EA**, the source of the first key. This is especially interesting because the original illustrations on pages 0–2 also suggest looking for symmetry.

Using this approach, I reconstructed a route of 39 encrypted blocks that produces the following candidate plaintext.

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

Spaces, punctuation and line breaks are editorial. The route produces 118 plaintext runes from 106 distinct ciphertext cells; some cells are visited more than once. It does not read all 729 runes as plaintext.

The red heading on page 0 also has a proposed reading: **SEQUENDI RATIO** — roughly, the method of following. The raw decrypted sequence is **SECUENDI RATIO**, interpreted using the C/K rune as Q.

---

## How the method works, step by step

The main idea is that the map serves two purposes at once: it contains the encrypted message, and it contains the material from which the decryption keys are built. A key is not a password supplied from outside the book. It is a group of three runes taken from the same map.

There are two different problems to solve:

1. **Decrypting a block:** once the three key cells, the ciphertext cells and their reading order are known, the arithmetic gives an exact sequence of runes.
2. **Finding the route:** determine which key and ciphertext cells to use next. This is the harder part. My original reconstruction uses geometric and numerical relationships; the decoder formalizes many of these as constraints on possible continuations.

The following examples use actual cells from the manuscript, not invented ciphertext.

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

For 22, the ten numbers 1, 3, 5, 7, 9, 13, 15, 17, 19 and 21 are coprime to it. Thus `φ(22) = 10`.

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

Instead of selecting a rotation by looking at the English output, the alignment rule calculates a value for each of the three **derived** indices:

```text
signature = ( μ(φ(a)), μ(φ(b)), μ(φ(c)) )
phase     = sum of the three signature values mod 3
```

Here `(a,b,c)` means the key *after* any center transformation. Rotate left by the calculated phase. For instance, a signature `(1,0,1)` gives phase 2, so the first two key elements move to the end (c a b).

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

## Worked example 3: TURNS — changing direction

The previous block ends at `(14,18)`. Immediately to its right is A at `(14,19)`. The previous derived key contains I, whose index is 10 and whose totient is 4.

In the recorded reconstruction, these two distances reveal intersecting horizontal and vertical arrangements:

```text
                           H (4,23)
                           |
                           | 10 rows
                           |
A (14,19) --- 4 cells --- NG (14,23) --- 4 cells --- A (14,27)
                           |
                           | 10 rows
                           |
                           C (24,23)
```

The horizontal arrangement is mirrored: A – NG – A. The vertical node through its center is H – NG – C. For this node the center is kept unchanged.

The key indices are `(8,21,5)`. Their totients are `(4,12,4)`, all of which give Möbius value 0. The phase is 0, so the aligned key is H – NG – C.

The ciphertext starts at the left A `(14,19)`, not at the node center. Read vertically **upward** through column 19:

| Cell    | Ciphertext index | Key index | Output index | Rune  |
| :-----: | ---------------: | --------: | -----------: | :---: |
| (14,19) | 24               | 8         | 16           | **T** |
| (13,19) | 22               | 21        | 1            | **U** |
| (12,19) | 9                | 5         | 4            | **R** |
| (11,19) | 17               | 8         | 9            | **N** |
| (10,19) | 7                | 21        | 15           | **S** |

The result is **TURNS**. Together, the first three blocks read **AS I GO, THE WEATHER TURNS**.

This example illustrates why the map matters: the next key can be vertical, its cells can be far apart, and the ciphertext can run in a different direction from the previous block.

[Original TURNS worksheet](./plaintext-i-found/03-turns.md)

---

## How the route is reconstructed

The examples above explain the original geometric reconstruction. The general search does not simply repeat those three movement formulas for every word. Instead, it uses the previous block to constrain the next node and the next ciphertext segment. **A route is a sequence of these linked states, not one continuous line through the grid.**

### 1. Predict the next key's signature

The decoder tracks the current key's outer signature value `a` (0 or 1) and the accumulated sum `S` of key phases. It starts the recorded opening with `a = 0, S = 0`.

For the opening's seven ciphertext cells, the original positions are 349–355. In the first mode (`S` from 0 to 6), the next phase is calculated as one plus the sum of their Möbius values, modulo 3:

| Position    | 349   | 350   | 351   | 352   | 353   | 354   | 355   |
| ----------- | ----: | ----: | ----: | ----: | ----: | ----: | ----: |
| μ(position) | −1    | 0     | 0     | 0     | −1    | −1    | +1    |

The sum is −2. Therefore:

```text
next phase = (1 − 2) mod 3 = 2
```

The rule then selects the leftmost ciphertext cell (smallest column, bottommost row if tied). For this opening it is `(14,1)`. After rotating the square 90° clockwise, its new position is 14. Since `μ(14) = +1`, the next outer value is `(0 + 1) mod 2 = 1`.

A phase of 2 and outer value of 1 require the next signature to be `(+1,0,+1)`. That is precisely the signature of X – I – X, the WEATHER key. A candidate with signature `(0,0,0)`, for instance, would be rejected at this step, even if it produced a readable word.

The phase sum then becomes 2. As S increases, the calculation switches between direct and 180°-reflected cell positions, in a repeating four-mode cycle:

| S mod 28 | Positions used | Offset before mod 3 |
| :------: | :------------: | ------------------: |
| 0–6      | Original       | 1                   |
| 7–13     | Reflected      | 0                   |
| 14–20    | Reflected      | 1                   |
| 21–27    | Original       | 0                   |

The proposed rule also rejects a phase jump that skips a multiple of seven: 6 → 8 is not allowed, while 6 → 7 is.

[Signature prediction](./Start-reading-here/01-next-key-signature.md) · [Phase modes](./Start-reading-here/11-seven-thresholds-and-cyclic-phase-modes.md)

### 2. Predict which direction to read next

To use geometry in arithmetic, I calculate the cell position after rotating the whole map. For a cell `(r,c)`:

| Rotation       | New position                 |
| :------------: | ---------------------------- |
| 0°             | `n0 = 27 × (r − 1) + c`      |
| 90° clockwise  | `n1 = 27 × (c − 1) + 28 − r` |
| 180°           | `n2 = 730 − n0`              |
| 270° clockwise | `n3 = 730 − n1`              |

These transformations do not change the rune values. They give different numerical addresses of the same physical cell.

For the current ciphertext, let B be its first cell, E its last cell, M the original key center, and h the original center rune's index. The next reading axis is predicted by:

```text
A = n2(B) + n0(M)
G = gcd(n1(E), n2(E))
q = μ(A) + μ(G)
```

The greatest common divisor (`gcd`) is the largest integer dividing both numbers. A score of zero predicts horizontal reading; a positive score predicts vertical reading; a negative score predicts diagonal reading.

For WEATHER, B = `(14,14)`, E = `(14,18)` and M = `(14,5)`:

```text
A = 365 + 356 = 721 = 7 × 103
G = gcd(473, 361) = 1
q = μ(721) + μ(1) = 1 + 1 = 2
```

The score is positive: **the next block must be vertical.** To distinguish up from down, the boundary rule uses the original center OE (h = 22):

```text
τ = ( μ(n3(E)) + φ(h) ) mod 2
  = ( μ(257) + φ(22) ) mod 2
  = ( −1 + 10 ) mod 2
  = 1
```

For a vertical segment, 1 means read the bottommost cell first, i.e. **upward**. This agrees with TURNS, which runs from `(14,19)` to `(10,19)`.

[Axis and direction rule](./Start-reading-here/03-predicting-axis-and-reading-direction.md)

### 3. Predict more properties and eliminate candidates

Knowing the signature and direction is not enough to determine a unique word. The remaining reports add filters on the geometry and arithmetic of the next candidate. For example, Report 04 predicts the row and column parity (even or odd) of the next node center using the current start, end and original node center.

From WEATHER, those equations give:

```text
next center column parity = (1 + 14 + 14 + 14) mod 2 = 1 (odd)
next center row parity    = (1 + 14 + 14 + 14 + μ(365)) mod 2 = 0 (even)
```

The TURNS key center `(14,23)` satisfies both predictions. A center at `(15,23)` or `(14,24)` would fail.

Other constraints examine the node axis, radius, mirrors, relative distances, endpoint locations, greatest common divisors, residues modulo seven and relationships between the current block and the next one. These are documented separately so each can be checked independently. See [Reports 00–27](./Start-reading-here/) for their exact definitions.

### 4. Search the remaining possibilities

The process can be understood as a tree of possible routes. At each step:

```text
Current block and phase history
              |
              v
Predict properties of the next key and ciphertext
              |
              v
Enumerate eligible three-rune nodes and straight segments
              |
              v
Reject candidates that violate the numerical/geometric rules
              |
              v
Derive and align each surviving key, then decrypt the segment
              |
              v
Keep complete dictionary words and continue each surviving route
```

**Every continuation block must contain at least two runes.** Each independently decrypted block must consist entirely of complete English words; words cannot be completed by borrowing runes from the next block. `I MAY` is a valid four-rune block, but a separate one-rune `I` is not allowed.

**The dictionary is an explicit part of the search, not proof of the cipher.** If two candidates pass the filters and both form words, the search can retain both and test their later continuations. For example, after WEATHER the local pool in Report 27 has nine readings, including TURNS and ALL. The later route constraints are important precisely because an individual step may be ambiguous.

The 39-block result is therefore not obtained by a universally deterministic instruction such as “always move by the totient.” It is the output of a constraint-based reconstruction and search. The arithmetic determines the output for any fixed assignment; the filters and dictionary determine which assignments survive. See [Report 27](./Start-reading-here/27-key-alignment-from-node-geometry.md) for the remaining alternatives and the two terminal branches.

## A minimal decryption example in Python

The code below demonstrates the block arithmetic using only Python's standard library. The input is the source node and the already selected ciphertext indices. It does **not** locate the node or search the route; those tasks are handled by the full C++ decoder.

```python
from math import gcd

ALPHABET = "F U TH O R C G W H N I J EO P X S T B E M L NG OE D A AE Y IA EA".split()


def phi(n):
    return sum(gcd(i, n) == 1 for i in range(1, n + 1))


def mu(n):
    result = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            result = -result
            if n % p == 0:
                return 0
        p += 1
    return -result if n > 1 else result


def decrypt_block(node, ciphertext, transform_center=True):
    key = list(node)
    if len(key) != 3 or any(not 1 <= k <= 28 for k in key):
        raise ValueError("Expected three positive rune indices (1–28)")
    if transform_center:
        key[1] = phi(key[1])
    phase = sum(mu(phi(k)) for k in key) % 3
    key = key[phase:] + key[:phase]
    return [ALPHABET[(c - key[i % 3]) % 29]
            for i, c in enumerate(ciphertext)]


print(decrypt_block([25, 11, 28], [20, 25, 9, 2, 13, 1, 14]))
# ['A', 'S', 'I', 'G', 'O', 'TH', 'E']

print(decrypt_block([14, 22, 14], [21, 13, 12, 3, 18]))
# ['W', 'EA', 'TH', 'E', 'R']

print(decrypt_block([8, 21, 5], [24, 22, 9, 17, 7], False))
# ['T', 'U', 'R', 'N', 'S']
```

Anyone can use these inputs to check the first three blocks. The [block-by-block worksheets](./plaintext-i-found/) provide the same information for the entire recorded reading.

---

## Why I believe this may be the intended plaintext

Readable English alone is not enough to establish a solution. What makes this particular route interesting to me is the combination of manuscript structure, geometric relationships and exact numerical correspondences.

### The manuscript marks out the square

The original red heading contains 13 runes, arranged in groups of 8 and 5, followed by a red delimiter of 13 dots. An analysis of the comparable red-delimited sections of LP2 found that the span from the page 0 title to the terminal red delimiter on page 2 is **the only one with a perfect-square rune count: 729.**

This gives a manuscript-based reason to examine a 27 × 27 grid. The numbers 13 and φ(13) = 12 also identify the opening node's center at row 13, column 12.

[Read the manuscript and heading analysis](./New-strongest-findings/04-red-heading.md).


### The decoder recovers the same long route

Four different opening search modes, including a broad search with 87,115 admissible opening states, produce **the same 192 ranked readings at a depth of 39 blocks** under the documented continuation rules. These readings come from two routes, sharing their first 38 blocks and differing at the last block: **DIE** or **WINGING**. The other variations are spellings or word divisions.

[All 192 readings](./Start-reading-here/liber_primus_192_ranked_readings.md) · [Both terminal branches](./Start-reading-here/27-key-alignment-from-node-geometry.md).

### The number 3301 connects to the ending

Starting from the recorded route through **YOU**, additional arithmetic constraints related to 3301 recover `GO | DO | AS | I ASK` without a dictionary filter on those blocks. The prime-value sum of this passage is 464, **exactly the number of primes up to 3301.**

For the final block **I ASK**, two of these constraints reduce 21,342 possible key-and-segment assignments to one.

[Read the 3301 calculations](./New-strongest-findings/01-3301-constraints.md).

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

[Read the full calculation](./New-strongest-findings/06-opening-key-and-final-gp-sum.md).

### Further numerical relationships

- [ODE and the F runes](./New-strongest-findings/02-ode-from-f-runes.md): the three ciphertext F runes visited by the first 38 blocks produce O, D and E when ordered by their original page positions, "ODE".
- [Matches with solved LP1 passages](./New-strongest-findings/03-dual-lp1-boundary-match.md): the first and last seven-word windows of the 22-word opening have matching rune counts and prime-value sums with two solved passages, and their index sums are related by Euler's totient.
- [Block 39 and the prime 167](./New-strongest-findings/05-die-39th-prime-167.md): the 39th prime is 167, a number connected with the archived 2013 puzzle. This applies to both final branches, so it does not distinguish their endings.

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

## Research status

**This is a reproducible candidate decryption, not a confirmed solution.** The arithmetic can be checked directly, but some constraints were developed retrospectively from the recorded route, and several numerical correspondences were found after the plaintext. The search also depends on a dictionary and its ranking uses word frequencies rather than grammar or meaning.

The main unresolved question is whether the same rules can predict a new route without fitting the rules to its plaintext. Independent tests on other passages, shuffled matrices and alternative layouts would help distinguish an intentional cipher structure from coincidental patterns. The role of the internal dot separators also remains open.

## Repository contents

| Resource                                         | Purpose                                                         |
| ------------------------------------------------ | --------------------------------------------------------------- |
| [Interactive map](./0-2-live-map.html)           | Explore the 729 runes, source nodes and reading route.          |
| [Plaintext worksheets](./plaintext-i-found/)     | Follow the arithmetic for every block, from the opening to DIE. |
| [Method reports](./Start-reading-here/)          | Understand the decryption and its continuation constraints.     |
| [Additional findings](./New-strongest-findings/) | Examine numerical relationships and further tests.              |
| [C++ decoder](./liber_primus_decoder_cpp.zip)    | Run the search and inspect alternative readings.                |

---

At this point, it seems to me that all this plaintext is there simply to help us discover the actual algorithm, serving as a kind of tutorial for beginners. This makes a lot of sense, given the numerous connections and recognizable plaintext. In other words, I wouldn’t have been able to discover onion links or other specific information this way. But once the algorithm is fully understood, the later pages could contain unusual and highly specific information.

From what I’ve seen, they really could have encrypted something important in the later pages, because this is an absolutely brilliant method of encryption, far beyond the reach of the average person. The beginning seems to serve as a tutorial for the algorithm through totient self-reference (numerous references between different parts through the same totient values).

Whatever they hid in the later pages clearly wasn’t meant to be decrypted in 2014. Going to such lengths just to hide a few lines of philosophy makes no sense, and certainly not for the sake of fame. It feels more like a time capsule for the future, a message to future generations with different technologies.

A kind of message to the gods.

And certainly not just to convey the obvious philosophy of freedom and liberation from dogma, which is already apparent to intellectually advanced people.

So I’m very curious to find out whether my assumption is correct.

---

Research and map reconstruction by [2retooz270703](https://github.com/2retooz270703).
