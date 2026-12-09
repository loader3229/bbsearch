# Core List and Measured Reachability

This document lists all 67 cores the program supports: **landmark shape, counter importance order, head state, and measured reachability under the default search budget**. The core definitions come from [bbcores_new.txt](../bbcores_new.txt) (read at run time; the code contains no built-in copy).

The "Landmark" column is the normalised spelling of the txt's `cfg` line: `KIND_ONES` omits the leading `0^inf`, and trailing blanks are written uniformly as `0` (the program prints `0^inf`). When the cfg does not end with `BLANK`, the last fixed segment without a slot is interpreted by the **last-segment rule** as "≥1 cell" rather than "exactly one cell" (for example the trailing `1` of `1^m F> 0^n 1`).

## Contents

- [Core table](#core-table)
- [Grouped by family](#grouped-by-family)
- [Measured reachability (2026-12-08)](#measured-reachability-2026-12-08)
- [Cores with no landmark found](#cores-with-no-landmark-found)
- [Cores with an example line](#cores-with-an-example-line)
- [Special core notes](#special-core-notes)

---

## Core table

`states` = number of fixed states (A..); `syms` = number of symbols covered by the core.

| # | Core | states | syms | Landmark | importance |
| 0 | `fw_4` | 3 | 4 | `0^inf 3^(2m+1) 2^k A> 1^n 2` | k > n > m |
| 1 | `fw_3` | 5 | 3 | `1^n A> 1 0` | n |
| 2 | `dfw_5` | 3 | 5 | `0^inf 3^(2m+1) 2^k A> 1^n 2` | k > n > m |
| 3 | `dfw_4` | 4 | 4 | `0^inf 3^(2m+1) 2^k A> 1^n 0` | k > n > m |
| 4 | `tfw_5` | 4 | 5 | `0^inf 3^(2m+1) 2^k A> 1^n 0` | k > n > m |
| 5 | `tfw_6` | 3 | 6 | `0^inf 3^(2m+1) 2^k A> 1^n 2` | k > n > m |
| 6 | `fw1_3` | 7 | 3 | `1^m F> 1^n 2` | n > m |
| 7 | `fw1_4` | 4 | 4 | `0^inf 3^(2m+1) 2^k B> 1^n 2^p 0` | p > k > n > m |
| 8 | `fw1_5` | 5 | 5 | `0^inf 3^(2m+1) 2^k A> 1^n 4^p 0` | p > k > n > m |
| 9 | `fw1_6` | 3 | 6 | `0^inf 3^(2m+1) 2^k A> 1^n 4 5^p 0` | p > k > n > m |
| 10 | `fw1fw_4` | 5 | 4 | `0^inf 3^(2m+1) 2^k A> 1^n 0` | k > n > m |
| 11 | `fw2_3` | 7 | 3 | `1^m F> 0^n 1^k 2` | k > n > m |
| 12 | `fw2_4` | 6 | 4 | `0^inf 3^(2m+1) 2^k B> 1^n 2^p 0^q 1` | q > p > k > n > m |
| 13 | `fw2_5` | 5 | 5 | `0^inf 3^(2m+1) 2^k B> 1^n 2^p 4^q 0` | q > p > k > n > m |
| 14 | `fw2_6` | 4 | 6 | `0^inf 3^(2m+1) 2^k A> 1^n 4^p 5^q 0` | q > p > k > n > m |
| 15 | `fw2_7` | 3 | 7 | `0^inf 3^(2m+1) 2^k A> 1^n 4 5^p 6^q 0` | q > p > k > n > m |
| 16 | `fw3_3` | 9 | 3 | `1^m F> 0^n 1^k 2^p 0` | p > k > n > m |
| 17 | `fw3_4` | 7 | 4 | `1^m F> 0^n 1^k 2^p 3` | p > k > n > m |
| 18 | `fwm2_3` | 8 | 3 | `1^m B> 0 2^k 1^n 0` | k > n > m |
| 19 | `fwm2_5` | 5 | 5 | `0^inf 3^(2m+1) 2^k D> 1^n 4 3^p 4 0` | p > k > n > m |
| 20 | `fwm21_3` | 10 | 3 | `1^m B> 0 2^k 1^n 0 1^p 2` | p > k > n > m |
| 21 | `fwm21_4` | 10 | 4 | `1^m B> 0 2^k 1^n 0^p 3` | p > k > n > m |
| 22 | `fwm22_3` | 12 | 3 | `1^m B> 0 2^k 1^n 0 1^p 2^q 0` | q > p > k > n > m |
| 23 | `fwp2_3` | 16 | 3 | `1^n P> 1^m 0` | n > m |
| 24 | `fwp2_4` | 8 | 4 | `0^inf A|C|G> 3^n 0` | n |
| 25 | `fwp2_5` | 6 | 5 | `0^inf 3^(2m+1) 2^k D> 1^n 4^q 1^p 0` | q > p > k > n > m |
| 26 | `fwp2_6` | 5 | 6 | `0^inf 3^(2m+1) 2^k A> 1^n 4^q 1^p 0` | q > p > k > n > m |
| 27 | `fwp2fw_5` | 6 | 5 | `0^inf 3^(2m+1) 2^k D> 1^n 4 1^p 2 0` | p > k > n > m |
| 28 | `fwp21_3` | 19 | 3 | `1^n P> 1^m 0^2 1^k 0` | k > n > m |
| 29 | `fwp21_4` | 10 | 4 | `0^inf A|C|G> 3^m 0^n 1 0` | n > m |
| 30 | `fwp21_5` | 7 | 5 | `0^inf 3^(2m+1) 2^k D> 1^n 4^p 2^q 0` | q > p > k > n > m |
| 31 | `fwp21fw_4` | 11 | 4 | `1^n G> 1^m 0` | n > m |
| 32 | `fwp22_4` | 11 | 4 | `0^inf A|C|G> 3^m 0^n 1^k 2 0` | k > n > m |
| 33 | `fwp22_5` | 8 | 5 | `0^inf 3^(2m+1) 2^k D> 1^n 4^p 2 1^q 4^r 0` | r > q > p > k > n > m |
| 34 | `fwp22fw_4` | 12 | 4 | `1^n G> 1^m 0` | n > m |
| 35 | `fwp23_4` | 12 | 4 | `0^inf A|C|G> 3^m 0^n 1^k 2^p 3 0` | p > k > n > m |
| 36 | `fwpw_4` | 21 | 4 | `0^inf 3^(2m+1) 2^k A> 1^n 2` | k > n > m |
| 37 | `fwpw_5` | 12 | 5 | `0^inf 3^(2m+1) 2^k A> 1^n 4 2` | k > n > m |
| 38 | `fwpw_7` | 11 | 7 | `0^inf 3^(2m+1) 2^k A> 1^n 4 2` | k > n > m |
| 39 | `fwpw_8` | 8 | 8 | `0^inf 3^(2m+1) 2^k A> 1^n 4 2` | k > n > m |
| 40 | `dfwpw_5` | 12 | 5 | `0^inf 3^(2m+1) 2^k A> 1^n 4 3 0` | k > n > m |
| 41 | `fwpw1_4` | 21 | 4 | `0^inf 3^(2m+1) 2^k I> 1^n 2 0 2^p 0` | p > k > n > m |
| 42 | `fwpw1_5a` | 12 | 5 | `0^inf 3^(2m+1) 2^k A> 1^n 4 2^p 0` | p > k > n > m |
| 43 | `fwpw1_5b` | 12 | 5 | `0^inf 3^(2m+1) 2^k A> 1^n 4 0^p 2` | p > k > n > m |
| 44 | `fwpw1_6` | 12 | 6 | `0^inf 3^(2m+1) 2^k A> 1^n 4 2^p 5` | p > k > n > m |
| 45 | `fwpw1_7` | 11 | 7 | `0^inf 3^(2m+1) 2^k A> 1^n 4 2^p 5` | p > k > n > m |
| 46 | `fwpw1_8` | 9 | 8 | `0^inf 3^(2m+1) 2^k A|I> 1^n 4 2^p 5` | p > k > n > m |
| 47 | `fwpw1fwpw_4` | 21 | 4 | `0^inf 3^(2m+1) 2^k I> 1^n 2 1 0` | k > n > m |
| 48 | `fwpw2_6` | 13 | 6 | `0^inf 3^(2m+1) 2^k B> 1^n 4 2^p 5^q 0` | q > p > k > n > m |
| 49 | `fe0_5_old` | 17 | 5 | `1^m B> 2^n 0` | n > m |
| 50 | `fe0_5` | 14 | 5 | `1^m B> 2^n 0` | n > m |
| 51 | `fe01_7` | 17 | 7 | `1^n B> 5 2^m 0` | n > m |
| 52 | `fe01_soc_7` | 17 | 7 | `1^m N> 1^n 5^p 0` | n > m > p |
| 53 | `few_5` | 18 | 5 | `1^m C> 1 3 2^n 0` | n > m |
| 54 | `fz0_5` | 18 | 5 | `1^n N> 4^2 2 3 2^2 0` | n |
| 55 | `fz0_6_17` | 17 | 6 | `1^n N> 4^2 2 3 2^2 0` | n |
| 56 | `fz0_6_16` | 16 | 6 | `1^n N> 4^2 2 3 2^2 0` | n |
| 57 | `fz0_7` | 15 | 7 | `1^n N> 4^2 5 0` | n |
| 58 | `fhco_5` | 19 | 5 | `1^n N> 4 3 2 4 2^2 0` | n |
| 59 | `fhco_7` | 15 | 7 | `1^m B> 2 5^n 0` | n > m |
| 60 | `fbho_5` | 20 | 5 | `1^n N> 4 3 2 4 2^2 0` | n |
| 61 | `fp0W3_6` | 23 | 6 | `1^n M> 4 3 2 3 2^2 4 2^3 0` | n |
| 62 | `fbo_7` | 24 | 7 | `1^n N> 1 6 2 0` | n |
| 63 | `fbo_7_new` | 22 | 7 | `1^n N> 1 6 2 0` | n |
| 64 | `mira_pabeeper36_bb11x5_core` | 11 | 5 | `1^n C> 1 2^2 0` | n |
| 65 | `mira_pabeeper28_bb7x6_core` | 7 | 6 | `1^n D> 1 3^2 0` | n |
| 66 | `mira_pabeeper29_bb6x6_core` | 6 | 6 | `1^n D> 1 4 0` | n |

> The order of the table matches `bbcores_new.txt` exactly — that file is the only source of core definitions.

## Grouped by family

| Family | Cores | Shared feature |
|---|---|---|
| `f_ω` | `fw_4`, `fw_3` | The original cores (Pavel Kropitz / Jacobzheng) |
| `double f_ω` | `dfw_5`, `dfw_4` | Racheline's double f_ω |
| `triple f_ω` | `tfw_5`, `tfw_6` | Triple f_ω |
| `f_(ω+1)` | `fw1_3`, `fw1_4`, `fw1_5`, `fw1_6` | The head is in state `F`, `A` or `B` (`fw1_4`'s head is in `B`) |
| `f_(ω+1)+f_ω` | `fw1fw_4` | Landmark `0^inf 3^(2m+1) 2^k A> 1^n 0`, the right side is a blank cell |
| `f_(ω+2)` | `fw2_3`, `fw2_4`, `fw2_5`, `fw2_6`, `fw2_7` | — |
| `f_(ω+3)` | `fw3_3`, `fw3_4` | Both are `KIND_ONES` cores with the head in `F`; `fw3_4` is the 7-state / 4-symbol version |
| `f_(ω*2)` | `fwm2_3`, `fwm2_5` | `fwm2_3` is a `KIND_ONES` core whose head cell is a blank cell; `fwm2_5` is the 5-state / 5-symbol `D`-head variant |
| `f_(ω*2+1)` | `fwm21_3`, `fwm21_4` | `KIND_ONES` cores whose head cell is a blank cell |
| `f_(ω*2+2)` | `fwm22_3` | A `KIND_ONES` core (`1^m B> 0 2^k 1^n 0 1^p 2^q 0`) |
| `f_(ω^2)` | `fwp2_3`, `fwp2_4`, `fwp2_5`, `fwp2_6` | `fwp2_4` is the only remaining `KIND_THREE` core of the group (the counter segment is the `3^n` run itself); `fwp2_3` is a `KIND_ONES` core with the head in `P`; `fwp2_5` is the 6-state `D`-head `KIND_BCFG` variant; `fwp2_6` is the 5-state / 6-symbol `A`-head `KIND_BCFG` variant |
| `f_(ω^2)+f_(ω+1)` | `fwp2fw_5` | The 6-state `D`-head `KIND_BCFG` core `0^inf 3^(2m+1) 2^k D> 1^n 4 1^p 2 0` |
| `f_(ω^2+1)` | `fwp21_3`, `fwp21_4`, `fwp21_5` | `fwp21_4` has the landmark `0^inf A\|C\|G> 3^m 0^n 1 0` with two counters; `fwp21_5` is the 7-state `D`-head `KIND_BCFG` variant; `fwp21_3` is a `KIND_ONES` core with the head in `P` |
| `f_(ω^2+1)+f_ω` | `fwp21fw_4` | Landmark `1^n G> 1^m 0` (head in state `G`) |
| `f_(ω^2+2)` | `fwp22_4`, `fwp22_5` | `fwp22_4` is `0^inf A\|C\|G> 3^m 0^n 1^k 2` (three counters); `fwp22_5` is the 8-state `D`-head variant `0^inf 3^(2m+1) 2^k D> 1^n 4^p 2 1^q 4^r 0` |
| `f_(ω^2+2)+f_ω` | `fwp22fw_4` | Landmark `1^n G> 1^m 0`, head in state `G`, one extra blank cell after `1^m` |
| `f_(ω^2+3)` | `fwp23_4` | Landmark `0^inf A\|C\|G> 3^m 0^n 1^k 2^p 3`, four counters |
| `f_(ω^ω)` | `fwpw_4`, `fwpw_5`, `fwpw_7`, `fwpw_8` | `fwpw_5` / `fwpw_7` / `fwpw_8` have the landmark `0^inf 3^(2m+1) 2^k A> 1^n 4 2` (two fixed segments after `1^n`), `fwpw_4` the shorter `... 1^n 2` |
| `double f_(ω^ω)` | `dfwpw_5` | `0^inf 3^(2m+1) 2^k A> 1^n 4 3 0` |
| `f_(ω^ω+1)` | `fwpw1_4`, `fwpw1_5a`, `fwpw1_5b`, `fwpw1_6`, `fwpw1_7`, `fwpw1_8` | Variants of `0^inf 3^(2m+1) 2^k <head> 1^n 4 <segment>`: `2^p 0`, `0^p 2`, `2^p 5`, `2 0 2^p 0` and `4 2^p 5`; `2^p` is the fourth counter. `fwpw1_4` and `fwpw1_8` have the head in `I` (in `fwpw1_8` also in `A`) |
| `f_(ω^ω+1)+f_(ω^ω)` | `fwpw1fwpw_4` | Landmark `0^inf 3^(2m+1) 2^k I> 1^n 2 1 0`, head in state `I` |
| `f_(ω^ω+2)` | `fwpw2_6` | Landmark `0^inf 3^(2m+1) 2^k B> 1^n 4 2^p 5^q 0`, head in state `B` |
| `f_(ε0)` | `fe0_5_old`, `fe0_5` | Landmark `1^m B> 2^n 0`, the counter segment `2^n` is right under the head; `fe0_5_old` is the 17-state version, `fe0_5` the 14-state one |
| `f_(ε0+1)` | `fe01_7`, `fe01_soc_7` | `KIND_ONES` cores; `fe01_soc_7`'s head is in `N`, `fe01_7`'s in `B` |
| `f_(ε_ω)` | `few_5` | Landmark `1^m C> 1 3 2^n 0`, the head is in `C` and sits on a fixed `1`, with a fixed `3` and the counter `2^n` behind it |
| `f_(ζ_0)` | `fz0_5`, `fz0_6_17`, `fz0_6_16`, `fz0_7` | Landmark `1^n N> 4^2 2 3 2^2 0` (`fz0_5` / `fz0_6_17` / `fz0_6_16`) or `1^n N> 4^2 5 0` (`fz0_7`); all are `KIND_ONES` cores with the head in `N`, the head cell on `4^2`; `fz0_5` is the 18-state / 5-symbol original, `fz0_6_17` and `fz0_6_16` are 6-symbol variants with 17 and 16 states, `fz0_7` is the 15-state / 7-symbol variant |
| `f_(ψ_0(Ω^ω))` | `fhco_5`, `fhco_7` | `fhco_5` has landmark `1^n N> 4 3 2 4 2^2 0` with 19 states / 6 symbols; `fhco_7` has landmark `1^m B> 2 5^n 0` with 15 states / 7 symbols — both are `KIND_ONES` cores with the head cell on a fixed single `4` / `2` |
| `f_(ψ_0(Ω_2))` | `fbho_5` | Landmark `1^n N> 4 3 2 4 2^2 0`, 20 states / 5 symbols; same cfg as `fhco_5` but 20 states instead of 19 |
| `f_(ψ_0(Ω_3))` | `fp0W3_6` | Landmark `1^n M> 4 3 2 3 2^2 4 2^3 0`, 23 states / 6 symbols; `KIND_ONES` core with the head in `M` |
| `f_(ψ_0(Ω_ω))` | `fbo_7`, `fbo_7_new` | Landmark `1^n N> 1 6 2 0`; `fbo_7` is the 24-state / 7-symbol original, `fbo_7_new` the 22-state / 7-symbol state-reduced version (see "Special core notes") |
| Mira-Cult PA Beeper | `mira_pabeeper36_bb11x5_core`, `mira_pabeeper28_bb7x6_core`, `mira_pabeeper29_bb6x6_core` | `KIND_ONES` cores with landmark `1^n <head> 1 <segment> 0`; the heads are in `C`, `D` and `D` |

Seven cores place the head in state `D` (they are listed in their families above): `fwm2_5` (`f_(ω*2)`), `fwp2_5` (`f_(ω^2)`), `fwp2fw_5` (`f_(ω^2)+f_(ω+1)`), `fwp21_5` (`f_(ω^2+1)`), `fwp22_5` (`f_(ω^2+2)`), `mira_pabeeper28_bb7x6_core` and `mira_pabeeper29_bb6x6_core` (Mira-Cult PA Beeper).

## Measured reachability (2026-12-08)

Test conditions: `--all --cap 3000 --budget 3e6`, blank-tape start, state count = the core's fixed state count, symbol count = the core's own symbol count.

The "Result" column: `✅` = landmark found, `❌` = not found. The `abort` column: 0 = the search ended naturally, 1 = the budget ran out. `steps` / `nodes` are what was actually consumed.

| Core | Result | abort | steps | nodes | Maximum configuration found |
|---|---|---|---|---|---|
| `fw_4` | ✅ | 0 | 1 055 139 | 17 | `0^inf 3^(1) 2^16 A> 1^3 2` |
| `fw_3` | ❌ | 0 | 60 007 | 1 | Reached only 1 node(s), ended naturally |
| `dfw_5` | ✅ | 0 | 1 395 667 | 20 | `0^inf 3^(1) 2^16 A> 1^3 2` |
| `dfw_4` | ❌ | 0 | 3 | 0 | Reached only 0 node(s), ended naturally |
| `tfw_5` | ❌ | 0 | 17 | 0 | Reached only 0 node(s), ended naturally |
| `tfw_6` | ✅ | 0 | 1 838 748 | 23 | `0^inf 3^(1) 2^16 A> 1^3 2` |
| `fw1_3` | ✅ | 1 | 16 777 216 | 159 | `1^22 F> 1^3 2` |
| `fw1_4` | ❌ | 0 | 54 206 | 1 | Reached only 1 node(s), ended naturally |
| `fw1_5` | ✅ | 1 | 16 777 216 | 181 | `0^inf 3^(1) 2^30 A> 1^2 4^2 0` |
| `fw1_6` | ❌ | 0 | 36 055 | 1 | Reached only 1 node(s), ended naturally |
| `fw1fw_4` | ✅ | 0 | 3 000 | 0 | `0^inf 3^(1) 2^5 A> 1^1 0` |
| `fw2_3` | ❌ | 0 | 233 856 | 2 | Reached only 2 node(s), ended naturally |
| `fw2_4` | ❌ | 0 | 6 398 877 | 54 | Reached only 54 node(s), ended naturally |
| `fw2_5` | ✅ | 1 | 16 777 216 | 292 | `0^inf 3^(1) 2^1 B> 1^3 2^2 4^3 0` |
| `fw2_6` | ❌ | 1 | 16 777 216 | 156 | Budget exhausted, no match |
| `fw2_7` | ❌ | 0 | 45 056 | 1 | Reached only 1 node(s), ended naturally |
| `fw3_3` | ✅ | 0 | 6 995 640 | 58 | `1^1 F> 0^1 1^3 2^4 0` |
| `fw3_4` | ✅ | 1 | 16 777 216 | 112 | `1^1 F> 0^4 1^2 2^1 3` |
| `fwm2_3` | ❌ | 0 | 195 174 | 3 | Reached only 3 node(s), ended naturally |
| `fwm2_5` | ✅ | 1 | 16 777 216 | 141 | `0^inf 3^(1) 2^1 D> 1^2 4 3^6 4 0` |
| `fwm21_3` | ❌ | 1 | 16 777 216 | 115 | Budget exhausted, no match |
| `fwm21_4` | ❌ | 1 | 16 777 216 | 88 | Budget exhausted, no match |
| `fwm22_3` | ❌ | 1 | 16 777 216 | 171 | Budget exhausted, no match |
| `fwp2_3` | ✅ | 1 | 16 777 216 | 132 | `1^2 P> 1^2 0` |
| `fwp2_4` | ❌ | 0 | 2 653 673 | 18 | Reached only 18 node(s), ended naturally |
| `fwp2_5` | ✅ | 1 | 16 777 216 | 224 | `0^inf 3^(1) 2^4 D> 1^2 4^1 1^3 0` |
| `fwp2_6` | ✅ | 1 | 16 777 216 | 165 | `0^inf 3^(1) 2^2 A> 1^2 4^2 1^1 0` |
| `fwp2fw_5` | ✅ | 1 | 16 777 216 | 177 | `0^inf 3^(1) 2^4 D> 1^2 4 1^1 2 0` |
| `fwp21_3` | ❌ | 0 | 402 558 | 3 | Reached only 3 node(s), ended naturally |
| `fwp21_4` | ✅ | 1 | 16 777 216 | 85 | `0^inf A\|C\|G> 3^4 0^3 1 0` |
| `fwp21_5` | ✅ | 1 | 16 777 216 | 210 | `0^inf 3^(1) 2^4 D> 1^2 4^1 2^1 0` |
| `fwp21fw_4` | ✅ | 1 | 16 777 216 | 72 | `1^9 G> 1^1 0` |
| `fwp22_4` | ✅ | 0 | 5 667 098 | 25 | `0^inf A\|C\|G> 3^2 0^2 1^1 2 0` |
| `fwp22_5` | ❌ | 1 | 16 777 216 | 120 | Budget exhausted, no match |
| `fwp22fw_4` | ✅ | 0 | 2 982 473 | 11 | `1^2 G> 1^2 0` |
| `fwp23_4` | ❌ | 0 | 5 040 451 | 19 | Reached only 19 node(s), ended naturally |
| `fwpw_4` | ❌ | 0 | 1 | 0 | Reached only 0 node(s), ended naturally |
| `fwpw_5` | ✅ | 1 | 16 777 216 | 68 | `0^inf 3^(1) 2^4 A> 1^4 4 2` |
| `fwpw_7` | ✅ | 1 | 16 777 216 | 80 | `0^inf 3^(5) 2^1 A> 1^1 4 2` |
| `fwpw_8` | ✅ | 1 | 16 777 216 | 66 | `0^inf 3^(13) 2^2 A> 1^2 4 2` |
| `dfwpw_5` | ✅ | 1 | 16 777 216 | 86 | `0^inf 3^(1) 2^23 A> 1^1 4 3 0` |
| `fwpw1_4` | ❌ | 1 | 16 777 216 | 67 | Budget exhausted, no match |
| `fwpw1_5a` | ❌ | 0 | 1 | 0 | Reached only 0 node(s), ended naturally |
| `fwpw1_5b` | ❌ | 1 | 16 777 216 | 61 | Budget exhausted, no match |
| `fwpw1_6` | ❌ | 1 | 16 777 216 | 59 | Budget exhausted, no match |
| `fwpw1_7` | ❌ | 1 | 16 777 216 | 293 | Budget exhausted, no match |
| `fwpw1_8` | ❌ | 1 | 16 777 216 | 83 | Budget exhausted, no match |
| `fwpw1fwpw_4` | ❌ | 1 | 16 777 216 | 48 | Budget exhausted, no match |
| `fwpw2_6` | ❌ | 1 | 16 777 216 | 53 | Budget exhausted, no match |
| `fe0_5_old` | ❌ | 1 | 16 777 216 | 58 | Budget exhausted, no match |
| `fe0_5` | ❌ | 1 | 16 777 216 | 99 | Budget exhausted, no match |
| `fe01_7` | ✅ | 1 | 16 777 216 | 83 | `1^1 B> 5 2^5 0` |
| `fe01_soc_7` | ❌ | 1 | 16 777 216 | 358 237 | Budget exhausted, no match |
| `few_5` | ❌ | 1 | 16 777 216 | 79 | Budget exhausted, no match |
| `fz0_5` | ❌ | 1 | 16 777 216 | 110 | Budget exhausted, no match |
| `fz0_6_17` | ❌ | 1 | 16 777 216 | 72 | Budget exhausted, no match |
| `fz0_6_16` | ❌ | 1 | 16 777 216 | 66 | Budget exhausted, no match |
| `fz0_7` | ❌ | 1 | 16 777 216 | 107 377 | Budget exhausted, no match |
| `fhco_5` | ❌ | 1 | 16 777 216 | 606 | Budget exhausted, no match |
| `fhco_7` | ❌ | 1 | 16 777 216 | 121 | Budget exhausted, no match |
| `fbho_5` | ❌ | 1 | 16 777 216 | 162 | Budget exhausted, no match |
| `fp0W3_6` | ❌ | 1 | 16 777 216 | 60 | Budget exhausted, no match |
| `fbo_7` | ❌ | 1 | 16 777 216 | 1 635 263 | Budget exhausted, no match |
| `fbo_7_new` | ❌ | 1 | 16 777 216 | 1 627 169 | Budget exhausted, no match |
| `mira_pabeeper36_bb11x5_core` | ❌ | 1 | 16 777 216 | 103 | Budget exhausted, no match |
| `mira_pabeeper28_bb7x6_core` | ❌ | 1 | 16 777 216 | 114 | Budget exhausted, no match |
| `mira_pabeeper29_bb6x6_core` | ✅ | 1 | 16 777 216 | 126 | `1^2 D> 1 4 0` |

**25 / 67 found the landmark** (`abort=1` means the budget ran out after the landmark was found, so the result may still be too small). The numbers are from a uniform re-measurement on 2026-12-08; the supplementary results of individual cores under a larger budget / more states are in their own sections.

> ⚠️ "❌ not reached within the budget" is **not** the same as "this core cannot produce this landmark". These cores have deeper construction phases that the DFS does not reach within the budget. Increasing `--budget` / `--cap`, adding `--states`, or switching to `--start cfg` may find them.

## Cores with no landmark found

| Core | What was observed | Suggested next attempt |
|---|---|---|
| `fw_3` | Reached only 1 node, ended naturally | `--states 6` (verified: it finds `1^3 A> 1`), `--symbols 4` (the txt says this is needed) |
| `dfw_4` | Halted after 3 steps (`abort=0`) | `--startstate B`, or `--start cfg` |
| `tfw_5` | Halted after 17 steps (`abort=0`) | `--startstate B`, or `--start cfg` |
| `fw1_4` | Reached only 1 node, ended naturally | Increase `--budget`, try `--states 6` |
| `fw1_6` | Reached only 1 node, ended naturally | `--states 4`, `--symbols 7` |
| `fw2_3` | Reached only 2 nodes, ended naturally | `--states 8`, increase `--budget` |
| `fw2_4` | Reached 54 nodes, ended naturally | Increase `--budget`, try `--states 7` |
| `fw2_6` | 156 nodes, budget exhausted | `--states 5` |
| `fw2_7` | Reached only 1 node, ended naturally (the 3-state / 7-symbol core) | `--start cfg --p 1 --q 1` (verified: the input configuration `0^inf 3^(1) 2^16 A> 1^3 4 5 6` is recognised at step 0), `--states 4` |
| `fwm2_3` | Reached only 3 nodes, ended naturally | `--start cfg --m 3 --k 2 --n 4` (verified: the input configuration `1^3 B> 2^2 1^4` is recognised at step 0) |
| `fwm21_3` | 115 nodes, budget exhausted (the landmark is `1^m B> 0 2^k 1^n 0 1^p 2`) | `--start cfg --p 1` (verified: the input configuration `1^1 B> 2^16 1^3` is recognised at step 0), increase `--states` / `--symbols` |
| `fwm21_4` | 88 nodes, budget exhausted | `--start cfg --m 3 --k 2 --n 4` (verified: the input configuration `1^3 B> 2^2 1^4` is recognised at step 0) |
| `fwm22_3` | 171 nodes, budget exhausted | `--start cfg --p 1 --q 1` (verified: the input configuration `1^1 B> 2^16 1^3` is recognised at step 0), `--states 13` |
| `fwp2_4` | 18 nodes, ended naturally | `--start cfg --n 3` (verified: the input configuration `0^inf A\|C\|G> 3^3 0^inf` is recognised at step 0), increase `--states` / `--symbols` (the txt says this is needed) |
| `fwp21_3` | 3 nodes, ended naturally (the 19-state core) | `--start cfg --n 2 --m 2 --k 1` (verified: the input configuration `1^2 P> 1` is recognised at step 0), increase `--states` / `--symbols` |
| `fwp22_5` | 120 nodes, budget exhausted (the 8-state `D`-head `f_(ω^2+2)` core) | Increase `--budget` / `--cap`; `--start cfg --k 1 --n 3 --p 1 --q 1 --r 1` (verified: the input configuration `0^inf 3^(1) 2^1 D> 1^3 4 2 1 4` is recognised at step 0) |
| `fwp23_4` | 19 nodes, ended naturally (with `--cap 200000 --budget 3e9` it still had not matched after 261 399 343 steps) | `--start cfg --n 1 --m 1 --k 1 --p 1` (verified: the input configuration `0^inf A\|C\|G> 3^1 0^2 1^1 2^1 3 0^inf` is recognised at step 0), increase `--budget` / `--cap` |
| `fwpw_4` | Halted after 1 step (`abort=0`, the 21-state core) | `--start cfg --k 1 --n 1` (verified: the input configuration `0^inf 3^(1) 2^1 A> 1^1 2` is recognised at step 0), increase `--budget` / `--cap` |
| `fwpw1_4` | 67 nodes, budget exhausted | `--start cfg --p 1 --k 1 --n 1` (verified: the input configuration `0^inf 3^(1) 2^1 I> 1^1 2` is recognised at step 0), increase `--budget` / `--cap` |
| `fwpw1_5a` | Halted after 1 step (`abort=0`) | `--startstate` with a state other than `A` (the txt says so explicitly); `--start cfg --k 2 --n 3 --m 1 --p 2` (verified: the input configuration `0^inf 3^(3) 2^2 A> 1^3 4 2^2` is recognised at step 0) |
| `fwpw1_5b` | 61 nodes, budget exhausted | `--start cfg --k 2 --n 3 --m 1 --p 2` (verified: the input configuration `0^inf 3^(3) 2^2 A> 1^3 4` is recognised at step 0), increase `--budget` / `--cap` |
| `fwpw1_6` | 59 nodes, budget exhausted | `--start cfg --k 2 --n 3 --m 1 --p 2` (verified: the input configuration `0^inf 3^(3) 2^2 A> 1^3 4 2^2 5` is recognised at step 0), increase `--budget` / `--cap` |
| `fwpw1_7` | 293 nodes, budget exhausted | `--start cfg --p 2 --k 2 --n 3 --m 1` (verified: the input configuration `0^inf 3^(3) 2^2 A> 1^3 4 2^2 5` is recognised at step 0), increase `--budget` / `--cap` |
| `fwpw1_8` | 83 nodes, budget exhausted | `--start cfg --p 2 --k 2 --n 3 --m 1` (verified: the input configuration `0^inf 3^(3) 2^2 A\|I> 1^3 4 2^2 5` is recognised at step 0), increase `--budget` / `--cap` |
| `fwpw1fwpw_4` | 48 nodes, budget exhausted | `--start cfg --k 2 --n 3 --m 1` (verified: the input configuration `0^inf 3^(3) 2^2 I> 1^3 2 1` is recognised at step 0), increase `--budget` / `--cap` |
| `fwpw2_6` | 53 nodes, budget exhausted | `--start cfg --q 1 --p 1 --k 2 --n 3 --m 1` (verified: the input configuration `0^inf 3^(3) 2^2 B> 1^3 4 2 5` is recognised at step 0), increase `--budget` / `--cap` |
| `fe0_5_old` | 58 nodes, budget exhausted (the 17-state version of `fe0_5`) | `--start cfg --m 1 --n 3` (verified: the input configuration `1^1 B> 2^2` is recognised at step 0), increase `--budget` / `--cap` |
| `fe0_5` | 99 nodes, budget exhausted (the 14-state version) | `--start cfg --m 2 --n 5` (verified: the input configuration `1^2 B> 2^4` is recognised at step 0), increase `--budget` / `--cap` |
| `fe01_soc_7` | 358 237 nodes, budget exhausted | `--start cfg --m 1 --n 1 --p 1` (verified: the input configuration `1^1 N> 5` is recognised at step 0), increase `--budget` / `--cap` |
| `few_5` | 79 nodes, budget exhausted | `--start cfg --m 1 --n 3` (verified: the input configuration `1^1 C> 3 2^3` is recognised at step 0), increase `--budget` / `--cap` |
| `fz0_5` | 110 nodes, budget exhausted (the 18-state core; with `--cap 200000 --budget 3e9` it still had not matched after 2 986 344 448 steps) | `--start cfg --n 3` (verified: the input configuration `1^3 N> 4 2 3 2^2` is recognised at step 0), increase `--budget` / `--cap` |
| `fz0_6_17` | 72 nodes, budget exhausted (the 17-state / 6-symbol variant of `fz0_5`) | `--start cfg --n 3` (verified: the input configuration `1^3 N> 4 2 3 2^2` is recognised at step 0), increase `--budget` / `--cap` |
| `fz0_6_16` | 66 nodes, budget exhausted (the 16-state / 6-symbol variant of `fz0_5`) | `--start cfg --n 3` (verified: the input configuration `1^3 N> 4 2 3 2^2` is recognised at step 0), increase `--budget` / `--cap` |
| `fz0_7` | 4 897 nodes, budget exhausted (the 15-state / 7-symbol variant with the shorter right-hand shape `4^2 5`) | `--start cfg --n 3` (verified: the input configuration `1^3 N> 4 5` is recognised at step 0), increase `--budget` / `--cap` |
| `fhco_5` | 606 nodes, budget exhausted (`f_(ψ_0(Ω^ω))`, 19 states / 5 symbols) | `--start cfg --n 3` (verified: the input configuration `1^3 N> 3 2 4 2^2` is recognised at step 0), increase `--budget` / `--cap` |
| `fbho_5` | 162 nodes, budget exhausted (`f_(ψ_0(Ω_2))`, 20 states / 5 symbols, same cfg as `fhco_5`) | `--start cfg --n 3` (verified: the input configuration `1^3 N> 3 2 4 2^2` is recognised at step 0), increase `--budget` / `--cap` |
| `fhco_7` | 121 nodes, budget exhausted (`f_(ψ_0(Ω^ω))`, 15 states / 7 symbols, landmark `1^m B> 2 5^n 0`) | `--start cfg --n 3 --m 2` (verified: the input configuration is recognised at step 0 and the search then finds `1^10 B> 5^2 2 5^2 2` after 16 284 steps), increase `--budget` / `--cap` |
| `fp0W3_6` | 60 nodes, budget exhausted (`f_(ψ_0(Ω_3))`, 23 states / 6 symbols) | `--start cfg --n 3` (verified: the input configuration is recognised at step 0 and the search then finds `1^7 M> 3 2 3 2^2` after 8 000 steps), increase `--budget` / `--cap` |
| `fbo_7` | 1 635 263 nodes, budget exhausted (`f_(ψ_0(Ω_ω))`, 25 states / 7 symbols) | `--start cfg --n 3` (verified: the input configuration is recognised at step 0 and the search then finds `1^6 N> 1 3 2 3` after 16 119 steps), increase `--budget` / `--cap` |
| `fbo_7_new` | 1 627 169 nodes, budget exhausted (the 24-state state-reduced version of `fbo_7`; it reaches the same landmark as `fbo_7`) | `--start cfg --n 3` (verified: the input configuration is recognised at step 0 and the search then finds `1^6 N> 1 3 2 3` after 16 119 steps, exactly as `fbo_7` does), increase `--budget` / `--cap` |
| `mira_pabeeper36_bb11x5_core` | 103 nodes, budget exhausted (Mira-Cult PA Beeper, 11 states / 5 symbols) | `--start cfg --n 3` (verified: the input configuration is recognised at step 0 and the landmark `1^3 C> 2^2` is already present there), increase `--budget` / `--cap` |
| `mira_pabeeper28_bb7x6_core` | 114 nodes, budget exhausted (Mira-Cult PA Beeper, 7 states / 6 symbols) | `--start cfg --n 3` (verified: the input configuration is recognised at step 0 and the search then finds `1^66 D> 2 5 2 5` after 7 646 steps), increase `--budget` / `--cap` |

## Cores with an example line

Three cores carry an optional `example` line in [bbcores_new.txt](../bbcores_new.txt): a concrete machine that contains the core (it fills in the cells the core leaves free). The **search ignores the example**; `./bbsearch --check` verifies it.

| Core | example | Alignment | Landmark (measured 2026-12-04) |
|---|---|---|---|
| `fw_4` | 3 states / 4 symbols | OK | reached `0^inf 3^(1) 2^16 A> 1^3 2` at step 241 |
| `few_5` | 18 states / 5 symbols | OK | reached `1^2 C> 1 3 2^3 0^inf` at step 69 |
| `fz0_5` | 18 states / 5 symbols | OK | reached `1^23 N> 4^2 2 3 2^2 0^inf` at step 645 |

> The example of `few_5` and `fz0_5` reaches a landmark that the **core** search does not find within the budget — that is expected: the example is a complete machine, so the DFS has nothing left to explore.

## Special core notes
### `fw3_4`

`fw3_4` was replaced; `bbcores_new.txt` now contains only:

- **`fw3_4`**: 7 states / 4 symbols, landmark `1^m F> 0^n 1^k 2^p 3` (`KIND_ONES`), importance `p > k > n > m`

The old 8-state version (once named `fw3_4_old`, landmark `0^inf 3^(2m+1) 2^k A|E> 1^n 2 1^p 0^q 1^r 2`) has been removed from `bbcores_new.txt` and is no longer built into the code.

### `fw1_3` — the `f_(ω+1)` core whose head cell is the first cell of the `1^n` run

Landmark `1^m F> 1^n 2`:

- The head state is fixed to `F`; the head cell is the **first cell** of the `1^n` run (the notation convention "the segment after the marker starts at the head cell")
- The `1^m` to the left of the head and the `1^n` run are **the same run of `1`s**: `m` cells of `1` immediately to the left of the head, and `n` cells of `1` counted from the head cell rightwards (the `n` count includes the head cell) — the same convention as `fwp21fw_4` / `fwp22fw_4` (`1^n G> 1^m 0`), only with the roles of the two counters swapped
- The trailing `2` is a fixed single-cell segment (`right[1]` = `{2,1,-1,-1}`); the cfg does not end with `BLANK`, so by the **last-segment rule** it means "≥1 cell"
- Importance is `n > m` → slot order `{ SLOT_N, SLOT_M }`
- This core replaces the old `fw1_3a` / `fw1_3b` pair, whose head cell was a blank run (`0^n`) followed by a `1` sentinel (`1^m F> 0^n 1`)

In practice: under the default budget the blank-tape search finds `1^22 F> 1^3 2` (steps=16 777 216 / nodes=159 — the budget ran out, so the result may still be too small); `--start cfg --n 3 --m 2` recognises the input configuration at step 0 (the loose-mode print shows `1^2 F> 1^2 2`, because the printed right-hand shape starts **after** the head cell).

### `fwm2_3` / `fwm21_3` / `fwm21_4` / `fwm22_3` — the `KIND_ONES` cores whose head cell is a blank cell

Landmarks `1^m B> 0 2^k 1^n 0` (`fwm2_3`), `1^m B> 0 2^k 1^n 0 1^p 2` (`fwm21_3`), `1^m B> 0 2^k 1^n 0^p 3` (`fwm21_4`), `1^m B> 0 2^k 1^n 0 1^p 2^q 0` (`fwm22_3`):

- The head state is `B` (neither `A` nor `F`)
- The head cell is **exactly one** blank cell, not a counter segment (`0^1` is fixed)
- All counters are on the right: `2^k` and `1^n`; `fwm21_4` also has a `0^p` segment (counted into slot `p`), `fwm21_3` / `fwm22_3` instead have a **fixed** blank cell (`0^1`) followed by the counter `1^p`
- The trailing segment follows the **last-segment rule** when the cfg does not end with `BLANK`: `fwm21_3`'s `2` and `fwm21_4`'s `3` mean "≥1 cell", while `fwm22_3` ends with `BLANK` (so the whole right side after the `2^q` run must be blank)
- Importance: `fwm2_3` is `k > n > m`; `fwm21_3` / `fwm21_4` are `p > k > n > m`; `fwm22_3` is `q > p > k > n > m`

The zero segment has a fixed length of 1 for these four cores, so `right[0]` is `{0,1,1,-1}` (symbol 0, a fixed single cell, no slot), and the `0^p` segment is recorded separately by `SLOT_P` in `sp.right[]`. `fwm2_3`'s cfg ends with an explicit `0^1`, so it carries an extra blank sentinel `{0,1,1,-1}` at the end (only that one cell is checked for being blank). `fwm22_3`'s `right[]` is `{0,1,1,-1}`, `{2,1,-1,SLOT_K}`, `{1,1,-1,SLOT_N}`, `{0,1,1,-1}`, `{1,1,-1,SLOT_P}`, `{2,1,-1,SLOT_Q}` with `termBlank` true.

### `fwp2_4` — the core that uses `KIND_THREE`

Landmark `0^inf A|C|G> 3^n 0`:

- The head cell is the first cell of the `3^n` run and **the whole tape except that run of `3`s is blank** (`0^inf` on the left, `0^inf` on the right)
- The counter is the length of that run of `3`s, `n >= 3`; the txt's `slot` line has only one counter
- The head may be in state `A`, `C` or `G` (all three have the transition `3LG` on symbol `3`, i.e. write `3` back and move left)
- `--start cfg` puts `n` cells of `3` under the head (`n` at least 3), and the start state is the lowest landmark-allowed state (`A`)

This is `KIND_THREE` in `bbsearch.cpp`; the difference from `KIND_BCFG` / `KIND_ONES` is that the counter segment sits right under the head and there is no structure on the left at all.

In practice: `fwp2_4` reaches only 18 nodes from a blank tape (the txt says the state / symbol count must be increased); `--start cfg --n 3` recognises the input configuration `0^inf A|C|G> 3^3 0^inf` at step 0.

The other three multi-segment `KIND_THREE` cores are `fwp21_4`, `fwp22_4` and `fwp23_4` (see below).

### `fwp21_4` — the multi-segment variant of `KIND_THREE`

Landmark `0^inf A|C|G> 3^m 0^n 1`:

- The head can be in state `A`, `C` or `G`; the head cell is still the first cell of the `3^m` run and everything to the left must be blank
- On the right, after `3^m` comes a `0^n` segment (the second counter), then **exactly one** sentinel cell (`1`), and after the sentinel everything must be blank
- Importance is `n > m` → slot order `{ SLOT_N, SLOT_M }`
- In the txt the sentinel is written as a bare symbol (a single symbol with no exponent at the end); by the notation rules it is an anchor, not a counter

The matching logic of `KIND_THREE` (`noteCfgThree()`) already counts segment by segment according to `right[]`, so this core **needs no new kind**: it is enough to configure the right side as three segments in the txt's `cfg` line: `{3,1,-1,SLOT_M}`, `{0,<n minimum>,-1,SLOT_N}`, `{1,1,1,-1}`. The minimum of `n` comes from the `slot` line (`fwp21_4` is `n>=2` → `{0,2,...}`).

> Note: the template printed by `--cores` shows one extra `0` after the sentinel; that is the terminating blank cell required by `termBlank`, not part of the landmark.

In practice: the default budget `--cap 3000 --budget 3e6` finds `0^inf A|C|G> 3^4 0^3 1 0` (16 777 216 steps / 85 nodes — the budget ran out, so the result may still be too small); `--start cfg --m 1 --n 2 --k 1` recognises the input configuration at step 0 (loose-mode print `0^inf A|C|G> 3^1 0^2 1 0^inf`).

### `fw_3` — a `KIND_ONES` core whose head cell is the symbol `1`

Landmark `1^n A> 1 0`:

- The head state is fixed to `A` (`fw_3`'s state `A` has the transition `1LE` on symbol `1`, i.e. write `1` back and turn left — the same "turn left into the counter" feature as `fw_4`'s `3LB` and `fw2_3`'s `0LE`)
- The head cell is **one `1`** (a sentinel); the `n` cells of `1` immediately to its left are the counter (`n >= 1`), and everything further left must be blank
- To the right of the head cell is **exactly one blank cell** (`right[1]` = `{0,1,1,-1}`), treated as a sentinel: only that one cell is checked for being blank, and the blank region after it does not count towards the length
- The txt's `slot` line has only one counter → importance is `n`
- It is also `KIND_ONES` (the "a run of `1^m` on the left" shape): the only difference from the `fw1_3` family is that the counter segment is on the **left** of the head, not under the head cell

`fw_3` **cannot** produce this shape on a blank tape with 5 states: both transitions into state `A` (`A`'s `1LE` and `D`'s `1RC`) write `2`, so while the machine runs, whenever the head is in state `A` the head cell is a `2` and can never be a `1`. Therefore `1^n A> 1` only holds in the **input configuration** (step 0); the txt explicitly says "Please increase state or symbol count to search!". In practice, `--states 6 --cap 1e7 --budget 3e8` finds `1^1` / `1^2` / `1^3 A> 1` (that run was aborted manually before reaching the budget limit), because the extra states give the DFS the chance to construct a machine that moves a `1` into `A`.

### `fe0_5` / `fe0_5_old` — a `KIND_ONES` core whose head cell is on the `2^n` segment

Landmark `1^m B> 2^n 0^inf`:

- The head state is fixed to `B` (`fe0_5`'s state `B` has the transition `2LC` on symbol `2`, i.e. write `2` back and turn left)
- The head cell is the **first cell** of the `2^n` run — the notation convention is "the segment after the marker starts at the head cell", consistent with `1^n A> 1 0` (`fw_3`) and `0^inf A|C|G> 3^n 0^inf` (`KIND_THREE`)
- The head has `m` cells of `1` **immediately to its left** (`m >= 1`), and everything further left must be blank; everything after the `2^n` run must be blank too
- `n` is the length of the `2^n` run (`n >= 3`), importance is `n > m` → slot order `{ SLOT_N, SLOT_M }`
- It is also `KIND_ONES`: the difference from `KIND_THREE` is that the left side is not blank but a run of `1^m` (`m` is the second counter); `right[]` needs only one segment `{2,3,-1,SLOT_N}`

Both blocks have the **same** cfg and slot lines; they differ only in the transition table:

- `fe0_5_old` — 17 states / 5 symbols, the original Wythagoras BB(19,5) champion core (68 non-halt transitions)
- `fe0_5` — 14 states / 5 symbols, the shorter variant

`fe0_5_old` has 17 states (A..Q), exceeding the original `MAXST` of 16, so `MAXST` was raised to **25** (A..Y are ordinary states, `'Z'` is the halt marker and does not count as a state).

In practice: `--start cfg --m 2 --n 5` recognises the input configuration `1^2 B> 2^4` at step 0; starting from a blank tape the landmark was not reached within a 3e9 step budget (`abort=1`), which is **insufficient budget** rather than the core not producing the shape. Under the uniform re-measurement of 2026-12-04 the default budget exhausts after 99 nodes (`fe0_5`) and 58 nodes (`fe0_5_old`).

### `fwp21fw_4` / `fwp22fw_4` — `KIND_ONES` cores whose head cell is the first cell of the `1^m` segment

Landmark `1^n G> 1^m 0`:

- The head state is fixed to `G`, and the head cell is the **first cell** of the `1^m` run (the same notation convention as the `2^n` run of `fe0_5`)
- The head has `n` cells of `1` **immediately to its left** (`n >= 2`), and everything further left must be blank — this run of `1^n` is the counter being decremented: `G`'s transition on symbol `1` is `1LH` (write `1` back and turn left into `H`), and `H` then rewrites the `1`s to the left one by one into `2` (`2LH`)
- `right[]` is `{1,1,-1,SLOT_M}` plus a **single-cell** blank sentinel `{0,1,1,-1}` — the txt's input configuration is written `1^n G> 1^m 0`, and that `0` is that cell
- Importance is `n > m` → slot order `{ SLOT_N, SLOT_M }`

> Notationally, `1^n` and `1^m` are **the same run of `1`s**: the head cell lies inside it, with `n` cells of `1` to the left of the head and `m` cells of `1` from the head cell rightwards. So the count of `m` is "the number of `1`s counted from the head cell to the right (including the head cell)".

In practice: `fwp21fw_4` finds `1^9 G> 1^1 0` under the default budget (also `1^9 G> 1^1 0` with 13 states / 5 symbols and a 2e9 step budget; `--start cfg --n 3 --m 3` recognises the input configuration at step 0, loose-mode print `1^3 G> 1^2`); `fwp22fw_4` finds `1^2 G> 1^2 0` already under the default budget (`--start cfg --n 3 --m 2` recognises the input configuration at step 0, loose-mode print `1^3 G> 1`).

### `fwp22_4` — the three-counter variant of `KIND_THREE`

Landmark `0^inf A|C|G> 3^m 0^n 1^k 2`:

- The head can be in state `A`, `C` or `G`; the head cell is the first cell of the `3^m` run, everything to the left must be blank, and everything after the `2` must be blank too (`termBlank`)
- Three counter segments on the right — `3^m` (slot `m`), `0^n` (slot `n`, `n >= 2`), `1^k` (slot `k`) — and finally **exactly one** `2`: `{3,1,-1,SLOT_M}`, `{0,2,-1,SLOT_N}`, `{1,1,-1,SLOT_K}`, `{2,1,1,-1}`
- Importance is `k > n > m` → slot order `{ SLOT_K, SLOT_N, SLOT_M }`

In practice: the default budget `--cap 3000 --budget 3e6` finds `0^inf A|C|G> 3^2 0^2 1^1 2 0^inf` (at step 13); `--start cfg --m 1 --n 2 --k 1` recognises the input configuration at step 0 (loose-mode print `0^inf A|C|G> 3^1 0^2 1^1 2 0^inf`).

### `fwp22_5` — the `f_(ω^2+2)` core with the head in state `D`

Landmark `0^inf 3^(2m+1) 2^k D> 1^n 4^p 2 1^q 4^r 0`:

- The head is in state `D`, and the head cell is the first cell of the `1^n` run; to its left are `2^k` and then `3^(2m+1)`, and further left everything is blank — the standard `KIND_BCFG` left-hand structure
- The txt's cfg reads `BCFG(D) 4^p 2^1 1^q 4^r BLANK`: the right side is the counter `4^p` (slot `p`), a **fixed** single `2`, the counter `1^q` (slot `q`) and the counter `4^r` (slot `r`); `termBlank` is true, so the whole right side after the last `4` must be blank
- The cfg has **no** `5^r` prefix, so the `r` of the `slot` line (`r q p k n m`) means the right-hand counter `r` (`SLOT_R`), not `r5`
- Importance is `r > q > p > k > n > m` → slot order `{ SLOT_R, SLOT_Q, SLOT_P, SLOT_K, SLOT_N, SLOT_M }`
- The core is 8 states / 5 symbols
- ⚠️ The txt's comment line above the block still describes the older shape (`0^inf 3^(2m+1) 2^k D> 1^n 4^p 2^q 0^inf`, `importance: q > p > k > n > m`); the `cfg` / `slot` lines are the authoritative ones — the program prints `r > q > p > k > n > m`

In practice: the default budget is not enough — the search exhausts the budget after 120 nodes without a match. `--start cfg --k 1 --n 3 --p 1 --q 1 --r 1` recognises the input configuration `0^inf 3^(1) 2^1 D> 1^3 4 2 1 4` at step 0.

### `fwp21_5` — the `f_(ω^2+1)` core with the head in state `D`

Landmark `0^inf 3^(2m+1) 2^k D> 1^n 4^p 2^q 0`:

- The head is in state `D`; the left-hand structure is the standard `KIND_BCFG` one (`0^inf 3^(2m+1) 2^k` left of the head, the head cell is the first cell of the `1^n` run)
- The txt's cfg reads `BCFG(D) 4^p 2^q BLANK`: the right side is the counter `4^p` (slot `p`) and the counter `2^q` (slot `q`); `termBlank` is true
- Importance is `q > p > k > n > m` → slot order `{ SLOT_Q, SLOT_P, SLOT_K, SLOT_N, SLOT_M }`
- The core is 7 states / 5 symbols

In practice: the default budget finds `0^inf 3^(1) 2^4 D> 1^2 4^1 2^1 0` (steps=16 777 216 / nodes=210 — the budget ran out, so the result may still be too small); `--start cfg --k 1 --n 3 --p 1 --q 1` recognises the input configuration `0^inf 3^(1) 2^1 D> 1^3 4 2` at step 0.

### `fwp2_5` — the `f_(ω^2)` core with the head in state `D`

Landmark `0^inf 3^(2m+1) 2^k D> 1^n 4^q 1^p 0`:

- The head is in state `D`; the left-hand structure is the standard `KIND_BCFG` one
- The txt's cfg reads `BCFG(D) 4^q 1^p BLANK`: the right side is the counter `4^q` (slot `q`) and the counter `1^p` (slot `p`, `p >= 1`); `termBlank` is true
- Importance is `q > p > k > n > m` → slot order `{ SLOT_Q, SLOT_P, SLOT_K, SLOT_N, SLOT_M }`
- The core is 6 states / 5 symbols (from the ctpoyo BB(6,5) champion)

In practice: the default budget finds `0^inf 3^(1) 2^4 D> 1^2 4^1 1^3 0` (steps=16 777 216 / nodes=224 — the budget ran out); `--start cfg --k 1 --n 3 --p 1 --q 1` recognises the input configuration `0^inf 3^(1) 2^1 D> 1^3 4 1` at step 0.

### `fwp2fw_5` — the `f_(ω^2)+f_(ω+1)` core with the head in state `D`

Landmark `0^inf 3^(2m+1) 2^k D> 1^n 4 1^p 2 0`:

- The head is in state `D`; the left-hand structure is the standard `KIND_BCFG` one
- The txt's cfg reads `BCFG(D) 4^1 1^p 2^1 BLANK`: a **fixed** single `4`, the counter `1^p` (slot `p`) and a **fixed** single `2`; `termBlank` is true
- Importance is `p > k > n > m` → slot order `{ SLOT_P, SLOT_K, SLOT_N, SLOT_M }`
- The core is 6 states / 5 symbols
- ⚠️ The txt's comment line above the block calls the core `fwp2fw1_5`; the block's `name` line — the authoritative one — is `fwp2fw_5`

In practice: the default budget finds `0^inf 3^(1) 2^4 D> 1^2 4 1^1 2 0` (steps=16 777 216 / nodes=177 — the budget ran out); `--start cfg --k 1 --n 3 --p 1` recognises the input configuration `0^inf 3^(1) 2^1 D> 1^3 4 1 2` at step 0.

### `fwp23_4` — the four-counter variant of `KIND_THREE`

Landmark `0^inf A|C|G> 3^m 0^n 1^k 2^p 3`:

- The head can be in state `A`, `C` or `G`; the head cell is the first cell of the `3^m` run, everything to the left must be blank, and everything after the trailing `3` must be blank too (`termBlank`)
- Four counter segments on the right — `3^m` (slot `m`), `0^n` (slot `n`, `n >= 2`), `1^k` (slot `k`), `2^p` (slot `p`) — and finally **exactly one** `3`: `{3,1,-1,SLOT_M}`, `{0,2,-1,SLOT_N}`, `{1,1,-1,SLOT_K}`, `{2,1,-1,SLOT_P}`, `{3,1,1,-1}`
- Importance is `p > k > n > m` → slot order `{ SLOT_P, SLOT_K, SLOT_N, SLOT_M }`

In practice: `--start cfg --m 1 --n 2 --k 1 --p 1` recognises the input configuration `0^inf A|C|G> 3^1 0^2 1^1 2^1 3 0^inf` at step 0; starting from a blank tape it did not match under `--cap 3000 --budget 3e6` (19 nodes, ended naturally), nor under `--cap 200000 --budget 3e9` (still no match after 261 399 343 steps), nor with `--states 13`, nor with `--symbols 5`.

### `fwpw_5` — `KIND_BCFG` with two fixed right-hand segments

Landmark `0^inf 3^(2m+1) 2^k A> 1^n 4 2`:

- The head state is fixed to `A`, and the head cell is the first cell of the `1^n` run; to its left are `2^k` and then `3^(2m+1)`, and further left everything is blank
- The txt's `cfg` reads `BCFG(A) 4^1 2^1`; neither symbol has an exponent, so the right side is two fixed segments: `{4,1,1,-1}` and `{2,1,-1,-1}` — the trailing `2` follows the **last-segment rule** and means "≥1 cell", not exactly one cell
- `termBlank` is false — no blank is required after the `2`, so cells after the `2` still count as a match
- Importance is `k > n > m` → slot order `{ SLOT_K, SLOT_N, SLOT_M }`

In practice: `--censusL` (with a 3e6 step budget) observed configurations whose left side complies and whose right side is `4 2 …` (e.g. `3^1 2^3 | 4 2 1^2`), confirming that these two fixed segments match the shapes the machine actually produces; the blank-tape search finds `0^inf 3^(1) 2^4 A> 1^4 4 2` under the default budget (`--cap 3000 --budget 3e6`) and `0^inf 3^(1) 2^4 A> 1^2 4 2` under `--cap 200000 --budget 3e7`.

### `dfwpw_5` — `KIND_BCFG` whose second right-hand segment is `3`

Landmark `0^inf 3^(2m+1) 2^k A> 1^n 4 3 0`:

- The head state is fixed to `A`, and the head cell is the first cell of the `1^n` run; to its left are `2^k` and then `3^(2m+1)`, and further left everything is blank
- The txt's `cfg` reads `BCFG(A) 4^1 3^1 BLANK`; the right side is two fixed segments of **exactly one cell each**: `{4,1,1,-1}` and `{3,1,1,-1}`
- `termBlank` is true — after the `3` the **whole right side** must be blank (the `BLANK` in the txt): checking a single cell is not enough, and `4 3 0 1` (writing `1` one cell after the `3`) is a different configuration and does not count as `4 3 0 0`. **Note**: you must not add an explicit `0^1` segment instead of `BLANK` — the `KIND_BCFG` matching branch counts the number of consecutive blank cells (far more than 1), so it would never match
- Importance is `k > n > m` → slot order `{ SLOT_K, SLOT_N, SLOT_M }`

In practice: the blank-tape search finds `0^inf 3^(1) 2^23 A> 1^1 4 3 0^inf` under the default budget (`--cap 3000 --budget 3e6`, steps=16 777 216 / nodes=86), `0^inf 3^(27) 2^1 A> 1^2 4 3 0^inf` under `--cap 20000 --budget 2e7` (steps=33 554 432 / nodes=30), and `0^inf 3^(1) 2^23 A> 1^1 4 3 0^inf` under `--cap 200000 --budget 3e9` (steps=3 003 121 664 / nodes=211); `--start cfg --k 3 --n 1 --m 0` recognises the input configuration `0^inf 3^(1) 2^3 A> 1^1 4 3` at step 0. The cells `H0` / `K0` in the core are FREE; completing them with `--fix H0=3RJ,K0=3LI` turns the core into a full Turing machine, from which `0^inf 3^(1) 2^3 A> 1^1 4 3 0^inf` is reachable from a blank tape.

**Different FREE completions of the same core produce different right-hand shapes**: another machine, `--fix B4=1LJ,H0=0LI,J0=4RB` (a different choice for the three cells `B4` / `H0` / `J0`), reaches `B(4,1,0) 4 3 0 1` — a `1` written one cell after the `3`, so that is not `4 3 0 0`; since 2026-11-15 the tool no longer treats it as a landmark (`termBlank` now scans the whole right side instead of checking only the first cell).

### `fwpw1_5a` / `fwpw1_5b` / `fwpw1_6` — the three `f_(ω^ω+1)` variants

Landmarks `0^inf 3^(2m+1) 2^k A> 1^n 4 2^p 0` (`fwpw1_5a`), `0^inf 3^(2m+1) 2^k A> 1^n 4 0^p 2` (`fwpw1_5b`), `0^inf 3^(2m+1) 2^k A> 1^n 4 2^p 5` (`fwpw1_6`):

- The head state is fixed to `A`, and the head cell is the first cell of the `1^n` run; to its left are `2^k` and then `3^(2m+1)`, and further left everything is blank
- All three have the same left-hand structure and the same single-cell `4` on the right; they differ in the middle segment:
  - `fwpw1_5a`: the counter `2^p` (`p >= 1`), followed by the blank tail — `{4,1,1,-1}`, `{2,1,-1,SLOT_P}`, `termBlank` true (the txt reads `BCFG(A) 4^1 2^p BLANK`)
  - `fwpw1_5b`: the counter `0^p` (a run of blanks, `p >= 1`) followed by a fixed `2` — `{4,1,1,-1}`, `{0,1,-1,SLOT_P}`, `{2,1,-1,-1}`; the trailing `2` follows the **last-segment rule** and means "≥1 cell"; `termBlank` is false
  - `fwpw1_6`: the counter `2^p` followed by a fixed `5` — `{4,1,1,-1}`, `{2,1,-1,SLOT_P}`, `{5,1,-1,-1}`; the trailing `5` also follows the **last-segment rule**; `termBlank` is false
- Importance is `p > k > n > m` → slot order `{ SLOT_P, SLOT_K, SLOT_N, SLOT_M }`
- The txt's comment for `fwpw1_5a` says "Please use other start state instead of A" — starting in state `A` halts the machine immediately (measured: 1 step, 0 nodes), so this core needs `--startstate` with a different state

The old `fwpw1_5` (14 states / 5 symbols, landmark `0^inf 3^(2m+1) 2^k A> 1^n 4 2^p 0`) has been replaced by these three blocks; the txt no longer contains a core named `fwpw1_5`.

In practice: none of the three reaches its landmark from a blank tape under the default budget (`fwpw1_5a` halts after 1 step, `fwpw1_5b` and `fwpw1_6` exhaust the budget after 61 / 59 nodes). `--start cfg --k 2 --n 3 --m 1 --p 2` recognises the input configuration of each at step 0: `0^inf 3^(3) 2^2 A> 1^3 4 2^2` (`fwpw1_5a`), `0^inf 3^(3) 2^2 A> 1^3 4` (`fwpw1_5b` — its `0^p` segment is a run of blanks and therefore invisible) and `0^inf 3^(3) 2^2 A> 1^3 4 2^2 5` (`fwpw1_6`). For `fwpw1_5a` a different start state than `A` is required, as the txt says: `--startstate B` makes the machine run (16 777 216 steps / 71 nodes) but the landmark is still not reached.

### `fw1_4` / `fw2_4` / `fw2_5` — the `KIND_BCFG` cores whose head is in state `B`

Landmarks `0^inf 3^(2m+1) 2^k B> 1^n 2^p 0` (`fw1_4`), `0^inf 3^(2m+1) 2^k B> 1^n 2^p 0^q 1` (`fw2_4`), `0^inf 3^(2m+1) 2^k B> 1^n 2^p 4^q 0` (`fw2_5`):

- The head state is fixed to `B`, not `A` — these three cores belong to the `B'(k, n, m) …` family (`B'` means "the head is in state B"), which differs from `fw_4`'s `B(k, n, m) …` family (head in `A`)
- The left-hand structure is exactly the same as `fw_4`'s: `3^(2m+1)` leftmost, `2^k` adjacent to the head, everything further left blank
- `fw1_4`'s right side has only a counter segment `2^p` (`p >= 1`): `{2,1,-1,SLOT_P}`; the trailing blank is covered by `termBlank` (the txt reads `BCFG(B) 2^p BLANK`, with no explicit blank segment)
- `fw2_4`'s right side is the counter `2^p`, the counter `0^q` (`q >= 1`) and one `1` segment: `{2,1,-1,SLOT_P}`, `{0,1,-1,SLOT_Q}`, `{1,1,-1,-1}` (the trailing segment follows the **last-segment rule** and means "≥1 cell"); `termBlank` is false, so nothing is required after the `1`
- `fw2_5`'s right side is the counter `2^p` and the counter `4^q` (`q >= 1`): `{2,1,-1,SLOT_P}`, `{4,1,-1,SLOT_Q}`, with `termBlank` true (the trailing blank cell is handled by the fallback)
- Importance: `fw1_4` is `p > k > n > m`, `fw2_4` and `fw2_5` are `q > p > k > n > m`

In practice: neither `fw1_4` nor `fw2_4` reached the landmark from a blank tape under the default budget (`fw1_4` reached only 1 node, `fw2_4` only 54 nodes, both ending naturally), and `fw1_4` still did not reach it under `--cap 200000 --budget 3e9`; with `--start cfg --k 1 --n 3 --m 1 --p 1` both recognise the input configuration `0^inf 3^(3) 2^1 B> 1^3 2` at step 0. `fw2_5` finds the landmark already under the default budget, with the maximum configuration `0^inf 3^(1) 2^1 B> 1^3 2^2 4^3 0^inf`; `--start cfg --k 1 --n 3 --m 1 --p 1 --q 1` recognises the input configuration `0^inf 3^(3) 2^1 B> 1^3 2 4` at step 0.

### `fw1fw_4` — the `f_(ω+1)+f_ω` machine

Landmark `0^inf 3^(2m+1) 2^k A> 1^n 0^inf`:

- The head state is fixed to `A`; the left-hand structure is the same as `fw_4`'s, and the right side is **exactly one blank cell** (a sentinel): `right[]` is empty and the trailing blank is covered by `termBlank`
- The cfg reads `BCFG(A) BLANK`; the core has 5 states / 4 symbols
- Importance is `k > n > m` → slot order `{ SLOT_K, SLOT_N, SLOT_M }`
- The txt notes: the machine itself reaches the `B(5, 1, 0) 0^inf` configuration, so verification **starts in state `A`**; searching based on it requires more states and the start state set to `F`

In practice: under the default budget `--cap 3000 --budget 3e6` `fw1fw_4` immediately finds `0^inf 3^(1) 2^5 A> 1^1 0^inf` (3000 steps / 0 nodes — the search hit `--cap` on the first branch).

### `fwm2_5` — the `f_(ω*2)` core whose head is in state `D`

Landmark `0^inf 3^(2m+1) 2^k D> 1^n 4 3^p 4 0`:

- The head state is fixed to `D` — a head state next to `A` (`fw_4`'s `B(k, n, m) …`) and `B` (`fw1_4` / `fw2_4` / `fw2_5`'s `B'(k, n, m) …`)
- The txt's cfg reads `BCFG(D) 4^1 3^p 4^1 BLANK`: the right side is a **fixed** single `4`, the counter `3^p` (slot `p`) and another **fixed** single `4`; `termBlank` is true, so the whole right side after the last `4` must be blank
- Importance is `p > k > n > m` → slot order `{ SLOT_P, SLOT_K, SLOT_N, SLOT_M }`
- The core has 5 states / 5 symbols (from the ctpoyo BB(5,5) champion); it replaces the previous 6-state `fwm2_5`, whose cfg was `BCFG(D) BLANK` (no right-hand segment)
- ⚠️ The txt's comment line above the block still reads `importance: k > n > m`, but the `slot` line (`p k n m`) is the authoritative one — the program prints `p > k > n > m`

In practice: the blank-tape search finds `0^inf 3^(1) 2^1 D> 1^2 4 3^6 4 0` under the default budget (steps=16 777 216 / nodes=141 — the budget ran out, so the result may still be too small); `--start cfg --k 1 --n 3 --p 1` recognises the input configuration `0^inf 3^(1) 2^1 D> 1^3 4 3 4` at step 0.

### `fw2_7` — the `f_(ω+2)` core with the two extra counters

Landmark `0^inf 3^(2m+1) 2^k A> 1^n 4 5^p 6^q 0`:

- It keeps the standard left-hand structure `0^inf 3^(2m+1) 2^k` and puts the head on the first cell of the `1^n` run
- The cfg reads `BCFG(A) 4^1 5^p 6^q BLANK`: a **fixed** single `4`, the counter `5^p`, the counter `6^q`, then the whole right side must be blank (`termBlank`)
- Importance is `q > p > k > n > m` → slot order `{ SLOT_Q, SLOT_P, SLOT_K, SLOT_N, SLOT_M }`
- The core has 3 states / 7 symbols

In practice: the blank-tape search reaches only 1 node and ends naturally, so no landmark is found; `--start cfg --p 1 --q 1` recognises the input configuration `0^inf 3^(1) 2^16 A> 1^3 4 5 6` at step 0.

### How trailing blanks are written (`termBlank`)

The txt has two spellings for a trailing blank:

- `BLANK` — after the last segment the whole right side must be blank, corresponding to `sp.termBlank = true` (e.g. `fw1_4`'s `BCFG(B) 2^p BLANK`)
- an explicit `0` segment — only that one cell is checked for being blank (a sentinel), and nothing is required after it (e.g. `fw_3`'s `1^n A> 1^1 0^1`, `fwm2_3`'s `1^m B> 0 2^k 1^n 0^1`)

The template printed by `--cores` always shows the trailing blank as `0` (`0^inf` when `termBlank` is true). This differs from the literal spelling in the txt but does not affect matching: one extra blank cell still satisfies the "the last cell is blank" check.

### The left-hand `5^r` segment (slot `r5`)

The core list can express a run of `5`s on the **left** of the `3` run with a `5^r` prefix on the `cfg` line (e.g. `5^r BCFG(A) 2^1`). That `r` corresponds to slot `r5` (`SLOT_R5`), which is a **different slot** from the `r` of a right-hand counter segment (`SLOT_R`, e.g. `fwp22_5`'s `4^r`). In `bbcores_new.txt` both are written as `r` and are disambiguated by context: the parser maps `r` to `r5` only when the cfg carries a `5^r` prefix.

> No core in the current list uses the left-hand `5^r` form any more, so the `r5` slot is currently unused; `fwp22_5` is the only core that uses the `r` slot (`SLOT_R`). The `s` slot (`SLOT_S`) is likewise unused at present.

### `fwp2_3` / `fwp21_3` — the `KIND_ONES` cores whose head is in state `P`

Landmarks `1^n P> 1^m 0` (`fwp2_3`) and `1^n P> 1^m 0 1^k 0` (`fwp21_3`):

- Both are `KIND_ONES` cores with the head state fixed to `P` — a head state of its own, next to `F` (`fw1_3`), `G` (`fwp21fw_4`), `B` (`fwm2_3`), `C` (`few_5`) and `N` (`fe01_soc_7`)
- The head cell is the **first cell** of the `1^m` segment: `n` cells of `1` lie to the left of the head and `m` cells of `1` run from the head cell rightwards, so both sides are **the same run of `1`s** (the notation convention of `fwp21fw_4` / `fwp22fw_4` / `fw1_3`)
- `fwp2_3`'s cfg is `1^n P> 1^m BLANK` — after the `1^m` run the whole right side must be blank (`termBlank`); `n >= 2`, `m >= 2`, importance `n > m`
- `fwp21_3`'s cfg is `1^n P> 1^m 0^2 1^k BLANK` — two blank cells, then the counter `1^k`, then blank; importance `k > n > m`
- `fwp2_3` is a 16-state / 3-symbol core, `fwp21_3` a 19-state / 3-symbol one

In practice: `fwp2_3` reaches its landmark under the default budget (maximum `1^2 P> 1^2 0^inf`, 132 nodes); `fwp21_3` reaches only 3 nodes from a blank tape and ends naturally.

### `fe01_7` / `fe01_soc_7` — the `f_(ε0+1)` cores

These are `KIND_ONES` cores with the head cell on the **first cell of a right-hand segment**:

| Core | cfg | Landmark | Importance |
|---|---|---|---|
| `fe01_7` | `1^n B> 5^1 2^m BLANK` | `1^n B> 5 2^m 0` | `n > m` |
| `fe01_soc_7` | `1^m N> 1^n 5^p BLANK` | `1^m N> 1^n 5^p 0` | `n > m > p` |

- The head state is `B` (`fe01_7`) or `N` (`fe01_soc_7`)
- `fe01_7` puts the head on the first cell of a **fixed single** `5` — the only fixed-symbol head cell among the `f_(ε0+1)` cores
- `fe01_soc_7` is the "shift overflow counter" core: the head is in `N`, the head cell is the first cell of the `1^n` run (with `m` cells of `1` to its left) and `5^p` is the third counter (`p >= 0`)
- The trailing blank is spelled `BLANK` in every case, so `termBlank` is true and the whole right side after the last segment must be blank

In practice: only `fe01_7` reaches its landmark under the default budget (maximum `1^1 B> 5 2^5 0^inf`, 83 nodes); `fe01_soc_7` gets far into the tree (358 237 nodes) but still exhausts the budget.

### `few_5` — the `f_(ε_ω)` core whose head is in state `C`

Landmark `1^m C> 1 3 2^n 0^inf`:

- The head state is fixed to `C`, a head state of its own next to `F` (`fw1_3`), `G` (`fwp21fw_4`), `B` (`fwm2_3`), `P` (`fwp2_3`) and `N` (`fe01_soc_7`)
- It is a `KIND_ONES` core: the head cell is the **first cell** of the `right[0]` segment, which is a **fixed single `1`** — the same head-cell form as `fw_3` (`1^n A> 1 0`), only with `C` instead of `A`
- The head has `m` cells of `1` **immediately to its left** (`m >= 1`), and everything further left must be blank
- Behind the head cell come the fixed cell `3` and the counter `2^n` (`n >= 3`); the cfg ends with `BLANK`, so `termBlank` is true and the whole right side after the `2^n` run must be blank
- Importance is `n > m` → slot order `{ SLOT_N, SLOT_M }`
- The core is 18 states / 5 symbols

In practice: the blank-tape search exhausts the budget after 79 nodes without a match; `--start cfg --m 1 --n 3` recognises the input configuration `1^m C> 1 3 2^n` at step 0 (the loose-mode print shows `1^1 C> 3 2^3`, because the printed right-hand shape starts **after** the head cell).

### `fz0_5` / `fz0_6_17` / `fz0_6_16` — the `f_(ζ_0)` cores whose head is in state `N`

Landmark `1^n N> 4^2 2 3 2^2 0^inf` for all three:

- The head state is fixed to `N` — the same head state as `fe01_soc_7`
- All three are `KIND_ONES` cores: the head cell is the **first cell** of the `right[0]` segment, which is the fixed run `4^2` (two `4`s)
- The head has `n` cells of `1` **immediately to its left** (`n >= 1`), and everything further left must be blank
- Behind the head cell come the fixed cell `2`, the fixed cell `3` and the fixed run `2^2`; the cfg ends with `BLANK`, so `termBlank` is true and the whole right side after the `2^2` run must be blank
- Importance is `n` → slot order `{ SLOT_N }`
- The three differ only in state count and symbol count: `fz0_5` is 18 states / 5 symbols, `fz0_6_17` is 17 states / 6 symbols, `fz0_6_16` is 16 states / 6 symbols
- `fz0_6_16`'s name (`16` vs `17`) refers to its state count, not the transition table length — see the txt's block headers

In practice: the blank-tape search exhausts the budget for all three (`fz0_5` 110 nodes, `fz0_6_17` 72 nodes, `fz0_6_16` 66 nodes); `fz0_5` still had not matched after 2 986 344 448 steps with `--cap 200000 --budget 3e9`. `--start cfg --n 3` recognises the input configuration at step 0 for all three (loose mode prints `1^3 N> 4 2 3 2^2`, because the printed right-hand shape starts **after** the head cell).

### `fz0_7` — the `f_(ζ_0)` core with the shorter right-hand shape

Landmark `1^n N> 4^2 5 0^inf`:

- Same head state `N`, same head cell `4^2`, same `n` counter as `fz0_5`
- The right side is just a fixed single `5` instead of `2 3 2^2` — the shortest right-hand segment among the `f_(ζ_0)` cores
- Importance is `n`; the cfg ends with `BLANK`, so `termBlank` is true
- The core is 15 states / 7 symbols

In practice: the blank-tape search exhausts the budget after 4 897 nodes (far deeper than `fz0_5`'s 110 nodes); `--start cfg --n 3` recognises the input configuration `1^3 N> 4 5` at step 0 (loose mode).

### `fhco_5` / `fbho_5` — the `f_(ψ_0(Ω^ω))` and `f_(ψ_0(Ω_2))` cores

Landmark `1^n N> 4 3 2 4 2^2 0^inf` for both:

- The head state is `N`, same as the `f_(ζ_0)` family and `fe01_soc_7`
- Both are `KIND_ONES` cores, but the head cell is a **fixed single `4`** instead of `4^2` — a different head-cell form next to `fw_3` (`1`), `few_5` (`1`), `fe0_5` (`2^n`), and the `fwp21fw_4` family (`1^m`)
- The right side is `4` (head cell), `3`, `2`, `4`, and `2^2` — five fixed segments in total, all counted as fixed cells (the `2^2` is a fixed run, not a counter)
- Importance is `n` (only one counter); the cfg ends with `BLANK`, so `termBlank` is true
- `fhco_5` is 19 states / 5 symbols and `fbho_5` is 20 states / 5 symbols — they share the **same** cfg and slot lines, only the transition tables differ

In practice: neither reaches the landmark from a blank tape under the default budget (`fhco_5` 606 nodes, `fbho_5` 162 nodes). `--start cfg --n 3` recognises the input configuration `1^3 N> 4 3 2 4 2^2` at step 0 (loose mode prints `1^3 N> 3 2 4 2^2`, because the printed shape starts after the head cell).

### `fwpw1_4` / `fwpw1fwpw_4` — the `f_(ω^ω+1)` cores whose head is in state `I`

Landmarks `0^inf 3^(2m+1) 2^k I> 1^n 2 0 2^p 0` (`fwpw1_4`) and `0^inf 3^(2m+1) 2^k I> 1^n 2 1 0` (`fwpw1fwpw_4`):

- The head state is fixed to `I` — a head state next to `A` (`fw_4` family), `B` (`fw1_4` family), `D` (`fwm2_5` / `fwp2_5` / `fwp2fw_5` / `fwp21_5` / `fwp22_5`) and `P` (`fwp2_3`)
- `fwpw1_4`'s cfg is `BCFG(I) 2^1 0^1 2^p BLANK`: a fixed `2`, a fixed blank cell, the counter `2^p`, then blank; importance `p > k > n > m`
- `fwpw1fwpw_4`'s cfg is `BCFG(I) 2^1 1^1 BLANK`: a fixed `2`, a fixed `1`, then blank; importance `k > n > m`
- Both are 21-state / 4-symbol cores

In practice: neither reaches its landmark under the default budget (`fwpw1_4` 67 nodes, `fwpw1fwpw_4` 48 nodes, both budget-exhausted).

### `fwpw1_8` — the core with **two** head states (`A` and `I`)

Landmark `0^inf 3^(2m+1) 2^k A|I> 1^n 4 2^p 5`:

- The cfg reads `BCFG(AI) 4^1 2^p 5^1` — the head may be in state `A` **or** in state `I`, and `--cores` prints the head set as `A|I`
- The right side is the same as `fwpw1_6` / `fwpw1_7`: a fixed `4`, the counter `2^p`, a fixed `5`; `termBlank` is false, so the trailing `5` means "≥1 cell" by the **last-segment rule**
- Importance is `p > k > n > m` (from the `slot` line `p k n m`)

> ⚠️ The txt's comment line above this block still reads `importance: k > n > m`, but the `slot` line (`p k n m`) is the authoritative one — the program prints `p > k > n > m`.

### `fwpw_4` / `fwpw_7` / `fwpw_8` — the `f_(ω^ω)` family

| Core | cfg | Landmark | states / syms |
|---|---|---|---|
| `fwpw_4` | `BCFG(A) 2^1` | `0^inf 3^(2m+1) 2^k A> 1^n 2` | 21 / 4 |
| `fwpw_7` | `BCFG(A) 4^1 2^1` | `0^inf 3^(2m+1) 2^k A> 1^n 4 2` | 11 / 7 |
| `fwpw_8` | `BCFG(A) 4^1 2^1` | `0^inf 3^(2m+1) 2^k A> 1^n 4 2` | 8 / 8 |

- All three share the standard left-hand structure `0^inf 3^(2m+1) 2^k` and the head on the first cell of the `1^n` run; importance is `k > n > m`
- `fwpw_4` has the short right side (`2^1` = one trailing `2`, "≥1 cell" by the **last-segment rule**, `termBlank` false); `fwpw_7` and `fwpw_8` have the two fixed segments `4` and `2`
- `fwpw_7` and `fwpw_8` share the same cfg and differ only in their transition tables

In practice: `fwpw_7` (maximum `0^inf 3^(5) 2^1 A> 1^1 4 2`) and `fwpw_8` (maximum `0^inf 3^(13) 2^2 A> 1^2 4 2`) reach their landmark under the default budget; `fwpw_4` halts after 1 step (its 21-state core has no construction phase of its own from a blank tape).

### `fwpw2_6` — the `f_(ω^ω+2)` core

Landmark `0^inf 3^(2m+1) 2^k B> 1^n 4 2^p 5^q 0`:

- The head is in state `B`, the left-hand structure is the standard one, and the right side is a fixed `4`, the counter `2^p`, the counter `5^q`, then blank
- The cfg is `BCFG(B) 4^1 2^p 5^q BLANK`; importance is `q > p > k > n > m` (the `slot` line is `q>=1 p>=0 k n m`)
- The core is 13 states / 6 symbols; the txt's comment line also names it `fe1_6` (an alias from the upstream source list)

In practice: not reached under the default budget (53 nodes, budget exhausted).

### `fbo_7` / `fbo_7_new` — the `f_(ψ_0(Ω_ω))` core and its state-reduced version

Landmark `1^n N> 1 6 2 0^inf` for both:

- The head state is `N`; the head cell is a **fixed single `1`** (the same head-cell form as `fw_3` and `few_5`), and the `n` cells of `1` to its left are the counter
- Behind the head cell come the fixed cell `6` and the fixed cell `2`; the cfg ends with `BLANK`, so `termBlank` is true
- Importance is `n` → slot order `{ SLOT_N }`
- The macro configuration this core implements is the Hydra-like shape `1^n C> 1 3 2^a1 3 2^a2 ... 3 2^am` (every `3` may also be written `4`): the core takes the rightmost `a_m`, and if it is not `0` it performs a Hydra-style copy

**`fbo_7_new` is a state-reduced version of `fbo_7` with the same cfg and the same slot line** (22 states / 7 symbols instead of 24 states / 7 symbols). The reduction merges two state pairs of the 24-state machine — `A`+`E` and `S`+`X` — into single rows. The row order is preserved: the states `A`..`U` keep rows `0`..`20`, the merged states take rows `21` and `22` — so the head state `N` is still row `13` and the state `C` is still row `2`.

Verification (2026-12-09): the acceptance criterion is the Python oracle in `tmp/hydra/simulate.py` (the reference implementation of the PSS-Hydra macro configuration, using `copy_pss_hydra`). The reduced core passes **all 32 830 test cases** of the oracle (the `init` configurations with `b = 1..9`, the `halt` configurations with the stack `[0]` and `b = 1..9`, plus every valid PSS-Hydra stack of length ≤ 8 with `b = 1..4`) and an extended suite of **741 821 cases** (stacks of length ≤ 10, `b = 1..5`) with zero failures. An independent stress suite of **17 655 280 cases** (init and halt with `b = 1..20`, every valid stack of length ≤ 12 with `b = 1..6`) also passes with zero failures. The reduction is *not* faithful on every cell: `A` and `E` disagree on the symbols `2` and `3` (`A` has `0LR` / `3LF`, `E` has `2RE` / `3RE`), and `S` and `X` disagree on the symbols `1`, `5` and `6` (`S` has `1RE` / `5RE` / `---`, `X` has `---` / `0RX` / `0RX`), so the merged rows can only keep one of the two variants. None of the disputed cells is read on the traced path of the test suite, so the tape-level behaviour is unchanged.

`22` states is the optimum for this core as long as the reduction only *merges* states of the 24-state machine: an oracle-driven search over merge sequences accepts `A`+`E` (23 states) and then `S`+`X` (22 states) but accepts **no** further merge, and a structural analysis of all state pairs confirms that only these two pairs are self-consistent (the successors of the shared symbols stay inside one group) — so no 21-state quotient of `fbo_7` exists.

In practice: neither core reaches the landmark from a blank tape under the default budget. `--start cfg --n 3` recognises the input configuration at step 0 for both; `fbo_7` then finds `1^8 N> 1 3 2 3` after 32 659 steps, while `fbo_7_new` stops at the input configuration `1^3 N> 6 2` (its merged rows pin down cells that `fbo_7` leaves free, so the search tree is different).
