# Printable strings

[extract_strings](../project.py) scans for consecutive bytes in the printable ASCII range, from 32 to 126 inclusive. Each other byte ends the current run. The final run is checked again at end of file.

```python
from project import extract_strings

assert extract_strings(b"HELLO\x00hi\x02WORLD") == ["HELLO", "WORLD"]
```

The default minimum length is four. Shorter runs are ignored. UTF-16 strings and non-ASCII text may be split or missed. A matching sequence can also occur by chance.

Use `--summary` to keep these strings out of the report.
