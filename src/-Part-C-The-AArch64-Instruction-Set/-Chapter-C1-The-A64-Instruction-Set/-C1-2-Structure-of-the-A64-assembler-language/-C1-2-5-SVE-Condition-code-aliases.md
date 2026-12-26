##### ​C1.2.5
SVE Condition code aliases

##### C1.2.5 SVE Condition code aliases

The SVE and SME assembler syntax defines an alternative set of condition code aliases for use with AArch64 conditional instructions, as follows:

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-2-Structure-of-the-A64-assembler-language/-C1-2-5-SVE-Condition-code-aliases?lang=en#tbl_babeehceh7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-2-Structure-of-the-A64-assembler-language/-C1-2-5-SVE-Condition-code-aliases?lang=en#tbl_babeehceh7">Table C1-2</a> shows the available SVE Condition code aliases.

<div>

| cond   | Mnemonic     | SVE alias | Meaning                                                                                                      | Condition flags  |
|--------|--------------|-----------|--------------------------------------------------------------------------------------------------------------|------------------|
| `0000` | `EQ`         | `NONE`    | All *Active elements* were FALSE or there were no *Active elements*.                                         | Z == 1           |
| `0001` | `NE`         | `ANY`     | An *Active element* was TRUE.                                                                                | Z == 0           |
| `0010` | `CS` or `HS` | `NLAST`   | The *Last active element* was FALSE or there were no *Active elements*.                                      | C == 1           |
| `0011` | `CC` or `LO` | `LAST`    | The *Last active element* was TRUE.                                                                          | C == 0           |
| `0100` | `MI`         | `FIRST`   | The *First active element* was TRUE.                                                                         | N == 1           |
| `0101` | `PL`         | `NFRST`   | The *First active element* was FALSE or there were no *Active elements*.                                     | N == 0           |
| `0110` | `VS`         | \-        | `CTERM` comparison failed, but end of partition reached.                                                     | V == 1           |
| `0111` | `VC`         | \-        | `CTERM` comparison succeeded, or end of partition not reached.                                               | V == 0           |
| `1000` | `HI`         |           | An *Active element* was TRUE, but the *Last active element* was FALSE.                                       | C ==1 && Z == 0  |
| `1001` | `LS`         | `PLAST`   | The *Last active element* was TRUE, or all *Active elements* were FALSE, or there were no *Active elements*. | C ==0 \|\| Z ==1 |
| `1010` | `GE`         | `TCONT`   | `CTERM` termination condition not detected.                                                                  | N == V           |
| `1011` | `LT`         | `TSTOP`   | `CTERM` termination condition detected.                                                                      | N != V           |

Table C1-2 SVE Condition codes

</div>
