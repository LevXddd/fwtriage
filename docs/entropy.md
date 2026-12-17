# Byte entropy

For each observed byte value, divide its count by the number of bytes to get its empirical probability. The Shannon entropy estimate is

$$H = -\sum_{x} p(x)\log_2 p(x)$$

| Input | Bits per byte |
| --- | ---: |
| `AAAA` | 0 |
| `AABB` | 1 |
| Each byte value exactly once | 8 |

An empty input returns zero by convention. The implementation counts occurrences in one pass and sums over at most 256 distinct values.

The score ignores order. A predictable repeating sequence of values from 0 through 255 can score 8. The [window scan](entropy_map.md) helps locate changes in distribution but cannot explain their cause.
