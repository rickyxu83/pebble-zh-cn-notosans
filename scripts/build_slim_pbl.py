#!/usr/bin/env python3
"""Build a slimmed PebbleOS zh_CN language pack (.pbl) from a full test .pbl.

Slimming strategy (see briefs langpack-slim-middle / langpack-slim-matrix-amendment):
  * Dedup by pbpack table offset sharing: multiple slots point at the same byte
    range (exactly like the official zh_CN pack does), so identical fonts are
    stored once.
  * Slot 19 (ROBOTO_CONDENSED_21, 18px) is replaced by a small PBF containing
    only the 12 glyphs matching the official pack's small font (month numerals
    一 二 三 四 六 七 八 九 十 月, U+2026 '…', U+25AF wildcard; official quirk:
    no 五), re-baked verbatim from the base pack's own valign-fixed records.

Two cut tiers:
  * mid     — native 13/16/19/22 regular + 19 bold; 26 reg/bold -> 22;
              13/16/22 bold -> same-size regular.
  * extreme — native 13/16/19 regular only; 22/26 -> 19; ALL bold slots ->
              same-size regular (transitively resolved).
"""

from __future__ import annotations

import argparse
import hashlib
import struct
import subprocess
import tempfile
from pathlib import Path

from build_pbl import (
    PBPACK_DATA_START,
    PBPACK_TABLE_ENTRIES,
    PBL_NUM_SLOTS,
    compile_po_to_mo,
    extract_font_slots_from_pbl,
    stm32_crc32,
)

# Glyphs for the slim small font — matches the official zh_CN pack's 12-glyph
# small font (official lMG5CiT-zh_CN.pbl slot 17, BITHAM_42_LIGHT, verified
# byte-level): Hanzi 一 二 三 四 六 七 八 九 十 月 + U+2026 '…' + U+25AF
# wildcard. NOTE: official pack deliberately omits 五 (U+4E94) — '五月' renders
# as wildcard boxes on official firmware too; we mirror the official quirk.
SMALL_FONT_CPS = [ord(c) for c in "一二三四六七八九十月"] + [0x2026, 0x25AF]

# Dedup maps: slot -> source slot (share bytes). Mid tier.
MID_DEDUP = {3: 2, 5: 4, 9: 8, 10: 8, 11: 8}
MID_NATIVE = [2, 4, 6, 7, 8]
# Extreme tier: 22/26 -> 19 (slot 6); every bold -> same-size regular (resolved transitively).
EXTREME_DEDUP = {3: 2, 5: 4, 7: 6, 8: 6, 9: 6, 10: 6, 11: 6}
EXTREME_NATIVE = [2, 4, 6]

SLOT_NAMES = {
    2: "GOTHIC_14 (13px)",
    3: "GOTHIC_14_BOLD",
    4: "GOTHIC_18 (16px)",
    5: "GOTHIC_18_BOLD",
    6: "GOTHIC_24 (19px)",
    7: "GOTHIC_24_BOLD",
    8: "GOTHIC_28 (22px)",
    9: "GOTHIC_28_BOLD",
    10: "GOTHIC_36 (26px)",
    11: "GOTHIC_36_BOLD",
    19: "ROBOTO_COND_21 (18px)",
}


def parse_pbf_records(chunk: bytes) -> tuple[dict, dict]:
    """Return (header_info, {cp: (g_off, record_bytes)}) for a v3 uncompressed PBF."""
    ver, max_h, num_glyphs, wildcard, ht_size, cp_bytes, info_sz, features = struct.unpack_from(
        "<BBHHBBBB", chunk, 0
    )
    assert ver == 3 and features == 0 and cp_bytes == 2, "Expected v3 uncompressed 2-byte-cp PBF"
    ht = [struct.unpack_from("<BBH", chunk, info_sz + i * 4) for i in range(ht_size)]
    ot_start = info_sz + ht_size * 4
    entry_sz = 4 + cp_bytes
    total = sum(c for _, c, _ in ht)
    gt_start = ot_start + total * entry_sz
    recs: dict[int, tuple[int, bytes]] = {}
    for _hv, cnt, h_off in ht:
        pos = ot_start + h_off
        for _ in range(cnt):
            cp = struct.unpack_from("<H", chunk, pos)[0]
            g_off = struct.unpack_from("<I", chunk, pos + cp_bytes)[0]
            w, h, _l, _t, _a = struct.unpack_from("<BBbbb", chunk, gt_start + g_off)
            rec_len = 5 + (w * h + 7) // 8
            recs[cp] = (g_off, chunk[gt_start + g_off : gt_start + g_off + rec_len])
            pos += entry_sz
    hdr = {"ver": ver, "max_h": max_h, "wildcard": wildcard, "ht_size": ht_size,
           "cp_bytes": cp_bytes, "info_sz": info_sz, "features": features}
    return hdr, recs


def build_small_pbf(base_slot19: bytes) -> bytes:
    """Repack the base slot-19 PBF keeping only SMALL_FONT_CPS glyph records (verbatim)."""
    hdr, recs = parse_pbf_records(base_slot19)
    wildcard = hdr["wildcard"]
    missing = [cp for cp in SMALL_FONT_CPS if cp not in recs]
    assert not missing, f"Base slot 19 missing glyphs: {[hex(m) for m in missing]}"

    # Order: wildcard first (must sit at glyph offset 0; offset 0 == 'missing' otherwise),
    # then remaining codepoints in ascending order.
    ordered = [wildcard] + sorted(cp for cp in SMALL_FONT_CPS if cp != wildcard)
    glyph_blob = bytearray()
    offsets: dict[int, int] = {}
    for cp in ordered:
        offsets[cp] = len(glyph_blob)
        glyph_blob.extend(recs[cp][1])

    ht_size = hdr["ht_size"]
    buckets: dict[int, list[int]] = {}
    for cp in ordered:
        buckets.setdefault(cp % ht_size, []).append(cp)

    ht = bytearray(ht_size * 4)
    ot = bytearray()
    for i in range(ht_size):
        cps = sorted(buckets.get(i, []))
        struct.pack_into("<BBH", ht, i * 4, i, len(cps), len(ot) if cps else 0)
        for cp in cps:
            ot.extend(struct.pack("<HI", cp, offsets[cp]))

    header = struct.pack(
        "<BBHHBBBB",
        hdr["ver"], hdr["max_h"], len(ordered), wildcard,
        ht_size, hdr["cp_bytes"], hdr["info_sz"], hdr["features"],
    )
    return header + bytes(ht) + bytes(ot) + bytes(glyph_blob)


def build_mo_with_overrides(po_path: Path, version: str, name: str) -> bytes:
    """Compile MO from po/zh_CN.po with Project-Id-Version / Name header overrides."""
    src = po_path.read_text(encoding="utf-8")
    old_v = '"Project-Id-Version: 11\\n"'
    old_n = '"Name: 简体中文\\n"'
    assert old_v in src and old_n in src, "po header markers not found"
    src = src.replace(old_v, f'"Project-Id-Version: {version}\\n"', 1)
    src = src.replace(old_n, f'"Name: {name}\\n"', 1)
    with tempfile.NamedTemporaryFile("w", suffix=".po", delete=False, encoding="utf-8") as tmp:
        tmp.write(src)
        tmp_path = Path(tmp.name)
    try:
        return compile_po_to_mo(tmp_path)
    finally:
        tmp_path.unlink(missing_ok=True)


def pack_slim_pbl(mo_bytes: bytes, resolved: dict[int, bytes], timestamp: int) -> tuple[bytes, dict[int, tuple[int, int]]]:
    """Pack with offset sharing: identical blobs are stored once in the payload."""
    payload = bytearray()
    table_entries = bytearray(PBPACK_TABLE_ENTRIES * 16)
    cache: dict[bytes, tuple[int, int, int]] = {}  # blob -> (off, len, crc)
    mapping: dict[int, tuple[int, int]] = {}

    def intern(blob: bytes) -> tuple[int, int, int]:
        if blob in cache:
            return cache[blob]
        off = len(payload)
        payload.extend(blob)
        entry = (off, len(blob), stm32_crc32(blob))
        cache[blob] = entry
        return entry

    resources = [(1, mo_bytes)] + [(fid, resolved.get(fid, b"")) for fid in range(2, PBL_NUM_SLOTS + 1)]
    for idx, (fid, blob) in enumerate(resources):
        if blob:
            off, length, ecrc = intern(blob)
            mapping[fid] = (off, length)
        else:
            off, length, ecrc = len(payload), 0, 0xFFFFFFFF
            mapping[fid] = (off, length)
        struct.pack_into("<IIII", table_entries, idx * 16, fid, off, length, ecrc)

    pack_crc = stm32_crc32(bytes(payload))
    header = struct.pack("<III", PBL_NUM_SLOTS, pack_crc, timestamp & 0xFFFFFFFF)
    return header + bytes(table_entries) + bytes(payload), mapping


def main() -> int:
    parser = argparse.ArgumentParser(description="Build slimmed zh_CN .pbl (mid/extreme tiers)")
    parser.add_argument("--base-pbl", type=Path, required=True, help="Full valign-fixed .pbl to slim")
    parser.add_argument("--tier", choices=["mid", "extreme"], required=True)
    parser.add_argument("--po", type=Path, default=Path("po/zh_CN.po"))
    parser.add_argument("--version", required=True, help="Project-Id-Version (<=9 chars, starts with digit)")
    parser.add_argument("--name", required=True, help="MO Name header (<=30 bytes UTF-8)")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    assert len(args.version) <= 9 and args.version[0].isdigit(), "version must be <=9 chars and start with a digit"
    assert len(args.name.encode("utf-8")) <= 30, "Name exceeds 30 bytes"

    native = MID_NATIVE if args.tier == "mid" else EXTREME_NATIVE
    dedup = MID_DEDUP if args.tier == "mid" else EXTREME_DEDUP

    slots = extract_font_slots_from_pbl(args.base_pbl)
    resolved: dict[int, bytes] = {}
    for fid in native:
        resolved[fid] = slots[fid]
    for fid, src in dedup.items():
        resolved[fid] = slots[src]
    small = build_small_pbf(slots[19])
    resolved[19] = small

    mo = build_mo_with_overrides(args.po, args.version, args.name)
    pbl, mapping = pack_slim_pbl(mo, resolved, 0)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(pbl)

    base_size = args.base_pbl.stat().st_size
    sha256 = hashlib.sha256(pbl).hexdigest()
    print(f"Built {args.out} ({args.tier} tier, {args.version})")
    print(f"  Size:       {len(pbl):,} B ({len(pbl)/1024/1024:.2f} MiB)  [base {base_size:,} B, saved {base_size-len(pbl):,} B / {(base_size-len(pbl))/base_size*100:.1f}%]")
    print(f"  MO size:    {len(mo):,} B (Name={args.name})")
    print(f"  Slot 19:    small font {len(small):,} B, {len(SMALL_FONT_CPS)} glyphs (base {len(slots[19]):,} B)")
    for fid in range(2, PBL_NUM_SLOTS + 1):
        blob = resolved.get(fid, b"")
        if not blob:
            continue
        src = dedup.get(fid)
        tag = f"dedup->slot {src} {SLOT_NAMES[src]}" if src else "native"
        if fid == 19:
            tag = f"SMALL {len(SMALL_FONT_CPS)}-glyph font"
        print(f"    slot {fid:2d} {SLOT_NAMES[fid]:20s} {tag}")
    print(f"  SHA-256:    {sha256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
