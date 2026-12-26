##### ​F1.9.5 Data type specifiers

##### F1.9.5 Data type specifiers

The `<dt>` field normally contains one data type specifier. Unless the assembler syntax description for the instruction indicates otherwise, this indicates the data type contained in:

- The second operand, if any.

- The operand, if there is no second operand.

- The result, if there are no operand registers.

The data types of the other operand and result are implied by the `<dt>` field combined with the instruction shape. For information about data type formats, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-2-Data-types-supported-by-the-Advanced-SIMD-implementation?lang=en#cficdgch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-2-Data-types-supported-by-the-Advanced-SIMD-implementation?lang=en#cficdgch">Data types supported by the Advanced SIMD implementation</a>.

In the instruction syntax descriptions in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions?lang=en#arminstset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions?lang=en#arminstset">About the T32 and A32 Instruction Descriptions</a>, the `<dt>` field is usually specified as a single field. However, where more convenient, it is sometimes specified as a concatenation of two fields, `<type><size>`.

###### F1.9.5.1 Syntax flexibility

There is some flexibility in the data type specifier syntax:

- Software can specify three data types, specifying the result and both operand data types. For example:

  `VSUBW.I16.I16.S8 Q3, Q5, D0` instead of `VSUBW.S8 Q3, Q5, D0`

- Software can specify two data types, specifying the data types of the two operands. The data type of the result is implied by the instruction shape. For example:

  `VSUBW.I16.S8 Q3, Q5, D0` instead of `VSUBW.S8 Q3, Q5, D0`

- Software can specify two data types, specifying the data types of the single operand and the result. For example:

  `VMOVN.I16.I32 D0, Q1` instead of `VMOVN.I32 D0, Q1`

- Where an instruction requires a less specific data type, software can instead specify a more specific type, as shown in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-5-Data-type-specifiers?lang=en#tbl_bhbcgchh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-5-Data-type-specifiers?lang=en#tbl_bhbcgchh">Table F1-12</a>.

- Where an instruction does not require a data type, software can provide one.

- The `F32` data type can be abbreviated to `F`.

- The `F64` data type can be abbreviated to `D`.

In all cases, if software provides additional information, the additional information must match the instruction shape. Disassembly does not regenerate this additional information.

<div>

| Specified data type | Permitted more specific data types |            |            |        |                |
|---------------------|------------------------------------|------------|------------|--------|----------------|
| None                | Any                                |            |            |        |                |
| `.I<size>`          | \-                                 | `.S<size>` | `.U<size>` | \-     | \-             |
| `.8`                | `.I8`                              | `.S8`      | `.U8`      | `.P8`  | \-             |
| `.16`               | `.I16`                             | `.S16`     | `.U16`     | `.P16` | `.F16`         |
| `.32`               | `.I32`                             | `.S32`     | `.U32`     | \-     | `.F32` or `.F` |
| `.64`               | `.I64`                             | `.S64`     | `.U64`     | \-     | `.F64` or `.D` |

Table F1-12 Data type specification flexibility

</div>
