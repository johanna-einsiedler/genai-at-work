"""Pure-stdlib tabular file readers (CSV/TSV, XLSX, and Stata .dta 114/117/118).

Zero external dependencies so the crosswalk pipeline runs reliably anywhere.
"""
from __future__ import annotations

import csv
import re
import struct
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple


def read_csv_rows(path: Path, delimiter: str = ",") -> List[Dict[str, str]]:
    """Read a UTF-8 (with optional BOM) or cp1252 delimited file into a list of dicts."""
    for enc in ("utf-8-sig", "cp1252", "latin1"):
        try:
            with open(path, newline="", encoding=enc) as fh:
                return list(csv.DictReader(fh, delimiter=delimiter))
        except UnicodeDecodeError:
            continue
    raise UnicodeDecodeError("utf-8", b"", 0, 1, f"Could not decode {path}")


def _col_ref_to_idx(ref: str) -> int:
    """Convert an Excel cell reference like 'AB12' to a 0-based column index."""
    letters = re.match(r"([A-Z]+)", ref)
    if not letters:
        return 0
    idx = 0
    for ch in letters.group(1):
        idx = idx * 26 + (ord(ch) - ord("A") + 1)
    return idx - 1


def read_xlsx_rows(path: Path, sheet: str = "xl/worksheets/sheet1.xml") -> List[Dict[str, str]]:
    """Read an .xlsx worksheet into a list of dicts keyed by the header row."""
    ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path) as zf:
        strings: List[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root.findall("s:si", ns):
                strings.append("".join(t.text or "" for t in si.findall(".//s:t", ns)))
        sheet_xml = ET.fromstring(zf.read(sheet))

    raw_rows: List[List[str]] = []
    for row_el in sheet_xml.findall(".//s:sheetData/s:row", ns):
        cells: Dict[int, str] = {}
        for c in row_el.findall("s:c", ns):
            col_i = _col_ref_to_idx(c.attrib.get("r", "A1"))
            t = c.attrib.get("t")
            v = c.find("s:v", ns)
            if v is None or v.text is None:
                # Check inlineStr
                isel = c.find("s:is", ns)
                if isel is not None:
                    cells[col_i] = "".join(x.text or "" for x in isel.findall(".//s:t", ns))
                else:
                    cells[col_i] = ""
            elif t == "s":
                cells[col_i] = strings[int(v.text)]
            else:
                cells[col_i] = v.text
        if cells:
            width = max(cells.keys()) + 1
            raw_rows.append([cells.get(i, "") for i in range(width)])

    if not raw_rows:
        return []
    header = [h.strip() for h in raw_rows[0]]
    out: List[Dict[str, str]] = []
    for r in raw_rows[1:]:
        padded = r + [""] * max(0, len(header) - len(r))
        out.append({header[i]: padded[i] for i in range(len(header)) if header[i]})
    return out


# ── Stata .dta reader (supports release 114 and XML-tagged 117/118) ──────────

_STATA_114_MISSING = {
    "b": 100,        # byte >= 101 is missing
    "h": 32740,      # int >= 32741
    "i": 2147483620, # long >= 2147483621
    "f": 1.7014118346046923e+38 / 2.0,  # float >= 2**127 (~1.7e38)
    "d": 8.988465674311579e+307,        # double >= 2**1023 (~8.988e307)
}


def _read_dta_114(data: bytes, columns: Optional[Sequence[str]] = None) -> List[Dict[str, object]]:
    """Parse Stata release 114 binary .dta file."""
    endian = "<" if data[1] == 2 else ">"
    nvars = struct.unpack_from(endian + "H", data, 4)[0]
    nobs = struct.unpack_from(endian + "I", data, 6)[0]
    # Header is 109 bytes: 4 + 2 + 4 + 81 (data_label) + 18 (timestamp)
    pos = 109

    typlist = list(data[pos:pos + nvars])
    pos += nvars

    varnames: List[str] = []
    for _ in range(nvars):
        raw = data[pos:pos + 33]
        varnames.append(raw.split(b"\x00", 1)[0].decode("latin1"))
        pos += 33

    # srtlist: (nvars + 1) * 2 bytes
    pos += (nvars + 1) * 2
    # fmtlist: nvars * 49 bytes
    pos += nvars * 49
    # lbllist: nvars * 33 bytes
    pos += nvars * 33
    # variable labels: nvars * 81 bytes
    pos += nvars * 81

    # Expansion fields: repeat (1-byte data_type, 4-byte length, payload) until (0, 0)
    while True:
        dt = data[pos]
        ln = struct.unpack_from(endian + "I", data, pos + 1)[0]
        pos += 5 + ln
        if dt == 0 and ln == 0:
            break

    # Build row struct descriptor
    # Stata 114 types: 1..244 = strL, 251 = byte, 252 = int, 253 = long, 254 = float, 255 = double
    type_map = {251: "b", 252: "h", 253: "i", 254: "f", 255: "d"}
    fmts: List[Tuple[str, str]] = []
    struct_parts = [endian]
    for t in typlist:
        if 1 <= t <= 244:
            struct_parts.append(f"{t}s")
            fmts.append(("s", f"{t}s"))
        else:
            code = type_map[t]
            struct_parts.append(code)
            fmts.append((code, code))

    row_struct = struct.Struct("".join(struct_parts))
    keep_idx = (
        [i for i, name in enumerate(varnames) if name in columns]
        if columns is not None
        else list(range(nvars))
    )
    keep_names = [varnames[i] for i in keep_idx]

    rows: List[Dict[str, object]] = []
    step = row_struct.size
    for _ in range(nobs):
        vals = row_struct.unpack_from(data, pos)
        pos += step
        rec: Dict[str, object] = {}
        for idx, name in zip(keep_idx, keep_names):
            kind = fmts[idx][0]
            v = vals[idx]
            if kind == "s":
                rec[name] = v.split(b"\x00", 1)[0].decode("utf-8", errors="replace").strip()
            else:
                if v > _STATA_114_MISSING[kind]:
                    rec[name] = None
                else:
                    rec[name] = v
        rows.append(rec)
    return rows


def _extract_tag(data: bytes, tag: str) -> bytes:
    start_tag = f"<{tag}>".encode("ascii")
    end_tag = f"</{tag}>".encode("ascii")
    i = data.index(start_tag) + len(start_tag)
    j = data.index(end_tag, i)
    return data[i:j]


def _read_dta_118(data: bytes, columns: Optional[Sequence[str]] = None) -> List[Dict[str, object]]:
    """Parse Stata release 117/118 XML-tagged binary .dta file."""
    header = _extract_tag(data, "header")
    release = int(_extract_tag(header, "release").decode("ascii"))
    byteorder = _extract_tag(header, "byteorder").decode("ascii")
    endian = "<" if byteorder == "LSF" else ">"
    nvars = struct.unpack(endian + "H", _extract_tag(header, "K"))[0]
    n_bytes = _extract_tag(header, "N")
    nobs = struct.unpack(endian + ("Q" if len(n_bytes) == 8 else "I"), n_bytes)[0]

    vtypes_raw = _extract_tag(data, "variable_types")
    vtypes = list(struct.unpack(endian + f"{nvars}H", vtypes_raw))

    vnames_raw = _extract_tag(data, "varnames")
    name_width = 129 if release >= 118 else 33
    varnames = [
        vnames_raw[i * name_width:(i + 1) * name_width].split(b"\x00", 1)[0].decode("utf-8", errors="replace")
        for i in range(nvars)
    ]

    # Stata 117/118 types: 1..2045 = str#, 32768 = strL, 65526 = double, 65527 = float, 65528 = long, 65529 = int, 65530 = byte
    type_map = {65530: "b", 65529: "h", 65528: "i", 65527: "f", 65526: "d"}
    fmts: List[str] = []
    struct_parts = [endian]
    for t in vtypes:
        if 1 <= t <= 2045:
            struct_parts.append(f"{t}s")
            fmts.append("s")
        elif t == 32768:
            struct_parts.append("8s")
            fmts.append("strL")
        else:
            code = type_map[t]
            struct_parts.append(code)
            fmts.append(code)

    row_struct = struct.Struct("".join(struct_parts))
    data_start = data.index(b"<data>") + len(b"<data>")

    keep_idx = (
        [i for i, name in enumerate(varnames) if name in columns]
        if columns is not None
        else list(range(nvars))
    )
    keep_names = [varnames[i] for i in keep_idx]

    rows: List[Dict[str, object]] = []
    pos = data_start
    step = row_struct.size
    for _ in range(nobs):
        vals = row_struct.unpack_from(data, pos)
        pos += step
        rec: Dict[str, object] = {}
        for idx, name in zip(keep_idx, keep_names):
            kind = fmts[idx]
            v = vals[idx]
            if kind == "s":
                rec[name] = v.split(b"\x00", 1)[0].decode("utf-8", errors="replace").strip()
            elif kind == "strL":
                rec[name] = None
            else:
                if v > _STATA_114_MISSING[kind]:
                    rec[name] = None
                else:
                    rec[name] = v
        rows.append(rec)
    return rows


def read_dta_rows(path: Path, columns: Optional[Sequence[str]] = None) -> List[Dict[str, object]]:
    """Read a Stata .dta file (release 114, 117, or 118) into a list of dicts."""
    raw = Path(path).read_bytes()
    if raw.startswith(b"<stata_dta>"):
        return _read_dta_118(raw, columns=columns)
    if raw[0] == 114:
        return _read_dta_114(raw, columns=columns)
    raise ValueError(f"Unsupported Stata .dta format in {path} (first bytes: {raw[:16]!r})")


def to_float(val: object) -> Optional[float]:
    """Safely parse a numeric value, treating blanks/NA/NaN as None."""
    if val is None:
        return None
    if isinstance(val, (int, float)):
        if val != val:  # NaN
            return None
        return float(val)
    s = str(val).strip().replace(",", "")
    if not s or s.lower() in {"na", "nan", "null", "none", "*", "#", "**"}:
        return None
    try:
        f = float(s)
        return None if f != f else f
    except ValueError:
        return None
