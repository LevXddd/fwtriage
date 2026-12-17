# Locating candidate signatures

[carve_embedded](../project.py) searches the entire byte buffer for each [known prefix](detect_filetype.md). After a match, the next search begins one byte later so overlapping occurrences remain visible. Results are sorted by offset.

```python
from project import carve_embedded

assert carve_embedded(b"%PDF\x89PNG%PDF") == [
    (0, "PDF document"),
    (4, "PNG image"),
    (8, "PDF document"),
]
```

The example contains three prefixes and no complete document. The function reports positions only. It neither determines object boundaries nor writes extracted files.
