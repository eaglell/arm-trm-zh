##### ​F1.7.4 T32 and A32 Advanced SIMD and
floating-point instruction encodings

##### F1.7.4 T32 and A32 Advanced SIMD and floating-point instruction encodings

The T32 and A32 encodings of Advanced SIMD and floating-point instructions that are described in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding?lang=en#t32_encoding_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding?lang=en#t32_encoding_index">T32 Instruction Set Encoding</a> and in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding?lang=en#a32_encoding_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding?lang=en#a32_encoding_index">A32 Instruction Set Encoding</a> are common to the T32 and A32 instruction sets. This means:

- The instruction groups, and the set of instructions in each group, are identical for T32 and A32.

- For each instruction:

  - Each T32 encoding is exactly equivalent to an A32 encoding.

  - There is no T32 encoding without an equivalent A32 encoding, and no A32 encoding without an equivalent T32 encoding.

> #### Note
>
> - In the T32 instruction sets, the Advanced SIMD and floating-point instructions have 32-bit encodings.
>
> - In the base instruction sets, some instructions are common to the T32 and A32 instruction sets, whereas other instructions have equivalent but not identical functionality in the two instruction sets.

32-bit T32 encodings are described as two contiguous halfwords, {`hw1`:`hw2`}, as described in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-1-Format-of-instruction-descriptions/-F1-1-3-Instruction-encodings?lang=en#babgdfib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-1-Format-of-instruction-descriptions/-F1-1-3-Instruction-encodings?lang=en#babgdfib">Instruction encodings</a>. In general:

- `hw1` of a T32 encoding maps onto bits\[31:16\] of an equivalent A32 encoding.

- `hw2` of a T32 encoding maps onto bits\[15:0\] of an equivalent A32 encoding.

However, the different structures of the T32 instruction encoding space and the A32 instruction encoding space mean that:

- For a given Advanced SIMD and floating-point instruction group:

  - The positions of the fields that identify the instruction, or instruction encoding, within the instruction group might differ between the T32 encodings and the A32 encodings.

  - However, the field values that identify the instruction of instruction encoding are identical for the T32 encoding and the A32 encoding.

The remainder of this section describes the equivalence of the T32 and A32 encodings for each of the Advanced SIMD and floating-point instruction groups.

###### F1.7.4.1 Advanced SIMD data-processing

The T32 encoding of the Advanced SIMD data-processing group is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab73?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab73" />

</div>

The A32 encoding of the Advanced SIMD data-processing group is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6e4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6e4" />

</div>

The encodings in this group are identified by:

- `hw1`\[15:13\] of the T32 encoding is equivalent to bits\[27:25\] of the A32 encoding, and:

  - Has the value `0b111` in the T32 encoding.

  - Has the value `0b001` in the A32 encoding.

- `hw1`\[11:8\] of the T32 encoding is equivalent to bits\[31:28\] of the A32 encoding, and has the value `0b111`.

This table shows the equivalence of the fields that identify the instructions, or instruction encodings, within this group:

<div>

| T32 encoding | A32 encoding | Field size |
|--------------|--------------|------------|
| `op0`:`op1`  | `op0`        | 2 bits     |
| `op2`        | `op1`        | 15 bits    |
| `op3`        | `op2`        | 1 bit      |
| `op4`        | `op3`        | 1 bit      |

</div>

###### F1.7.4.2 Advanced SIMD element or structure load/store

The T32 encoding of the Advanced SIMD element or structure load/store group is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af2f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af2f" />

</div>

The A32 encoding of the Advanced SIMD element or structure load/store group is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab74?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab74" />

</div>

The encodings in this group are identified by:

- `hw1`\[15:12\] of the T32 encoding is equivalent to bits\[31:28\] of the A32 encoding, and has the value `0b1111`.

- `hw1`\[11:8\] of the T32 encoding is equivalent to bits\[27:24\] of the A32 encoding, and:

  - Has the value `0b1001` in the T32 encoding.

  - Has the value `0b0100` in the A32 encoding.

- `hw1`\[4\] of the T32 encoding is equivalent to bit\[20\] of the A32 encoding, and has the value `0b0`.

`op0`, `op1`, and `op2` are the fields that identify the instructions, or instruction encodings, within this group, and they are in equivalent positions in the T32 and A32 encodings.

###### F1.7.4.3 Advanced SIMD and floating-point load/store and 64-bit register moves

The T32 encoding of the Advanced SIMD and floating-point load/store and 64-bit register moves group is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5d2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5d2" />

</div>

The A32 encoding of the Advanced SIMD and floating-point load/store and 64-bit register moves group is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8ba?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8ba" />

</div>

The encodings in the group are identified by:

- `hw1`\[15:12\] of the T32 encoding is equivalent to bits\[31:28\] of the A32 encoding, and:

  - Has the value `0b1110` in the T32 encoding.

  - Can have any value other than `0b1111` in the A32 encoding.

    This range of values is required because A32 instructions in this group can be executed conditionally, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-3-Conditional-execution?lang=en#babgabfg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-3-Conditional-execution?lang=en#babgabfg">Conditional execution</a>.

- `hw1`\[11:9\] of the T32 encoding is equivalent to bits\[27:25\] of the A32 encoding, and has the value `0b110`.

- `hw2`\[11:9\] of the T32 encoding is equivalent to bits\[11:9\] of the A32 encoding, and has the value `0b101`.

`op0` is the field that identifies the instructions, or instruction encodings, within this group, and is in equivalent positions in the T32 and A32 encodings.

###### F1.7.4.4 Advanced SIMD and floating-point 32-bit register moves

The T32 encoding of the Advanced SIMD and floating-point 32-bit register moves group is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a184?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a184" />

</div>

The A32 encoding of the Advanced SIMD 32-bit register moves group is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a174?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a174" />

</div>

The encodings in this group are identified by:

- `hw1`\[15:12\] of the T32 encoding is equivalent to bits\[31:28\] of the A32 encoding, and:

  - Has the value `0b1110` in the T32 encoding.

  - Can have any value other than `0b1111` in the A32 encoding.

    This range of values is required because A32 instructions in this group can be executed conditionally, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-3-Conditional-execution?lang=en#babgabfg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-3-Conditional-execution?lang=en#babgabfg">Conditional execution</a>.

- `hw1`\[11:8\] of the T32 encoding is equivalent to bits\[27:24\] of the A32 encoding, and has the value `0b1110`.

- `hw2`\[11:9\] of the T32 encoding is equivalent to bits\[11:9\] of the A32 encoding, and has the value `0b101`.

- `hw2`\[4\] of the T32 encoding is equivalent to bit\[4\] of the A32 encoding, and has the value `0b1`.

`op0` is the field that identifies the instructions, or instruction encodings, within this group, and is in equivalent positions in the T32 and A32 encodings.

###### F1.7.4.5 Floating-point data-processing

The T32 encoding of the Floating-point data-processing group is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b066?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b066" />

</div>

The A32 encoding of the Floating-point data-processing group is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b028?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b028" />

</div>

The encodings in this group are identified by:

- `hw1`\[15:12\] of the T32 encoding is equivalent to bits\[31:28\] of the A32 encoding, and:

  - In the T32 encoding, `hw1`\[15:13\] has the value `0b111`, and `hw1`\[12\] is the `op0` parameter used in identifying instruction encodings within this group.

  - In the A32 encoding, is the `cond` field and also implies the value of bit\[28\] of some A32 instruction encodings within this group, as the following table shows:

    <div>

    <table>
    <thead>
    <tr class="header">
    <th>cond</th>
    <th>Significance of bit[28] in A32 encodings</th>
    </tr>
    </thead>
    <tbody>
    <tr class="odd">
    <td>!= <code>0b1111</code></td>
    <td><p>Part of the</p>
    <p><code>cond</code> field.</p></td>
    </tr>
    <tr class="even">
    <td><code>0b1111</code></td>
    <td>Has fixed value of 1.</td>
    </tr>
    </tbody>
    </table>

    </div>

    The range of `cond` values other than `0b1111` is required because A32 instructions in this group can be executed conditionally, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-3-Conditional-execution?lang=en#babgabfg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-3-Conditional-execution?lang=en#babgabfg">Conditional execution</a>.

- `hw1`\[11:8\] of the T32 encoding is equivalent to bits\[27:24\] of the A32 encoding, and has the value `0b1110`.

- `hw2`\[11:9\] of the T32 encoding is equivalent to bits\[11:9\] of the A32 encoding, and has the value `0b101`.

- `hw2`\[4\] of the T32 encoding is equivalent to bit\[4\] of the A32 encoding, and has the value `0b0`.

This table shows the equivalence of the fields that identify the instructions, or instruction encodings, within this group:

<div>

<table>
<thead>
<tr class="header">
<th>T32 encoding</th>
<th>A32 encoding</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>op0</code></td>
<td><p>Bit[28] of the instruction encoding is 1 when</p>
<p><code>cond</code> is</p>
<p><code>0b1111</code>.</p></td>
</tr>
<tr class="even">
<td><code>op1</code></td>
<td><code>op0</code></td>
</tr>
<tr class="odd">
<td><code>op2</code></td>
<td><code>op1</code></td>
</tr>
<tr class="even">
<td><code>op3</code></td>
<td><code>op2</code></td>
</tr>
</tbody>
</table>

</div>
