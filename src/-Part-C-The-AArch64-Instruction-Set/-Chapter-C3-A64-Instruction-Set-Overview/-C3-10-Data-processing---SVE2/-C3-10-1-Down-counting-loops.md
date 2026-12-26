##### ​C3.10.1 Down-counting loops

##### C3.10.1 Down-counting loops

A down-counting `WHILE` instruction decrements the value of the first scalar operand and compares the value with a second, fixed scalar operand. The instruction generates a destination predicate with all of the following characteristics:

- The predicate elements starting from the highest-numbered element are true while the comparison remains true.

- The predicate elements thereafter, down to the lowest-numbered element, are false when the comparison becomes false.

All 32 bits or 64 bits of the scalar operands are significant for the purposes of comparison. The full 32-bit or 64-bit value of the first operand is decremented by 1 for each destination predicate element, irrespective of the element size. The first general-purpose register operand is not updated.

If all of the following occur, a comparison can never fail, resulting in an all-true predicate:

- The comparison includes an equality test.

- The second scalar operand is equal to the minimum integer value of the selected size and type of comparison.

<div>

| Mnemonic  | Instruction                                                      | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-----------|------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `WHILEGE` | While decrementing signed scalar greater than or equal to scalar | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-924-WHILEGE--predicate-?lang=en#isa_whilege_p_p_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-924-WHILEGE--predicate-?lang=en#isa_whilege_p_p_rr">WHILEGE (predicate)</a> |
| `WHILEGT` | While decrementing signed scalar greater than scalar             | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-927-WHILEGT--predicate-?lang=en#isa_whilegt_p_p_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-927-WHILEGT--predicate-?lang=en#isa_whilegt_p_p_rr">WHILEGT (predicate)</a> |
| `WHILEHI` | While decrementing unsigned scalar higher than scalar            | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-930-WHILEHI--predicate-?lang=en#isa_whilehi_p_p_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-930-WHILEHI--predicate-?lang=en#isa_whilehi_p_p_rr">WHILEHI (predicate)</a> |
| `WHILEHS` | While decrementing unsigned scalar higher than or same as scalar | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-933-WHILEHS--predicate-?lang=en#isa_whilehs_p_p_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-933-WHILEHS--predicate-?lang=en#isa_whilehs_p_p_rr">WHILEHS (predicate)</a> |

Table C3-193 Down counting loop instructions

</div>
