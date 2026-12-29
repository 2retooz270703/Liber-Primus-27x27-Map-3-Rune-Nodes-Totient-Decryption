[Map](https://2retooz270703.github.io/Liber-Primus-27x27-Map-3-Rune-Nodes-Totient-Decryption/)

### The phase formula

```python
from sympy import mobius as mu

S = 0

for positions in blocks:
    q = (S // 7) % 4
    b = 1 - q % 2

    p = (b + sum(
        mu(N + 1 - n if q in (1, 2) else n)
        for n in positions
    )) % 3

    S += p
    print(p)
```

<details>
<summary><strong>Variables in the phase formula</strong></summary>

| Symbol      | Meaning                                                                 |
| :---------- | :---------------------------------------------------------------------- |
| `S`         | Running sum of phases, updated after each prediction                    |
| `q`         | Current mode, from 0 to 3                                               |
| `b`         | Offset of 0 or 1                                                        |
| `N`         | Total number of cells                                                   |
| `blocks`    | Lists of ciphertext positions for blocks that have a recorded successor |
| `positions` | Positions in the current ciphertext block, counting from 1              |
| `n`         | One position in that block                                              |
| `mu()`      | Möbius function                                                         |
| `p`         | Predicted phase of the next block (0, 1, or 2)                          |

</details>
