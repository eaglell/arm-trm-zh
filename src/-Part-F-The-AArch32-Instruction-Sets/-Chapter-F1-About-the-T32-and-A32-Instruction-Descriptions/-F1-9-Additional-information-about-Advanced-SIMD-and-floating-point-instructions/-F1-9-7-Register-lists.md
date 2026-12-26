##### ​F1.9.7 Register lists

##### F1.9.7 Register lists

A register list is a list of register specifiers separated by commas and enclosed in brackets { and }. There are restrictions on what registers can appear in a register list. These restrictions are described in the individual instruction descriptions. <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-7-Register-lists?lang=en#tbl_cihfhfcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-7-Register-lists?lang=en#tbl_cihfhfcg">Table F1-14</a> shows some register list formats, with examples of actual register lists corresponding to those formats.

> #### Note
>
> Register lists must not wrap around the end of the register bank.

###### F1.9.7.1 Syntax flexibility

There is some flexibility in the register list syntax:

- Where a register list contains consecutive registers, they can be specified as a range, instead of listing every register, for example `{D0-D3}` instead of `{D0, D1, D2, D3}`.

- Where a register list contains an even number of consecutive doubleword registers starting with an even-numbered register, it can be written as a list of quadword registers instead, for example `{Q1, Q2}` instead of `{D2-D5}`.

- Where a register list contains only one register, the enclosing braces can be omitted, for example `VLD1.8 D0, [R0]` instead of `VLD1.8 {D0}, [R0]`.

<div>

| Format                   | Example          | Alternative |
|--------------------------|------------------|-------------|
| `{<Dd>}`                 | `{D3}`           | `D3`        |
| `{<Dd>, <Dd+1>, <Dd+2>}` | `{D3, D4, D5}`   | `{D3-D5}`   |
| `{<Dd[x]>, <Dd+2[x]}`    | `{D0[3], D2[3]}` | \-          |
| `{<Dd[]>}`               | `{D7[]}`         | `D7[]`      |

Table F1-14 Example register lists

</div>
