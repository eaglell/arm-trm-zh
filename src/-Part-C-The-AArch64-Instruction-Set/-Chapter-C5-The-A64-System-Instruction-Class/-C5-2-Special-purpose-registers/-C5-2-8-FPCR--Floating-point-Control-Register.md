##### ​C5.2.8
FPCR, Floating-point Control Register

##### C5.2.8 FPCR, Floating-point Control Register

The FPCR characteristics are:

Purpose  
Controls behavior of the floating-point instructions.

<!-- -->

Configuration  
AArch64 System register FPCR bits \[26:15\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR[26:15]</a>.

AArch64 System register FPCR bits \[12:8\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR[12:8]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to FPCR are <span class="small">UNDEFINED</span>.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether the Len and Stride fields can be programmed to nonzero values, which will cause some AArch32 floating-point instruction encodings to be <span class="small">UNDEFINED</span>, or whether these fields are RAZ.

This register is a Special-purpose register.

<!-- -->

Attributes  
FPCR is a 64-bit register.

###### Field descriptions

<div id="aarch64_fpcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6c3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6c3" />

</div>

<span id="field_aarch64_fpcr_fieldset_0_reserved">Bits \[63:27\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_ahp">AHP, bit \[26\]</span>  
Alternative half-precision control bit.

| **AHP** | **Meaning**                                 |
|---------|---------------------------------------------|
| `'0'`   | IEEE half-precision format selected.        |
| `'1'`   | Alternative half-precision format selected. |

This bit is used only for conversions between half-precision floating-point and other floating-point formats.

The data-processing instructions added as part of the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> extension always use the IEEE half-precision format, and ignore the value of this bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_dn">DN, bit \[25\]</span>  
Default NaN use for NaN propagation.

<table>
<thead>
<tr class="header">
<th><strong>DN</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>NaN operands propagate through to the output of a floating-point operation.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Any operation involving one or more NaNs returns the default NaN.</p>
<p>This bit has no effect on the output of the <code>FABS</code> and <code>FNEG</code> instructions. This bit has no effect on the output of the <code>FMAX</code>, <code>FMAXP</code>, <code>FMAXV</code>, <code>FMIN</code>, <code>FMINP</code>, and <code>FMINV</code> instructions when FPCR.AH is 1.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_fz">FZ, bit \[24\]</span>  
Flushing denormalized numbers to zero control bit.

<table>
<thead>
<tr class="header">
<th><strong>FZ</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If FPCR.AH is 0, the flushing to zero of single-precision and double-precision denormalized inputs to, and outputs of, floating-point instructions not enabled by this control, but other factors might cause the input denormalized numbers to be flushed to zero.</p>
<p>If FPCR.AH is 1, the flushing to zero of single-precision and double-precision denormalized outputs of floating-point instructions not enabled by this control, but other factors might cause the input denormalized numbers to be flushed to zero.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If FPCR.AH is 0, denormalized single-precision and double-precision inputs to, and outputs from, floating-point instructions are flushed to zero.</p>
<p>If FPCR.AH is 1, denormalized single-precision and double-precision outputs from floating-point instructions are flushed to zero.</p></td>
</tr>
</tbody>
</table>

For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">‘Flushing denormalized numbers to zero’</a> and the pseudocode of the floating-point instructions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_rmode">RMode, bits \[23:22\]</span>  
Rounding Mode control field.

| **RMode** | **Meaning**                             |
|-----------|-----------------------------------------|
| `'00'`    | Round to Nearest (RN) mode.             |
| `'01'`    | Round towards Plus Infinity (RP) mode.  |
| `'10'`    | Round towards Minus Infinity (RM) mode. |
| `'11'`    | Round towards Zero (RZ) mode.           |

The following instructions ignore this field and use Round to Nearest mode:

- All FP8 instructions, as described in <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-5-Summary-of-FP8-instruction-behaviors?lang=en#fp8_instruction_behaviors">‘Summary of FP8 instruction behaviors’</a>.
- When FPCR.AH is 1, then the floating-point reciprocal estimate, step and exponent instructions, floating-point square root estimate and step instructions, and instructions that follow Alternate BFloat16 behaviors, as defined in <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-8-Rounding?lang=en#babdgead" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-8-Rounding?lang=en#babdgead">‘Rounding’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_stride">Stride, bits \[21:20\]</span>  
This field has no function in AArch64 state, and nonzero values are ignored during execution in AArch64 state.

This field is included only for context saving and restoration of the AArch32 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a>.Stride field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation implements FPSCR.{Stride, Len} as RAZ, access to this field is RAZ/WI.

<!-- -->

<span id="fieldset_aarch64_fpcr_fieldset_0_fz16">FZ16, bit \[19\]</span>  
<span id="field_aarch64_fpcr_fieldset_0_fz16_fz16">When FEAT_FP16 is implemented:</span>  
Flushing denormalized numbers to zero control bit on half-precision data-processing instructions.

<table>
<thead>
<tr class="header">
<th><strong>FZ16</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>For some instructions, this bit disables flushing to zero of inputs and outputs that are half-precision denormalized numbers.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Flushing denormalized numbers to zero enabled.</p>
<p>For some instructions that do not convert a half-precision input to a higher precision output, this bit enables flushing to zero of inputs and outputs that are half-precision denormalized numbers.</p></td>
</tr>
</tbody>
</table>

For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">‘Flushing denormalized numbers to zero’</a> and the pseudocode of the floating-point instructions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_fpcr_fieldset_0_fz16_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_len">Len, bits \[18:16\]</span>  
This field has no function in AArch64 state, and nonzero values are ignored during execution in AArch64 state.

This field is included only for context saving and restoration of the AArch32 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a>.Len field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation implements FPSCR.{Stride, Len} as RAZ, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_ide">IDE, bit \[15\]</span>  
Input Denormal floating-point exception trap enable.

| **IDE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.IDC bit is set to 1.          |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.IDC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.IDE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When FEAT_TRAPFPE is not implemented, access to this field is RAZ/WI.

<!-- -->

<span id="field_AArch64_FPCR_fieldset_0_Reserved">Bit \[14\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fpcr_fieldset_0_ebf">EBF, bit \[13\]</span>  
<span id="field_aarch64_fpcr_fieldset_0_ebf_ebf">When FEAT_EBF16 is implemented:</span>  
The value of this bit controls the numeric behaviors of BFloat16 dot product calculations performed by the BFDOT, BFMMLA, BFMOPA, and BFMOPS instructions. If FEAT_SME2 is implemented, this also controls BFVDOT instruction.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.BF16 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-98-ID-AA64ZFR0-EL1--SVE-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64zfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-98-ID-AA64ZFR0-EL1--SVE-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64zfr0_el1">ID_AA64ZFR0_EL1</a>.BF16 are `'0010'`, the PE supports the FPCR.EBF field. Otherwise, FPCR.EBF is <span class="small">RES0</span>.

<table>
<thead>
<tr class="header">
<th><strong>EBF</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>These instructions use the standard BFloat16 behaviors:</p>
<ul>
<li>Ignoring the FPCR.RMode control and using the rounding mode defined for BFloat16. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-8-Rounding?lang=en#babdgead" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-8-Rounding?lang=en#babdgead">‘Round to Odd mode’</a>.</li>
<li>Flushing denormalized inputs and outputs to zero, as if the FPCR.FZ and FPCR.FIZ controls had the value <code>'1'</code>.</li>
<li>Performing unfused multiplies and additions with intermediate rounding of all products and sums.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>These instructions use the extended BFloat16 behaviors:</p>
<ul>
<li>Supporting all four IEEE 754 rounding modes selected by the FPCR.RMode control.</li>
<li>Optionally, flushing denormalized inputs and outputs to zero, as governed by the FPCR.FZ and FPCR.FIZ controls.</li>
<li>Performing a fused two-way sum-of-products for each pair of adjacent BFloat16 elements, without intermediate rounding of the products, but rounding the single-precision sum before addition to the accumulator.</li>
<li>Generating the default NaN as intermediate sum-of-products when any multiplier input is a NaN, or any product is infinity × 0.0, or there are infinite products with differing signs.</li>
<li>Generating an intermediate sum-of-products of the same infinity when there are infinite products all with the same sign.</li>
</ul></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_fpcr_fieldset_0_ebf_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_ixe">IXE, bit \[12\]</span>  
Inexact floating-point exception trap enable.

| **IXE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.IXC bit is set to 1.          |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.IXC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.IXE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When FEAT_TRAPFPE is not implemented, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_ufe">UFE, bit \[11\]</span>  
Underflow floating-point exception trap enable.

| **UFE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.UFC bit is set to 1.                                                                     |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs and is a denormalized number that has been flushed to zero, the PE does not update the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.UFC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.UFE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When FEAT_TRAPFPE is not implemented, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_ofe">OFE, bit \[10\]</span>  
Overflow floating-point exception trap enable.

| **OFE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.OFC bit is set to 1.          |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.OFC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.OFE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When FEAT_TRAPFPE is not implemented, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_dze">DZE, bit \[9\]</span>  
Divide by Zero floating-point exception trap enable.

| **DZE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.DZC bit is set to 1.          |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.DZC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.DZE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When FEAT_TRAPFPE is not implemented, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch64_fpcr_fieldset_0_ioe">IOE, bit \[8\]</span>  
Invalid Operation floating-point exception trap enable.

| **IOE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.IOC bit is set to 1.          |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.IOC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.IOE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When FEAT_TRAPFPE is not implemented, access to this field is RAZ/WI.

<!-- -->

Bits \[7:3\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fpcr_fieldset_0_nep">NEP, bit \[2\]</span>  
<span id="field_aarch64_fpcr_fieldset_0_nep_nep">When FEAT_AFP is implemented:</span>  
Controls how the output elements other than the lowest element of the vector are determined for Advanced SIMD scalar instructions.

<table>
<thead>
<tr class="header">
<th><strong>NEP</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Does not affect how the output elements other than the lowest are determined for Advanced SIMD scalar instructions.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>The output elements other than the lowest are taken from the following registers:</p>
<ul>
<li><p>For 3-input scalar versions of the FMLA (by element) and FMLS (by element) instructions, the &lt;Hd&gt;, &lt;Sd&gt;, or &lt;Dd&gt; register.</p></li>
<li><p>For 3-input versions of the FMADD, FMSUB, FNMADD, and FNMSUB instructions, the &lt;Ha&gt;, &lt;Sa&gt;, or &lt;Da&gt; register.</p></li>
<li><p>For 2-input scalar versions of the FACGE, FACGT, FCMEQ (register), FCMGE (register), and FCMGT (register) instructions, the &lt;Hm&gt;, &lt;Sm&gt;, or &lt;Dm&gt; register.</p></li>
<li><p>For 2-input scalar versions of the FABD, FADD (scalar), FDIV (scalar), FMAX (scalar), FMAXNM (scalar), FMIN (scalar), FMINNM (scalar), FMUL (by element), FMUL (scalar), FMULX (by element), FMULX, FNMUL (scalar), FRECPS, FRSQRTS, and FSUB (scalar) instructions, the &lt;Hn&gt;, &lt;Sn&gt;, or &lt;Dn&gt; register.</p></li>
<li><p>For 1-input scalar versions of the following instructions, the &lt;Hd&gt;, &lt;Sd&gt;, or &lt;Dd&gt; register:</p>
<ul>
<li><p>The (vector) versions of the FCVTAS, FCVTAU, FCVTMS, FCVTMU, FCVTNS, FCVTNU, FCVTPS, and FCVTPU instructions.</p></li>
<li><p>The (vector, fixed-point) and (vector, integer) versions of the FCVTZS, FCVTZU, SCVTF, and UCVTF instructions.</p></li>
<li><p>The (scalar) versions of the FABS, FNEG, FRINT32X, FRINT32Z, FRINT64X, FRINT64Z, FRINTA, FRINTI, FRINTM, FRINTN, FRINTP, FRINTX, FRINTZ, and FSQRT instructions.</p></li>
<li><p>The (scalar, fixed-point) and (scalar, integer) versions of the SCVTF and UCVTF instructions.</p></li>
<li><p>The BFCVT, FCVT, FCVTXN, FRECPE, FRECPX, and FRSQRTE instructions.</p></li>
</ul></li>
</ul></td>
</tr>
</tbody>
</table>

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.NEP is treated as 0 for all purposes other than a direct read or write of the FPCR.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_fpcr_fieldset_0_nep_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fpcr_fieldset_0_ah">AH, bit \[1\]</span>  
<span id="field_aarch64_fpcr_fieldset_0_ah_ah">When FEAT_AFP is implemented:</span>  
Alternate Handling. Controls alternate handling of floating-point numbers.

The Arm architecture supports two models for handling some of the corner cases of the floating-point behaviors, such as the nature of flushing of denormalized numbers, the detection of tininess and other exceptions and a range of other behaviors. The value of the FPCR.AH bit selects between these models.

For more information on the FPCR.AH bit, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">‘Flushing denormalized numbers to zero’</a>, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">‘Floating-point exceptions and exception traps’</a> and the pseudocode of the floating-point instructions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_fpcr_fieldset_0_ah_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fpcr_fieldset_0_fiz">FIZ, bit \[0\]</span>  
<span id="field_aarch64_fpcr_fieldset_0_fiz_fiz">When FEAT_AFP is implemented:</span>  
Flush Inputs to Zero. Controls whether single-precision, double-precision, and BFloat16 input operands that are denormalized numbers are flushed to zero.

| **FIZ** | **Meaning**                                                                                                                                                                                                                       |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | The flushing to zero of single-precision and double-precision denormalized inputs to floating-point instructions not enabled by this control, but other factors might cause the input denormalized numbers to be flushed to zero. |
| `'1'`   | Denormalized single-precision and double-precision inputs to most floating-point instructions flushed to zero.                                                                                                                    |

For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">‘Flushing denormalized numbers to zero’</a> and the pseudocode of the floating-point instructions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_fpcr_fieldset_0_fiz_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing FPCR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, FPCR`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0100'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TFP == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && CPACR_EL1().FPEN != '11' then
            if EL2Enabled() && EffectiveTGEforEL0Traps() == '1' then
                AArch64_SystemAccessTrap(EL2, 0x00);
            else
                AArch64_SystemAccessTrap(EL1, 0x07);
            end;
        elsif EffectivelyAtEL0InHost() && CPTR_EL2().FPEN != '11' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            X{64}(t) = DirectReadFPCR();
        end;
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL1, 0x07);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            X{64}(t) = DirectReadFPCR();
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            X{64}(t) = DirectReadFPCR();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TFP == '1' then
            AArch64_SystemAccessTrap(EL3, 0x07);
        else
            X{64}(t) = DirectReadFPCR();
        end;
    end;

###### `MSR FPCR, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0100'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TFP == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && CPACR_EL1().FPEN != '11' then
            if EL2Enabled() && EffectiveTGEforEL0Traps() == '1' then
                AArch64_SystemAccessTrap(EL2, 0x00);
            else
                AArch64_SystemAccessTrap(EL1, 0x07);
            end;
        elsif EffectivelyAtEL0InHost() && CPTR_EL2().FPEN != '11' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            DirectWriteFPCR(X{64}(t));
        end;
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL1, 0x07);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            DirectWriteFPCR(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            DirectWriteFPCR(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TFP == '1' then
            AArch64_SystemAccessTrap(EL3, 0x07);
        else
            DirectWriteFPCR(X{64}(t));
        end;
    end;
