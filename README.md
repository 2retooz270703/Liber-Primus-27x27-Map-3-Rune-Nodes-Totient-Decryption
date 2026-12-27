# ~

1666 — my last number, my last appearance here.

I am certain of the truth behind this project, but many people doubted me. They doubted that I was right.

One day, someone will come along who will recognize my idea and be able to use it to find the true solution. 

If, after 12 years, I came along and proposed this idea, then someone else will come along too.

I am certain that none of my findings are mere coincidences. One day, the truth will come to light.

I know that my findings are not nonsense. Even if I presented them the wrong way, I still know that they were never nonsense.


# Liber Primus · The 27 × 27 Map

The illustrations that open the second part of *Liber Primus* (LP2) made me wonder whether their symmetry extended to the text. Pages 0–2 contain **729 runes**, enough to fill a **27 × 27 square** exactly.

I laid out the runes in reading order and examined all 625 overlapping 3 × 3 windows. In just one window, the letters on the left mirror those on the right in every row. **M** faces **M**, **AE** faces **EA**, and **EO** faces **OE**.

I took the middle row, **AE · J · EA**, as the source of the first key. My proposed reading spans **39 blocks and 118 runes**, with the same map supplying both the ciphertext and the keys.

[Open the map](https://2retooz270703.github.io/Liber-Primus-27x27-Map-3-Rune-Nodes-Totient-Decryption/) · [Method](#how-the-map-works) · [First two blocks](#the-first-two-blocks) · [Evidence](#why-i-favor-this-reading) · [Run the decoder](#run-the-decoder)

## Proposed reading

> As I go, the weather turns cold.<br>
> I may cry now.
>
> The idea of the end is death.<br>
> See you soon, then.
>
> The key is to go to the east of the map.
>
> Life may be the death of you.<br>
> Go, do as I ask.
>
> Die.

I found two routes that agree through block 38. For the last word, I favor [DIE over WINGING](#why-i-favor-die). I added the spaces, punctuation, and line breaks for readability.

<details>
<summary><strong>How I interpret the passage</strong></summary>

I imagine the speaker walking on, close to tears, as the air grows colder.

For me, “death” in the second stanza has a spiritual meaning. To me, the belief that everything must end is itself a dead end, a kind of spiritual disfigurement. That’s why I hear “See you soon, then” as a promise that we really will meet again.

I also hear a pun in “The key is to go to the east of the map.” The words *key* and *map* may point back to the key that yields `MAPLIFE`, its position on the map, and its Gematria Primus value.

I take “Life may be the death of you” quite literally. Life itself can kill us, as can the living things around us. The speaker asks us to do one thing and waits until the last word to say what it is.

</details>

## How the map works

For each block, I have to answer two questions. Which three cells supply the key? Which cells hold the text it unlocks? I call the sequence of these choices a **route**. The same cell can supply ciphertext in one block and part of a key in another.

Once I know the cells and the key, the Vigenère subtraction is straightforward. The hard part is choosing the route. I use the geometry of the map, Euler’s totient function, and Gematria Primus sums to guide those choices.

The early paths are simple, and the first key patterns are symmetrical. As the paths grow more complex, the symmetry disappears. I suspect the opening was designed to teach the reader how the map works.

### 1. From three pages to a square

I copied pages 0, 1, and 2 in reading order, keeping every rune in the red heading and the body of the text. I left out the dots and other separators. The rune counts for the three pages add up to a perfect square.

**262 + 266 + 201 = 729 = 27²**

I filled the square from left to right, 27 runes to a row. The numbers below give each cell’s position in the original sequence.

| Row  | Column 1 | Column 2 | Column 3 | …   | Column 27 |
| ---: | -------: | -------: | -------: | :-: | --------: |
| 1    | 1        | 2        | 3        | …   | 27        |
| 2    | 28       | 29       | 30       | …   | 54        |
| 14   | 352      | 353      | 354      | …   | 378       |
| 27   | 703      | 704      | 705      | …   | 729       |

I write coordinates as **(row, column)**, counting from 1. Cell `(13, 12)` is position 336. The center of the square, `(14, 14)`, is position 365.

The square preserves the original reading order while making it possible to compare distances, trace paths, and look for reflections and rotations through 90°, 180°, or 270°.

### 2. Positions, indices, and prime values

The way a single cell carries meaning on three levels reminds me of *Gödel, Escher, Bach*.

| Quantity                       | What it tells me                                    | Where I use it                 |
| ------------------------------ | --------------------------------------------------- | ------------------------------ |
| **Position**                   | Where the cell falls in the sequence, from 1 to 729 | Locating cells on the map      |
| **Rune index**                 | The rune’s number in the alphabet, from 0 to 28     | Vigenère subtraction           |
| **Gematria Primus (GP) value** | The prime number assigned to the rune               | Comparing sums across passages |

For example, the rune **I** has index **10** and GP value **31** wherever it appears. Only its position changes.

A single rune can stand for several letters. **WEATHER** occupies five cells, one each for `W · EA · TH · E · R`.

<details>
<summary><strong>Rune reference · The 29 runes in the order published in 2013</strong></summary>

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

</details>

### 3. Euler’s totient and the Möbius function

I use **Euler’s totient function** `φ(n)` to transform the center of some keys and to check relationships between sums. The **Möbius function** `μ(n)` supplies the values I use to align a key with its block.

### 4. Three-rune nodes

A **node** consists of three equally spaced cells on a straight line. The line can run horizontally, vertically, or diagonally. The cells needn’t be adjacent, as long as the outer two lie the same distance from the center.

For a node with rune indices `(a, b, c)`, I use one of two forms of the key.

| Form                        | Key indices    |
| --------------------------- | -------------- |
| Original                    | `(a, b, c)`    |
| With the center transformed | `(a, φ(b), c)` |

The outer indices stay the same. The ciphertext for this key can lie elsewhere on the map.

### 5. Key alignment

The **phase** tells me how far to rotate the key to the left. I calculate it before reading the English output. Here `a`, `b`, and `c` are the three indices of the key after any center transformation.

```text
signature = ( μ(φ(a)), μ(φ(b)), μ(φ(c)) )
phase     = sum of the three signature values mod 3
```

| Phase | Left rotation | Key order |
| ----: | ------------- | :-------: |
| 0     | None          | `a b c`   |
| 1     | One place     | `b c a`   |
| 2     | Two places    | `c a b`   |

For example, the signature `(1, 0, 1)` gives phase 2, so the key order is `c a b`.

### 6. Reading a block

For each cell, I subtract the aligned key index `K` from the ciphertext index `C` to obtain the plaintext index `P`.

```text
P = (C − K) mod 29
```

A negative result wraps around. For example, `13 − 14 = −1`. Adding 29 gives 28, the index of **EA**.

The key repeats within a block. **Each new block begins with the first element of its own aligned key.** A five-rune block uses key elements `1, 2, 3, 1, 2`. A two-rune block uses just `1, 2`.

## The first two blocks

At `(14, 4)`, the last ciphertext cell of the first block doubles as the first cell of the next key node.

### Block 1 · AS I GO, THE

#### The mirror pattern

In the window that caught my attention, the axis of symmetry runs down column 12.

| Row    | Column 11 | Column 12 | Column 13 |
| -----: | :-------: | :-------: | :-------: |
| 12     | M         | H         | M         |
| **13** | **AE**    | **J**     | **EA**    |
| 14     | EO        | AE        | OE        |

The symmetry lies in the **transliterations**. In each row, the letters in column 13 appear in the reverse order of those in column 11. The single letter **M** stays the same, **AE** becomes **EA**, and **EO** becomes **OE**. Each entry occupies one cell.

The test ignores the shapes of the runes and the contents of the middle column. I checked all `(27 − 3 + 1)² = 625` windows without using a dictionary or assuming any plaintext. Only the window centered on **J** at `(13, 12)` matched.

The manuscript offers a separate clue to the same location. The red heading contains 13 runes, and the red divider has 13 dots. Since `φ(13) = 12`, the pair suggests `(13, 12)`. The difference `13 − 12 = 1` gives the distance from the center to either neighbor. The sum `13 + 12 = 25` is the index of the left rune, **AE**.

The mirror test identifies the window. I then chose its middle row as the opening node and applied the totient to the center. **J** has index 11. Since 11 is prime, `φ(11) = 10`, the index of **I**.

| Stage       | Runes       | Indices        |
| ----------- | :---------: | :------------: |
| Source node | AE · J · EA | `(25, 11, 28)` |
| Derived key | AE · I · EA | `(25, 10, 28)` |

#### Phase 0 keeps the key in place

| Derived rune | Index | φ(index) | μ(φ(index)) |
| :----------: | ----: | -------: | ----------: |
| AE           | 25    | 20       | 0           |
| I            | 10    | 4        | 0           |
| EA           | 28    | 12       | 0           |

Each totient has a repeated prime factor, so the signature is `(0, 0, 0)`. **Phase 0** leaves the key in its original order, **AE · I · EA**.

#### The seven ciphertext cells

For the opening block, I used the original and transformed center indices to calculate the distance to the first ciphertext cell.

```text
φ(11) + φ(φ(11)) = 10 + 4 = 14
```

Moving 14 columns to the right from the leftmost node cell, `(13, 11)`, brings me to `(13, 25)`. I read seven consecutive cells in the original page order. The first three take me to the end of row 13, and the remaining four begin row 14. Later blocks follow straight lines.

| Cell     | Ciphertext | Key      | Calculation       | Output |
| :------: | ---------- | :------: | ----------------- | :----: |
| (13, 25) | L = 20     | AE = 25  | 20 − 25 + 29 = 24 | **A**  |
| (13, 26) | AE = 25    | I = 10   | 25 − 10 = 15      | **S**  |
| (13, 27) | N = 9      | EA = 28  | 9 − 28 + 29 = 10  | **I**  |
| (14, 1)  | TH = 2     | AE = 25  | 2 − 25 + 29 = 6   | **G**  |
| (14, 2)  | P = 13     | I = 10   | 13 − 10 = 3       | **O**  |
| (14, 3)  | U = 1      | EA = 28  | 1 − 28 + 29 = 2   | **TH** |
| (14, 4)  | X = 14     | AE = 25  | 14 − 25 + 29 = 18 | **E**  |

The seven output runes are `A · S · I · G · O · TH · E`. With spaces and a comma, I read them as **AS I GO, THE**.

[View the opening worksheet](./plaintext-i-found/01-as-i-go-the.md)

### Block 2 · WEATHER

At `(14, 4)`, the **X** that gave me the final **E** of the first block now opens the next node. Columns 4–6 of row 14 read **X · OE · X**.

#### Phase 2 rotates the key

The node has indices `(14, 22, 14)`. Transforming the center gives `φ(22) = 10`, so **OE** becomes **I**.

| Rune  | Index | φ(index) | μ(φ(index)) |
| :---: | ----: | -------: | ----------: |
| X     | 14    | 6        | +1          |
| I     | 10    | 4        | 0           |
| X     | 14    | 6        | +1          |

The signature `(+1, 0, +1)` gives **phase 2** because `(1 + 0 + 1) mod 3 = 2`.

| Rotation        | Key order     |
| --------------- | :-----------: |
| Derived key     | X · I · X     |
| One place left  | I · X · X     |
| Two places left | **X · X · I** |

The aligned key has indices `(14, 14, 10)`.

#### The five ciphertext cells

For this block, I used `φ(22) = 10` as the distance. Moving ten cells to the right from `(14, 4)` brings me to `(14, 14)`, **the exact center of the map**. I read across row 14 from column 14 through column 18.

| Column | Ciphertext | Key    | Calculation       | Output |
| -----: | ---------- | :----: | ----------------- | :----: |
| 14     | NG = 21    | X = 14 | 21 − 14 = 7       | **W**  |
| 15     | P = 13     | X = 14 | 13 − 14 + 29 = 28 | **EA** |
| 16     | EO = 12    | I = 10 | 12 − 10 = 2       | **TH** |
| 17     | O = 3      | X = 14 | 3 − 14 + 29 = 18  | **E**  |
| 18     | E = 18     | X = 14 | 18 − 14 = 4       | **R**  |

The five runes `W · EA · TH · E · R` spell **WEATHER**.

Looking one row up, I noticed **W · EA · TH** directly above the first three ciphertext cells, in the same order. The calculation uses only the key and the ciphertext in row 14.

[View the WEATHER worksheet](./plaintext-i-found/02-weather.md)

## Why I favor this reading

Readable English alone would leave me unconvinced. I believe this is the intended reading because several details fit together, from the red dividers in the manuscript to a numerical link between the first key and the last word.

### The manuscript marks out a square

The red heading on page 0 has eight runes in the first group and five in the second, followed by a divider of 13 red dots. Of the sections of LP2 bounded by similar red dividers, only one has a rune count that is a perfect square. It runs from that heading to the final red divider on page 2 and contains exactly 729 runes.

### Four searches return the same readings

I tried four ways of searching for the opening, including one that considered **87,115** possible starting states. With the same rules for extending each route, all four searches returned the same **192 ranked readings** after 39 blocks.

Those 192 readings follow just two routes, which coincide for 38 blocks and diverge on the last word.

[Compare all 192 ranked readings](./Start-reading-here/liber_primus_192_ranked_readings.md)

### The link to 3301

I kept the route fixed through the word **YOU** and applied additional numerical constraints tied to 3301. They yielded `GO | DO | AS | I ASK` without a dictionary filter for those blocks. For **I ASK** alone, two of the constraints narrowed 21,342 possible pairings of a key and a ciphertext segment to one.

The GP values of the runes in “Go, do as I ask” add up to **464**, exactly the number of primes up to 3301.

### Why I favor DIE

The first cell of the opening node is `(13, 11)`, position **335** in the original sequence. Reflect it across the main diagonal and it lands at `(11, 13)`. That cell holds **T**, whose rune index is **16**.

The product of the original position and the reflected rune’s index is **335 × 16 = 5,360**. That is also the sum of the GP values of the entire reading ending in **DIE**.

| Ending  | Total GP value        |
| :-----: | --------------------: |
| **DIE** | **5,360**             |
| WINGING | 5,350                 |

This match is one reason I prefer **DIE**. The decoder ranked the readings by word frequency without using this relationship.

### Further observations

- [The three F runes](./New-strongest-findings/02-ode-from-f-runes.md) in the first 38 blocks yield **O**, **D**, and **E**. When I order them by the original positions of the ciphertext runes, they spell **ODE**.
- [Two parallels with LP1](./New-strongest-findings/03-dual-lp1-boundary-match.md) appear in the opening 22 words. The first seven words match one solved LP1 passage in rune count and GP sum. The last seven match another. Euler’s totient also relates the corresponding index sums.
- [Block 39 and the prime 167](./New-strongest-findings/05-die-39th-prime-167.md) connect the route to the archived 2013 puzzle. The 39th prime is **167**. Both routes reach block 39, so this observation leaves the choice of ending open.

## Run the decoder

The repository includes the C++ decoder, the rune matrix, a dictionary, and word-frequency data. You’ll need a **C++20 compiler**, the **zlib development headers**, and **`unzip`**.

**From the repository root**

```bash
unzip liber_primus_decoder_cpp.zip
cd liber_primus_decoder
sh ./decode_cpp matrix.txt --top 1 --trace
```

**Expected first line**

```text
#1  score=-117.143145  blocks=39  runes=118
```

The trace lists the source node, selected ciphertext cells, aligned key, and plaintext indices for each block. To compare all ranked readings, replace `--top 1` with `--top 192`.
