# First comparison outcomes

Each row corresponds to one row of the pilot. A difference gives the question number and expected → observed answer. Disputes give only the observed answer. Open means undecided. All remaining numbered questions matched their written answer except the skips and failures, which together make up the gaps.

Skips have reasons in the snapshot's `skips.txt`. Failures show the written answer, Boolean parameters needed / allowed and the commit preserving the attempt. They returned no answer. An unknown engine means the first run did not record an executable digest.

Use the snapshot's `tests/ID/` for the questions, numbered facts, manifests and contracts. Use its `publications/EDITION/files/` for the draft. For a chapter use the books in the manifest. Civil Defence (il2000278) changed at `057ef43a` between the two commits. The first run’s exact rule version remains unknown. Separate replays of the 61 answered questions on both versions reproduced the same results, including the four differences. Replays do not change the first comparison.

These are model comparisons. No lawyer has checked the readings. Contracts preserve expectations and choices on disputes. The original score logs supply the observed differences, which Git alone cannot verify.

| Folder | Logged start | Snapshot | Draft editions | Differences | Disputed | Skips | Failed attempts | Engine SHA-256 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sick | 7f84c34a3222 | 489f352 | 2014-07-15-2459-0600 | — | 21 yes | 13 | — | unknown |
| gift | 94e5d07db8b4 | 7d00ee9 | 1968-06-28-0529-0102 | — | 74 no | — | — | unknown |
| assignment | 52ac6e4b31c7 | 4590b46 | 1972-07-20-0662-0127 | 32 yes → open, 37 no → yes | 40 yes | 13, 61 | — | unknown |
| products | abbae29ff42a | fbd002e | 1980-03-26-0964-0086 | — | 42 no | 83, 86, 95, 102, 111, 119, 142 | — | unknown |
| il2000278 | 52ac6e4b31c7 | e2feed2 | 2024-03-21-3185-0638 (changed) | 2 yes → no, 3 yes → no, 5 open → no, 11 yes → no | 13 no | 14, 22, 28 | — | unknown |
| il2000851 | e03f7d500278 | 0e8cdf5 | 2026-03-31-3510-0350 | — | 59 yes | 10 | — | unknown |
| enrichment | c07aa9f5be1f | d690398 | 1979-02-01-0924-0042 | — | — | — | — | unknown |
| contractor | 117233e1f7a0 | 315d295 | 1974-08-01-0742-0110 | — | — | 6, 53 | — | unknown |
| agency | f2c47a06582c | 5e1998f | 1965-07-23-0462-0220 | — | 14 no | — | — | unknown |
| equalpay | 35808e2736f3 | 2f84550 | 2020-08-25-2846-0422 | 68 yes → open | — | 12, 14, 36, 89, 90, 91 | — | unknown |
| bystander | 9360d2c30ab0 | bffb596 | 1998-06-30-1670-0245 | — | — | 7, 40, 53, 54, 57, 59 | — | unknown |
| guards | 53fa937a2301 | dd63551 | 2008-11-12-2187-0026 | 100 yes → no, 106 no → yes, 107 yes → no | 17 no, 28 no, 47 no, 67 no, 118 no | 39, 59, 63, 72, 92, 93, 96, 101, 121, 125 | — | unknown |
| discrimination | a088baeb9335 | e026e99 | 2017-06-08-2642-0984 | 122 no → open, 173 yes → no, 182 yes → no, 183 yes → no, 186 yes → no, 190 yes → no | 82 no, 138 no, 154 yes, 185 no | 58, 110, 115, 119, 153, 180, 181, 187, 197 | — | unknown |
| notice | 612dfa47fa00 | 0aaf754 | 2014-12-16-2481-0064 | 13 no → yes, 95 no → yes, 177 yes → no | 76 no, 83 no, 90 yes, 136 yes, 149 yes, 150 yes | 39, 129, 169 | — | unknown |
| fridges | c74a5cbeff6d | 037fd08a | 1965-07-16-0459-0190 | — | 16 yes, 32 yes, 33 yes | 21, 39, 44 | — | unknown |
| il2000094 | c74a5cbeff6d | 96bf82bb | 2014-07-15-2459-0600 | 53 yes → no, 58 yes → no | 9 no, 59 no | 27 | — | unknown |
| il2000328 | c74a5cbeff6d | 48304c50 | 2003-06-01-1892-0386 | — | 46 yes | 14, 19, 38, 47 | — | unknown |
| il2073988 | 037fd08a4fe5 | 8d5812f3 | 2025-04-03-3407-0528 | — | 45 yes, 71 yes | 24, 25, 52, 76 | — | unknown |
| rescue | 037fd08a4fe5 | 5024a8d9 | 1965-08-01-0466-0288 | — | 26 yes, 27 no | 40 | — | unknown |
| accessible | 48304c502b04 | 5e9f9484 | 1988-06-30-1254-0104 | 29 yes → no, 31 yes → no, 34 yes → no, 37 yes → no, 38 open → no, 39 yes → no, 49 open → no | 2 yes, 24 yes, 46 no | 20, 47, 48, 54 | 40 no 36/16 @8bdfa2bb | unknown |
| il2001175 | 48304c502b04 | 88e2eac1 | 1993-11-15-1439-0022 | — | 18 yes, 33 yes | — | — | unknown |
| il2001057 | 5024a8d9f745 | 5e9f9484 | 2007-01-11-2077-0052 | — | 43 yes, 54 no | 56, 59 | 36 disputed 264/16 @cb874ef7 | unknown |
| il2000613 | c0e2b1ba3557 | 85655a6e | 2026-07-29-3576-1050, 2026-07-29-3577-1052 | 19 no → open | 31 no, 34 no, 35 yes, 36 no | 1, 2, 8, 9, 20, 21, 22, 23, 25, 26, 28, 29, 32, 33, 40, 42, 43, 44, 45, 46, 47, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59 | — | unknown |
| il2000738 | 487dd4e1b312 | 8eb9d596 | 2010-12-09-2264-0074 | 35 no → yes | 4 no, 45 yes | 2, 48, 60, 63 | — | unknown |
| il2221053 | 487dd4e1b312 | bd2f3c47 | 2024-07-18-3250-1086 | 20 no → yes | 29 no, 54 no | 5, 15 | — | unknown |
| il2000561 | ba2b03f07ee1 | bf347504 | 2005-08-08-2020-0738 | 53 yes → no, 55 yes → no, 56 yes → no, 58 open → no, 60 no → yes, 61 no → yes, 62 no → yes, 69 yes → no, 71 yes → no | 57 yes, 64 no, 68 no | 31, 32, 33, 34, 35, 36, 37, 38, 41, 96, 97, 102, 110, 115 | — | unknown |
| schools | bd2f3c47d456 | 66e7ca7f | 2007-12-31-2124-0101 | 123 open → no | 24 yes, 25 yes, 26 yes, 27 yes, 28 yes, 29 yes, 92 no, 103 no, 105 no, 118 no, 119 yes, 120 no, 121 no | 76, 82, 109, 125, 129 | — | unknown |
| il2215833 | 9ecc620b7da6 | d7475edb | 2024-02-28-3165-0560 | 42 yes → no | 16 no, 26 no | 68, 90, 94 | — | a5d525a57b0a566d1ef6e4e225ef142541894ff5f4743f2383a3abb6987b35be |
| il2000605 | 9ecc620b7da6 | 53f45e77 | 2021-11-18-2933-0080 | — | 34 yes | 37, 45, 50, 61 | — | a5d525a57b0a566d1ef6e4e225ef142541894ff5f4743f2383a3abb6987b35be |
| il2000663 | 8c3997b312d4 | 59b8dcd2 | 2017-07-19-2649-1037 | 89 yes → no | 17 no, 23 yes, 31 no, 49 no, 75 open, 103 yes | 34, 40, 41, 46, 55, 69, 82, 90, 94, 96, 97, 109, 113, 114, 117, 118 | — | a5d525a57b0a566d1ef6e4e225ef142541894ff5f4743f2383a3abb6987b35be |
| il2001373 | d7475edb5b04 | e9d1a322 | 2013-08-06-2406-0200 | — | 77 yes, 94 yes | 37 | — | a5d525a57b0a566d1ef6e4e225ef142541894ff5f4743f2383a3abb6987b35be |
