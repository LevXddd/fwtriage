# Local entropy

[entropy_map](../project.py) divides the input into consecutive 256-byte windows. It returns a dictionary of starting byte offsets and [entropy scores](entropy.md) for windows scoring at least 7 bits per byte.

```python
from project import entropy_map

data = bytes(256) + bytes(range(256)) + bytes(range(128))
assert entropy_map(data) == {256: 8.0, 512: 7.0}
```

The first window contains only zeroes. The second contains every byte value once. The last contains 128 different bytes and meets the threshold exactly.

A final window shorter than 128 bytes cannot reach the threshold. Window boundaries can also split a region of interest. Treat the offsets as starting points for further inspection.
