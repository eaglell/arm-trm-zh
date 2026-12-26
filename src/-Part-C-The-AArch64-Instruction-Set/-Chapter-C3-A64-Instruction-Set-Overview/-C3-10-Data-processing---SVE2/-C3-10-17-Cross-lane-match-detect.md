##### ​C3.10.17 Cross-lane match detect

##### C3.10.17 Cross-lane match detect

This section includes instructions that detect or count matching elements within another vector, or within a 128-bit vector segment.

###### C3.10.17.1 Vector Histogram Count

The vector histogram count instructions create vector histograms.

- `HISTSEG` compares each 8-bit byte element in the first source vector with all of the elements in the corresponding 128-bit segment of the second source vector. The instruction counts the matching elements and places the result in the corresponding destination vector element. The instruction is unpredicated.

- `HISTCNT` compares each active 32-bit or 64-bit element in the first source vector with all elements in the second source vector that have an element number less than or equal to the *Active element* in the first source vector. The number of matching elements is counted and the result is placed in the corresponding destination vector element. *Inactive elements* in the destination vector are set to zero. *Inactive elements* in the second source vector do not cause a match.

<div>

| Mnemonic  | Instruction                                | See                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-----------|--------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `HISTCNT` | Count matching elements in vector          | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-283-HISTCNT?lang=en#isa_histcnt_z_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-283-HISTCNT?lang=en#isa_histcnt_z_p_zz">HISTCNT</a> |
| `HISTSEG` | Count matching elements in vector segments | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-284-HISTSEG?lang=en#isa_histseg_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-284-HISTSEG?lang=en#isa_histseg_z_zz">HISTSEG</a>     |

Table C3-216 Vector histogram count instructions

</div>

###### C3.10.17.2 Character match

The character match instructions can be used to scan each 128-bit segment of the second source vector for an 8-bit or 16-bit character string from the first source vector.

The `MATCH` and `NMATCH` instructions compare each active 8-bit or 16-bit character in the first source vector with all of the characters in the corresponding 128-bit segment of the second source vector. When the first source character matches any (`MATCH`) or does not match any (`NMATCH`) character in the second segment, a true value is placed in the corresponding destination predicate element, otherwise a false value is placed in the destination predicate element. *Inactive elements* in the destination predicate register are set to zero.

The instruction sets the NZC condition flags based on the predicate result, and sets the V flag to zero.

<div>

| Mnemonic | Instruction                                                                | See                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|----------|----------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `MATCH`  | Detect any matching elements within quadwords, setting the condition flags | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-461-MATCH?lang=en#isa_match_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-461-MATCH?lang=en#isa_match_p_p_zz">MATCH</a>      |
| `NMATCH` | Detect no matching elements within quadwords, setting the condition flags  | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-493-NMATCH?lang=en#isa_nmatch_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-493-NMATCH?lang=en#isa_nmatch_p_p_zz">NMATCH</a> |

Table C3-217 Character match instructions

</div>

###### C3.10.17.3 Contiguous conflict detection

The contiguous conflict detection instructions check two addresses for a conflict or overlap between address ranges that could result in a loop-carried dependency through memory. The address range has the form \[addr,addr+*VL*÷8\], where *VL* is the Effective SVE vector length in bits. A conflict can occur when contiguous load and store instructions use these addresses within the same loop iteration.

The instructions generate a predicate with elements that are true when the addresses cannot conflict within the same iteration, and false thereafter. The instructions set the NZC condition flags based on the predicate result, and the V flag is set to zero.

<div>

| Mnemonic  | Instruction                                    | See                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-----------|------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `WHILERW` | While free of read-after-write conflicts       | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-948-WHILERW?lang=en#isa_whilerw_p_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-948-WHILERW?lang=en#isa_whilerw_p_rr">WHILERW</a> |
| `WHILEWR` | While free of write-after-read/write conflicts | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-949-WHILEWR?lang=en#isa_whilewr_p_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-949-WHILEWR?lang=en#isa_whilewr_p_rr">WHILEWR</a> |

Table C3-218 Contiguous conflict detection instructions

</div>
