# Header detection

[detect_filetype](../project.py) checks each byte prefix at offset zero with `bytes.startswith`. It returns the first matching label or `unknown`.

| Label | Hexadecimal prefix |
| --- | --- |
| ELF executable | `7F 45 4C 46` |
| ZIP archive | `50 4B 03 04` |
| gzip compressed | `1F 8B` |
| PNG image | `89 50 4E 47` |
| PDF document | `25 50 44 46` |
| JPEG image | `FF D8 FF` |

These are screening rules. For instance, the ELF prefix also occurs in shared libraries and object files. Distinguishing those cases requires parsing additional header fields. A match elsewhere in the file appears in the [offset scan](carve_embedded.md).
