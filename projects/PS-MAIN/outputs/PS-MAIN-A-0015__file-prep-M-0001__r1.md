# PS-MAIN-A-0015 — File prep, canary run M-0001 — r1

```
=== OUTPUT PS-MAIN-T-0018 r1 (artifact header) ===
from: EXEC (Claude Opus 5.5, vision)   to: ORCH-PS-MAIN
project: PS-MAIN   risk: R1   rule set: RS-PS-06@1.1.0
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-06@1.1.0 + AM-0015
refs: PS-MAIN-T-0018 (brief), QBATCH PS-MAIN-T-0018-Q1 → ANSWERS (DR-0084), A-0014 r1 (curation), T-0016 A1 audit, DR-0017, DR-0083, F-0009, F-0014, F-0020, F-0045, F-0104
```

## 1. Scope (as reduced by DR-0084)

- Brief scope was 19 files (13 KEEP + 6 FIX). At check-in I found that every original carries a signed Google C2PA manifest with a hard binding, so any byte change invalidates it (now F-0104, UNVERIFIED, executor observation). I raised QBATCH PS-MAIN-T-0018-Q1.
- The answer, DR-0084, did three things:
  - KEEP files are copied byte-identical and untagged, with no ICC profile added.
  - The 6 FIX files are DEFERRED and not edited.
  - Q-c and Q-d are moot for this revision.
- This revision therefore delivers **13 files**. No fixes were applied, so no before/after `_checks/` were needed (DR-0084).
- Sources and destinations:
  - Originals: `/mnt/user-data/uploads/AI Agents System/PS-MAIN/media/01-generated/PS-MAIN-M-0001-run1-20261116T130618Z/`. These were read only.
  - Finals: `/tmp/final/M-0001/` (13 JPEGs, names unchanged).

## 2. Method (all checks run locally, with Pillow 12.3.0 and exiftool 12.76)

1. I computed the sha256 of all 21 originals, then copied the 13 KEEP files with a plain byte copy (`shutil.copyfile`). Nothing was decoded or re-encoded.
2. I computed the sha256 of each copy and compared it with its original: 13 of 13 are equal. Afterwards I computed the sha256 of all 21 originals again: all 21 are unchanged.
3. For each copy I read these values with Pillow:
   - dimensions and MP;
   - format and mode;
   - whether an ICC profile is embedded;
   - the JPEG quantisation tables. Every value is 1 in all of them, which is about quality 100. I call this "≈q100" below; it is derived from the tables, not a stored setting.
4. For C2PA, exiftool shows the JUMBF `c2pa` store, claim generator "Google C2PA Core Generator Library" and the `c2pa.hash.data` exclusion range. For each copy I recomputed the SHA-256 over the file minus that range and compared it with the stored hash: they match in **13 of 13**. This shows the hard binding is intact. I did **not** verify the COSE signature or the certificate chain, because no c2patool or trust list is available offline.
5. SynthID is an invisible pixel watermark. Because the copies are byte-identical, the pixels are unchanged, so SynthID is unaffected (derived). I did not run a SynthID detector.

## 3. Tech table

Spec envelopes, all VERIFIED:
- Adobe (F-0009): JPEG, sRGB, 4–100 MP, ≤ 45 MB.
- Dreamstime (F-0014): JPEG at highest quality, sRGB, ≥ 3 MP.
- 123RF (F-0020): JPEG at ≥ 80% quality, ≥ 6 MP, ≤ 30 MB.

How colour is treated: none of the files has an embedded ICC profile, so each is "sRGB by default", as ruled in DR-0084. Whether the agencies actually treat untagged files as sRGB is to be confirmed at the first upload (DR-0084).

Provenance column: "C2PA ✓ (binding ok)" means the manifest is present and the data hash matches, both before and after the copy. "SynthID unchanged" means the pixels are identical; I did not run a detector.

| # | file | dimensions | MP | format | ICC profile | quality | size MB | provenance before → after | OK Adobe | OK Dreamstime | OK 123RF | action taken |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | PS-MAIN-A-1008_mom-s08-vv1-i1.jpg | 5504×3072 | 16.91 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 11.44 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 2 | PS-MAIN-A-1009_mom-s15-vv1-i1.jpg | 3072×5504 | 16.91 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 8.13 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 3 | PS-MAIN-A-1011_grad-s04-vv1-i1.jpg | 5056×3392 | 17.15 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 7.93 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 4 | PS-MAIN-A-1012_grad-s08-vv1-i1.jpg | 5504×3072 | 16.91 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 7.99 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 5 | PS-MAIN-A-1013_grad-s11-vv1-i1.jpg | 3584×4800 | 17.20 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 8.26 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 6 | PS-MAIN-A-1014_sur-s02-vv1-i1.jpg | 4800×3584 | 17.20 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 8.73 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 7 | PS-MAIN-A-1016_sur-s09-vv1-i1.jpg | 5504×3072 | 16.91 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 7.96 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 8 | PS-MAIN-A-1017_farm-s05-vv1-i1.jpg | 5504×3072 | 16.91 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 8.57 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 9 | PS-MAIN-A-1019_farm-s14-vv1-i1.jpg | 4096×4096 | 16.78 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 9.22 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 10 | PS-MAIN-A-1020_home-s06-vv1-i1.jpg | 5504×3072 | 16.91 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 8.03 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 11 | PS-MAIN-A-1022_home-s13-vv1-i1.jpg | 4096×4096 | 16.78 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 8.25 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 12 | PS-MAIN-A-1025_bg-s11-vv1-i1.jpg | 4096×4096 | 16.78 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 9.41 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| 13 | PS-MAIN-A-1026_bg-s13-vv1-i1.jpg | 3584×4800 | 17.20 | JPEG baseline, 4:2:0 | none (sRGB by default) | ≈q100 | 7.96 | C2PA ✓ (binding ok), SynthID → same; unchanged | ✓ | ✓ | ✓ | byte-identical copy |
| — | PS-MAIN-A-1006_mom-s01-vv1-i1.jpg | — | — | — | — | — | — | not touched | — | — | — | deferred (C2PA, DR-0084) |
| — | PS-MAIN-A-1007_mom-s05-vv1-i1.jpg | — | — | — | — | — | — | not touched | — | — | — | deferred (C2PA, DR-0084) |
| — | PS-MAIN-A-1010_grad-s01-vv1-i1.jpg | — | — | — | — | — | — | not touched | — | — | — | deferred (C2PA, DR-0084) |
| — | PS-MAIN-A-1018_farm-s12-vv1-i1.jpg | — | — | — | — | — | — | not touched | — | — | — | deferred (C2PA, DR-0084) |
| — | PS-MAIN-A-1021_home-s09-vv1-i1.jpg | — | — | — | — | — | — | not touched | — | — | — | deferred (C2PA, DR-0084) |
| — | PS-MAIN-A-1024_bg-s09-vv1-i1.jpg | — | — | — | — | — | — | not touched | — | — | — | deferred (C2PA, DR-0084) |

The two DISCARDs (A-1015 and A-1023) were skipped, per the brief.

Size: the largest file is 11.44 MB, well under 30 MB. Resolution: the smallest file is 16.78 MP, above 6 MP. Metadata: none of the files has EXIF or XMP; the only segments are JFIF and APP11 C2PA, and both are kept.

## 4. sha256 (each copy = its original)

```
956ff6981938ce87b0aeb3ace34875644b1779bb9b133109aa964980648a99cb  PS-MAIN-A-1008_mom-s08-vv1-i1.jpg
b47c4814d40ff046b790fb1d53b07ce91269686a8f1bced6e917cb6338166a07  PS-MAIN-A-1009_mom-s15-vv1-i1.jpg
e6795b29f1cdecfb9c39dca1a8d1896d9fd2b82ec68a5ede73fcdeb9efca9500  PS-MAIN-A-1011_grad-s04-vv1-i1.jpg
c1bd5f7840f3bfb889921ed5d8c9e0edbe13ff8c17a10e542d8be2f82aed160d  PS-MAIN-A-1012_grad-s08-vv1-i1.jpg
646eb7144ba73ef00a76a138498eaf5a49cdda2061c4ce45b894d400d514ef71  PS-MAIN-A-1013_grad-s11-vv1-i1.jpg
b7617fd6601070953257b629cc9131502fe05c8378c87bf73450b89a064bcd75  PS-MAIN-A-1014_sur-s02-vv1-i1.jpg
d9b0f2987a445cc9e9ccdf3e298eb0e131f94a956c5fd00d05e3cb49bd5999c7  PS-MAIN-A-1016_sur-s09-vv1-i1.jpg
f1f8ad7bd486bc5e575384973eee0905ed8e967f71b4d5d49d933c508f4e6d54  PS-MAIN-A-1017_farm-s05-vv1-i1.jpg
82fe761b449eb83af2f93b5da77e3766c42084523f757a1005ef187452750a42  PS-MAIN-A-1019_farm-s14-vv1-i1.jpg
90c6912ba532e2d0d0e7e21df7e9f5e241405430857da5b9ea97dcfdea19a680  PS-MAIN-A-1020_home-s06-vv1-i1.jpg
4ced95b13e000ec57a963cd9cbec73b2106b6f25b8893b03f361580f0924c922  PS-MAIN-A-1022_home-s13-vv1-i1.jpg
4beadd69d61f8bd9ac8fefdf0b2b571104576703a78aa51b00f965d2b7ca149c  PS-MAIN-A-1025_bg-s11-vv1-i1.jpg
b0940f671221c1ae49af6e8a338ce2c635aaa3ba9fdf67d1598c862262decb1a  PS-MAIN-A-1026_bg-s13-vv1-i1.jpg
```

## 5. RS-CORE-02 OUTPUT block

```
=== OUTPUT PS-MAIN-T-0018 r1 ===
stamp: K@1.0.0 DC-PS@1.0.0 L3@1.0.0 L4@1.1.0 L6@1.1.0 DL-PS-1@1.1.0 P-EXEC@1.0.0 RS-CORE-02@1.0.0 RS-PS-06@1.1.0 + AM-0015
deliverable: 13 JPEGs in /tmp/final/M-0001/ (KEEP set, names unchanged); this report with the tech table (projects/PS-MAIN/outputs/PS-MAIN-A-0015__file-prep-M-0001__r1.md)
criteria (as reduced by DR-0084):
 1 ✓ Spec: 13/13 are JPEG, 16.78–17.20 MP, 7.93–11.44 MB, ≈q100, untagged (sRGB by default per DR-0084), so they meet Adobe, Dreamstime and 123RF (§3). No fixes were applied, so no new artifacts are possible and no _checks are needed (DR-0084). Names are identical to the originals (DL-PS-1§6.3).
 2 ✓ (reduced) 13 files present, not 19: the 6 FIX files are deferred by DR-0084. Each copy's sha256 equals its original's (§4). A re-hash after copying shows all 21 originals unchanged.
 3 ✓ The tech table has every brief column plus a C2PA/provenance column, and the deferred rows are marked "deferred (C2PA, DR-0084)" (§3).
decisions taken (with citations): KEEP files copied byte-identical, with no ICC profile added, to keep the C2PA hard binding valid (DR-0084 Q-a; DL-PS-1§6.2; RS-PS-06§2.5; DR-0017(2)). FIX files not edited (DR-0084 Q-b). No upscaling, because every file is ≥ 6 MP (RS-PS-06§2.2, brief). No dust pass or any other change, because that would be out of scope (RS-PS-06§2.1, P-EXEC§3.3).
facts used: F-0009, F-0014, F-0020 (VERIFIED, as given in the brief/profile; I did not re-verify them); F-0045 (VERIFIED); F-0104 (UNVERIFIED, my own observation; acceptable for R1 with this flag, L6§5.3)   new facts found: none beyond F-0104 (already filed by ORCH)
self-check: rule set ✓ · L6 ✓ (no content changed; provenance kept) · scope ✓ (only /tmp/final/M-0001/*.jpg and this report written; scratch scripts in /tmp/t18work/; originals read-only; no governance or registers edited; no commits; no network)
known limitations:
 - C2PA: only the data-hash binding was checked (13/13 match). The COSE signature, the certificate chain and OCSP were NOT verified, because no c2patool or trust list is available offline.
 - SynthID: no detector was run. "Unchanged" is derived from the byte identity.
 - Untagged-as-sRGB acceptance by the agencies is not verified; per DR-0084 it is to be confirmed at the first upload.
 - "≈q100" is derived from the quantisation tables (every value is 1); JPEG files do not store a quality number.
 - Dreamstime's "highest quality" comes from a stale, low-confidence source line (DT-4 in A-0001 r1), although F-0014 itself is VERIFIED.
 - The 6 FIX images, which include rank-5 A-1006, are not available for this canary.
suggestions (out of scope): (1) Research task: how Adobe, Dreamstime and 123RF treat C2PA, including invalid or re-signed manifests, and whether c2patool re-signing with an ingredient reference is viable for edited files. Q-c and Q-d from QBATCH Q1 come back when the FIX files resume. (2) Add a C2PA-validity step to RS-PS-06§2.5 (data-hash check plus signature validation when tooling allows). (3) Correct or supersede F-0045 once F-0104 is verified.
amendment proposals: none
=== END OUTPUT ===
```
