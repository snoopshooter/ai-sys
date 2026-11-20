<!-- audit of PS-MAIN-A-0015 r1 (file prep, 13 KEEP byte-identical) · tier A1 · auditor: Claude Opus 5.5 (independent) · verdict: PASS · filed by ORCH-PS-MAIN 2026-11-20 (condensed) -->
=== AUDIT PS-MAIN-T-0018 r1 A1 ===
measurements: finals == curation KEEP set (13); sha256 final = original = provenance CSV for 13/13; 21 originals untouched; all JPEG baseline RGB 4:2:0, quant tables all 1 (≈q100), no ICC, APP0 + APP11 only; 16.78–17.20 MP, 7.93–11.44 MB; C2PA JUMBF present, data-hash binding recomputed = stored hash 13/13 (signature/chain not verified offline); names unchanged.
criteria: 1 MET · 2 MET (as reduced by DR-0084) · 3 MET.
findings: FND-1 [Note] sRGB-by-default rests on DR-0084 — confirm at the canary upload · FND-2 [Note] F-0104 UNVERIFIED; R2 steps must not rely on it until verified · FND-3 [Note] native 4:2:0 subsampling · FND-4 [Note] first task under RS-PS-06@1.1.0 → A2 required; AM-0015 covers RS-PS-05 only; checks are machine-verifiable (Codex packet with hashes).
verdict: PASS.
=== END AUDIT ===
