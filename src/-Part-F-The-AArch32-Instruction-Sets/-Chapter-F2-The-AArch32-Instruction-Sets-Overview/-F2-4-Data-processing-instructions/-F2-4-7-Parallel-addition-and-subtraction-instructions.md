##### ​F2.4.7 Parallel addition and subtraction
instructions

##### F2.4.7 Parallel addition and subtraction instructions

These instructions perform additions and subtractions on the values of two registers and write the result to a destination register, treating the register values as sets of two halfwords or four bytes. That is, they perform SIMD additions or subtractions on the general-purpose registers.

These instructions consist of a prefix followed by a main instruction mnemonic. The prefixes are as follows:

`S`  
Signed arithmetic modulo 2<sup>8</sup> or 2<sup>16</sup>.

`Q`  
Signed saturating arithmetic.

`SH`  
Signed arithmetic, halving the results.

`U`  
Unsigned arithmetic modulo 2<sup>8</sup> or 2<sup>16</sup>.

`UQ`  
Unsigned saturating arithmetic.

`UH`  
Unsigned arithmetic, halving the results.

The main instruction mnemonics are as follows:

`ADD16`  
Adds the top halfwords of two operands to form the top halfword of the result, and the bottom halfwords of the same two operands to form the bottom halfword of the result.

`ASX`  
Exchanges halfwords of the second operand, and then adds top halfwords and subtracts bottom halfwords.

`SAX`  
Exchanges halfwords of the second operand, and then subtracts top halfwords and adds bottom halfwords.

`SUB16`  
Subtracts each halfword of the second operand from the corresponding halfword of the first operand to form the corresponding halfword of the result.

`ADD8`  
Adds each byte of the second operand to the corresponding byte of the first operand to form the corresponding byte of the result.

`SUB8`  
Subtracts each byte of the second operand from the corresponding byte of the first operand to form the corresponding byte of the result.

The instruction set permits all 36 combinations of prefix and main instruction operand, as <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-4-Data-processing-instructions/-F2-4-7-Parallel-addition-and-subtraction-instructions?lang=en#tbl_cihchjbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-4-Data-processing-instructions/-F2-4-7-Parallel-addition-and-subtraction-instructions?lang=en#tbl_cihchjbh">Table F2-10</a> shows.

See also <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-1-Advanced-SIMD-parallel-addition-and-subtraction?lang=en#chdhdeii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-1-Advanced-SIMD-parallel-addition-and-subtraction?lang=en#chdhdeii">Advanced SIMD parallel addition and subtraction</a>.

<div>

| Main instruction                      | Signed   | Saturating | Signed halving | Unsigned | Unsigned saturating | Unsigned halving |
|---------------------------------------|----------|------------|----------------|----------|---------------------|------------------|
| `ADD16`, add, two halfwords           | `SADD16` | `QADD16`   | `SHADD16`      | `UADD16` | `UQADD16`           | `UHADD16`        |
| `ASX`, add and subtract with exchange | `SASX`   | `QASX`     | `SHASX`        | `UASX`   | `UQASX`             | `UHASX`          |
| `SAX`, subtract and add with exchange | `SSAX`   | `QSAX`     | `SHSAX`        | `USAX`   | `UQSAX`             | `UHSAX`          |
| `SUB16`, subtract, two halfwords      | `SSUB16` | `QSUB16`   | `SHSUB16`      | `USUB16` | `UQSUB16`           | `UHSUB16`        |
| `ADD8`, add, four bytes               | `SADD8`  | `QADD8`    | `SHADD8`       | `UADD8`  | `UQADD8`            | `UHADD8`         |
| `SUB8`, subtract, four bytes          | `SSUB8`  | `QSUB8`    | `SHSUB8`       | `USUB8`  | `UQSUB8`            | `UHSUB8`         |

Table F2-10 Parallel addition and subtraction instructions

</div>
