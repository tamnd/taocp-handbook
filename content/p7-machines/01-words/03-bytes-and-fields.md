---
title: Bytes and fields
sources: [Knu97]
reads_with: []
requires: [P1, P7.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Bytes and fields

### Statement

A program often needs a part of a word: one byte, the address part of an instruction, or the sign with the first bytes. A *field* names such a part. Because a word is a number in radix $b$, a field is cut out by one division and one remainder, and the laws of load and store follow from division with remainder.

**Definition P7.1.18 (positions and fields).** The positions of a MIX word are numbered $0$ to $5$ from the left. Position $0$ is the sign, and positions $1$ to $5$ are the bytes $b_1, \dots, b_5$. A *field* is a pair $(L:R)$ with $0 \le L \le R \le 5$. It names the positions $L, L+1, \dots, R$. The *first byte position* is $f = \max(L, 1)$, the *length* is $\ell = R + 1 - f$ bytes, and the *shift* is $\sigma = 5 - R$, the number of bytes to the right of the field.

**Example P7.1.19.** The field $(2:4)$ has $f = 2$, $\ell = 3$, $\sigma = 1$. The field $(0:2)$ has $f = 1$, $\ell = 2$, $\sigma = 3$, and it contains the sign. The field $(0:0)$ has $f = 1$, $\ell = 0$, $\sigma = 5$: it is the sign alone, with no byte.

**Example P7.1.20.** The code of a field in an instruction is $F = 8L + R$. So $(0:5)$ has the code $5$, $(1:5)$ has $13$, $(3:4)$ has $28$ and $(0:0)$ has $0$. The code is unique because $R \le 5 < 8$.

Lean: `TAOCP.MIX.Field` (the structure with `L`, `R`), `Field.code`, `Field.decode`, `Field.first`, `Field.len`, `Field.shift`, with `TAOCP.MIX.Field.decode_code` (the decode of the code is the field) and `Field.code_lt` (the code is below 64).

Dividing the magnitude by $b^{\sigma}$ pushes out the bytes to the right of the field, and reducing modulo $b^{\ell}$ removes those to the left.

**Definition P7.1.21 (the value of a field).** Let $w$ be a word with magnitude $m$. The *field magnitude* of $(L:R)$ is $\lfloor m / b^{\sigma} \rfloor \bmod b^{\ell}$. The *field sign* is the sign of $w$ if $L = 0$ and $+$ otherwise. The *field value* is the field magnitude with the field sign.

Lean: `TAOCP.MIX.Word.fieldMag`, `Word.fieldSign`, `Word.fieldValue`.

The formula agrees with the picture of a field as a row of bytes.

**Theorem P7.1.22 (the field is the digits of its positions).** The field magnitude of $(L:R)$ equals the number that the bytes $b_f, \dots, b_R$ represent in radix $b$. For $\ell = 0$ it is $0$.

Lean: the project defines the field magnitude by the formula above and does not restate this theorem; the whole-word cases are `TAOCP.MIX.Word.fieldValue_whole` and `TAOCP.MIX.Word.fieldValue_one_five`.

*Proof.* The magnitude is $m = \sum_{i=1}^{5} b_i b^{5-i}$. Dividing by $b^{\sigma} = b^{5-R}$ and taking the floor removes the terms with $5 - i < 5 - R$, that is $i > R$, because their sum is less than $b^{5-R}$. This is the bound of the theorem on the range of a word, for the bytes $b_{R+1}, \dots, b_5$. The terms that stay have the weights $b^{R-i}$ for $i \le R$, so $\lfloor m / b^{\sigma} \rfloor = \sum_{i=1}^{R} b_i b^{R-i}$. Taking the remainder modulo $b^{\ell}$ keeps the terms with $R - i < \ell = R + 1 - f$, that is $i \ge f$, and the terms with $i < f$ have a weight that is a multiple of $b^{\ell}$. What stays is $\sum_{i=f}^{R} b_i b^{R-i}$, which is the number of the row $b_f \dots b_R$. $\square$

Load and store must fit together.

**Definition P7.1.23 (load).** The *load* of the field $(L:R)$ of a word $w$ is the word with the magnitude of the field magnitude and the field sign. This is the content of the register after an instruction such as LDA with that field.

**Definition P7.1.24 (store).** The *store* of the right end of a word $s$ into the field $(L:R)$ of the word $d$ is the word whose magnitude is
$$\Bigl\lfloor \frac{m_d}{b^{\sigma + \ell}} \Bigr\rfloor b^{\sigma + \ell} + (m_s \bmod b^{\ell})\, b^{\sigma} + (m_d \bmod b^{\sigma}),$$
with the sign of $s$ when $L = 0$ and the sign of $d$ otherwise. Here $m_s$ and $m_d$ are the magnitudes. The $\ell$ low bytes of $s$ replace the field. The other bytes and, when $L > 0$, the sign of $d$, do not change.

Lean: `TAOCP.MIX.Word.load` and `TAOCP.MIX.Word.store`, with the magnitude `TAOCP.MIX.Word.mag_store` and the sign `TAOCP.MIX.Word.sign_store`.

A store followed by a load of the same field returns what was stored.

**Theorem P7.1.25 (load after store).** The load of $(L:R)$ from the result of the store of $s$ into $(L:R)$ of $d$ has magnitude $m_s \bmod b^{\ell}$ and sign equal to the sign of $s$ when $L = 0$, and $+$ otherwise.

Lean: `TAOCP.MIX.Word.load_store` (proved in the project).

The store formula has three pieces, the part above the field, the new field and the part below it, and the load sees the middle piece only.

*Proof.* Let $A = \lfloor m_d / b^{\sigma+\ell} \rfloor b^{\sigma+\ell}$, $F = m_s \bmod b^{\ell}$ and $C = m_d \bmod b^{\sigma}$. The new magnitude is $A + F b^{\sigma} + C$. Here $C < b^{\sigma}$ and $F < b^{\ell}$. Dividing by $b^{\sigma}$ gives $A / b^{\sigma} + F$, since $A$ is a multiple of $b^{\sigma}$ and $C < b^{\sigma}$. Then $A / b^{\sigma}$ is a multiple of $b^{\ell}$, so the remainder modulo $b^{\ell}$ is $F$, because $F < b^{\ell}$. The sign follows from the definition of the field sign, applied to the sign of the result. $\square$

A store must also leave the rest of the word alone.

**Theorem P7.1.26 (store keeps the rest).** The store changes no byte outside the field. Precisely, the new magnitude and $m_d$ have the same quotient by $b^{\sigma+\ell}$ and the same remainder modulo $b^{\sigma}$.

Lean: `TAOCP.MIX.Word.store_high` and `TAOCP.MIX.Word.store_low` (proved in the project).

*Proof.* The new field is too small to disturb either neighbour. The new magnitude is $A + F b^{\sigma} + C$ with $F b^{\sigma} + C < b^{\sigma+\ell}$, since $F \le b^{\ell} - 1$ and $C \le b^{\sigma} - 1$ give $F b^{\sigma} + C \le b^{\sigma+\ell} - 1$. So the quotient by $b^{\sigma+\ell}$ is $A / b^{\sigma+\ell}$, which is the quotient of $m_d$. The remainder modulo $b^{\sigma}$ is $C$, since $A + F b^{\sigma}$ is a multiple of $b^{\sigma}$. $\square$

The whole word is the simplest case.

**Corollary P7.1.27 (whole word).** The load of $(0:5)$ is the word itself, and the store into $(0:5)$ gives the source word.

Lean: `TAOCP.MIX.Word.load_whole` and `TAOCP.MIX.Word.store_whole`.

*Proof.* For $(0:5)$, $\sigma = 0$, $\ell = 5$ and the sign is the sign of the word. The field magnitude is $m \bmod b^5 = m$ since $m < b^5$. In the store formula, the first term is $0$ since $m_d < b^5$, and the remaining terms are $m_s$ and $0$. $\square$

Index registers are narrower than a word.

**Definition P7.1.28 (half word).** The index registers and the register J hold a sign and two bytes. The magnitude of such a half word is $b_4 b + b_5$ and it is below $b^2$. A word *fits* a half word when its bytes $b_1, b_2, b_3$ are zero.

Lean: `TAOCP.MIX.Half`, `Half.mag`, `Half.mag_lt`, `Word.fitsHalf`, `Word.toHalf`, `Half.toWord`.

### Examples

For the load take $b = 64$ and the word $-\,|\,17\,|\,0\,|\,5\,|\,63\,|\,2$ with magnitude $17 \cdot 64^4 + 0 + 5 \cdot 64^2 + 63 \cdot 64 + 2 = 285237186$. The field $(2:4)$ has $\sigma = 1$ and $\ell = 3$. The field magnitude is $\lfloor 285237186 / 64 \rfloor \bmod 64^3$, and the bytes $0, 5, 63$ give $0 \cdot 4096 + 5 \cdot 64 + 63 = 383$. The field $(0:2)$ has the sign, so its value is $-(17 \cdot 64 + 0) = -1088$. The field $(4:4)$ has the value $63$. The field $(3:5)$ has the bytes $5, 63, 2$ and the value $5 \cdot 4096 + 63 \cdot 64 + 2 = 24514$. The field $(1:5)$ has the plus sign and the value $285237186$, so the sign enters only when the field starts at position $0$.

For the store let $s = +\,|\,1\,|\,2\,|\,3\,|\,4\,|\,5$ and $d = -\,|\,9\,|\,9\,|\,9\,|\,9\,|\,9$. Store into $(3:4)$: $\ell = 2$, $\sigma = 1$. The two low bytes of $s$ are $4, 5$. They go to the positions $3$ and $4$. The result is $-\,|\,9\,|\,9\,|\,4\,|\,5\,|\,9$, and the sign of $d$ stays. Store into $(0:2)$: $\ell = 2$, $\sigma = 3$. The low bytes $4, 5$ go to the positions $1$ and $2$, and the sign of $s$ is taken, so the result is $+\,|\,4\,|\,5\,|\,9\,|\,9\,|\,9$. Store into $(2:3)$: the result is $-\,|\,9\,|\,4\,|\,5\,|\,9\,|\,9$.

The formula checks the first store. Here $m_d = 9 \cdot 64^4 + 9 \cdot 64^3 + 9 \cdot 64^2 + 9 \cdot 64 + 9$ and $\sigma + \ell = 3$. So $A = \lfloor m_d / 64^3 \rfloor \cdot 64^3 = (9 \cdot 64 + 9) \cdot 64^3 = 153354240$. The two low bytes of $s$ are $4, 5$, so $m_s \bmod 64^2 = 4 \cdot 64 + 5 = 261$, and $261 \cdot 64^{\sigma} = 16704$. The low part is $C = m_d \bmod 64 = 9$. The sum is $153354240 + 16704 + 9 = 153370953$, whose bytes are $9, 9, 4, 5, 9$.

For a half word with $b = 64$ the magnitude is at most $4095$. The word $+\,0\,0\,0\,4\,5$ fits, with magnitude $4 \cdot 64 + 5 = 261$. The word $+\,0\,0\,1\,0\,0$ does not fit, since $b_3 = 1$.

### Exercises

Exercises 1, 2 and 4 are drills on the formulas. Exercises 3 and 5 to 7 test the proofs of load and store, and exercise 9 asks when a load followed by a store restores the word.

1. [10] Give $\sigma$, $\ell$ and $F = 8L + R$ for the fields $(1:1)$, $(1:3)$, $(2:5)$ and $(0:3)$.
2. [10] With $b = 64$, find the value of the field $(1:2)$ of the word $+\,3\,7\,0\,0\,1$.
3. [M15] Show that two different fields have two different codes $8L + R$.
4. [15] Store the word $+\,1\,2\,3\,4\,5$ into the field $(1:3)$ of $-\,9\,9\,9\,9\,9$. What is the result?
5. [M20] Show that the store of $s$ into the field $(L:R)$ of $d$ with $L \ge 1$ never changes the sign of $d$.
6. [M22] Prove that storing into the field $(L:R)$ and then storing into a disjoint field $(L':R')$ gives the same word in either order, when both fields have $L, L' \ge 1$.
7. [M20] Prove that the store formula gives a magnitude below $b^5$.
8. [15] Which fields have $\ell = 0$? What does a store into one of them do?
9. [M25] Let $d$ be a word, and let $s$ be the load of $(L:R)$ from $d$, as a word. Show that storing $s$ into $(L:R)$ of $d$ gives $d$ back, when $L \ge 1$. Does the same hold when $L = 0$?
10. [20] The word $w$ has the bytes $b_4, b_5$ as the address. Write the formula that extracts the address as a half word and the formula that tests that $w$ fits a half word, with $b$ general.
11. [M23] Count the fields of a MIX word, and count those that have $\ell = 0$ and those that contain the sign.

### Lean

The project defines load and store in `TAOCP/MIX/Field.lean` and proves for them the laws of this section: load after store, the two laws that a store keeps the bytes above and below the field, and the two whole-word laws. Extraction by division and remainder is the definition of the field magnitude, so the theorem on the digits of the positions has no separate statement.

### Notes and history

The field specification is a feature of MIX that no machine of today has, but it models the extraction of a bit field by a mask and a shift. TAOCP Section 1.3.1 introduces the field $(L:R)$ and the code $8L + R$, and the later sections use it on every instruction. MMIX has no field, and chapter 4 shows the instructions that replace it: shifts and the masks.
