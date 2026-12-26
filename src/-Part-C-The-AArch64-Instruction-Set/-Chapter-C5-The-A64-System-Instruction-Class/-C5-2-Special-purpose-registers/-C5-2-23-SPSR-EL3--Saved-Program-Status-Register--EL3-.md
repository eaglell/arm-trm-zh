##### ​C5.2.23
SPSR_EL3, Saved Program Status Register (EL3)

##### C5.2.23 SPSR_EL3, Saved Program Status Register (EL3)

The SPSR_EL3 characteristics are:

Purpose  
Holds the saved process state when an exception is taken to EL3.

<!-- -->

Configuration  
This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SPSR_EL3 are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
SPSR_EL3 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_spsr_el3_fieldset_0">When FEAT_AA32 is implemented and GetSPSR_EL3_M4() == `'1'`:</span>  
<div id="aarch64_spsr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2bc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2bc" />

</div>

An exception return from EL3 using AArch64 makes SPSR_EL3 become <span class="small">UNKNOWN</span>.

<span id="field_aarch64_spsr_el3_fieldset_0_reserved">Bits \[63:37\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_0_uinj">UINJ, bit \[36\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_0_uinj_uinj">When FEAT_UINJ is implemented:</span>  
Inject Undefined Instruction exception. Set to 0 on taking an exception to EL3, and copied to PSTATE.UINJ on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_uinj_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_SPSR_EL3_fieldset_0_Reserved">Bits \[35:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_spsr_el3_fieldset_0_n">N, bit \[31\]</span>  
Negative Condition flag. Set to the value of PSTATE.N on taking an exception to EL3, and copied to PSTATE.N on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_z">Z, bit \[30\]</span>  
Zero Condition flag. Set to the value of PSTATE.Z on taking an exception to EL3, and copied to PSTATE.Z on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_c">C, bit \[29\]</span>  
Carry Condition flag. Set to the value of PSTATE.C on taking an exception to EL3, and copied to PSTATE.C on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_v">V, bit \[28\]</span>  
Overflow Condition flag. Set to the value of PSTATE.V on taking an exception to EL3, and copied to PSTATE.V on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_q">Q, bit \[27\]</span>  
Overflow or saturation flag. Set to the value of PSTATE.Q on taking an exception to EL3, and copied to PSTATE.Q on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_it">IT, bits \[15:10, 26:25\]</span>  
The IT field is split as follows:

- IT\[1:0\] is bits\[26:25\].
- IT\[7:2\] is bits\[15:10\].

If-Then. Set to the value of PSTATE.IT on taking an exception to EL3, and copied to PSTATE.IT on executing an exception return operation in EL3.

On executing an exception return operation in EL3, SPSR_EL3.IT must contain a value that is valid for the instruction being returned to.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_spsr_el3_fieldset_0_dit">DIT, bit \[24\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_0_dit_dit">When FEAT_DIT is implemented:</span>  
Data Independent Timing. Set to the value of PSTATE.DIT on taking an exception to EL3, and copied to PSTATE.DIT on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_dit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_0_ssbs">SSBS, bit \[23\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_0_ssbs_ssbs">When FEAT_SSBS is implemented:</span>  
Speculative Store Bypass. Set to the value of PSTATE.SSBS on taking an exception to EL3, and copied to PSTATE.SSBS on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_ssbs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_0_pan">PAN, bit \[22\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_0_pan_pan">When FEAT_PAN is implemented:</span>  
Privileged Access Never. Set to the value of PSTATE.PAN on taking an exception to EL3, and copied to PSTATE.PAN on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_pan_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_spsr_el3_fieldset_0_ss">SS, bit \[21\]</span>  
Software Step. Set to the value of PSTATE.SS on taking an exception to EL3, and conditionally copied to PSTATE.SS on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_il">IL, bit \[20\]</span>  
Illegal Execution state. Set to the value of PSTATE.IL on taking an exception to EL3, and copied to PSTATE.IL on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_ge">GE, bits \[19:16\]</span>  
Greater than or Equal flags. Set to the value of PSTATE.GE on taking an exception to EL3, and copied to PSTATE.GE on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_e">E, bit \[9\]</span>  
Endianness. Set to the value of PSTATE.E on taking an exception to EL3, and copied to PSTATE.E on executing an exception return operation in EL3.

If the implementation does not support big-endian operation, SPSR_EL3.E is <span class="small">RES0</span>. If the implementation does not support little-endian operation, SPSR_EL3.E is <span class="small">RES1</span>. On executing an exception return operation in EL3, if the implementation does not support big-endian operation at the Exception level being returned to, SPSR_EL3.E is <span class="small">RES0</span>, and if the implementation does not support little-endian operation at the Exception level being returned to, SPSR_EL3.E is <span class="small">RES1</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_a">A, bit \[8\]</span>  
SError exception mask. Set to the value of PSTATE.A on taking an exception to EL3, and copied to PSTATE.A on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_i">I, bit \[7\]</span>  
IRQ interrupt mask. Set to the value of PSTATE.I on taking an exception to EL3, and copied to PSTATE.I on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_f">F, bit \[6\]</span>  
FIQ interrupt mask. Set to the value of PSTATE.F on taking an exception to EL3, and copied to PSTATE.F on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_t">T, bit \[5\]</span>  
T32 Instruction set state. Set to the value of PSTATE.T on taking an exception to EL3, and copied to PSTATE.T on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_m4">M\[4\], bit \[4\]</span>  
Execution state. Set to 1, the value of PSTATE.nRW, on taking an exception to EL3 from AArch32 state, and copied to PSTATE.nRW on executing an exception return operation in EL3.

| **M\[4\]** | **Meaning**              |
|------------|--------------------------|
| `'1'`      | AArch32 execution state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_0_m3_0">M\[3:0\], bits \[3:0\]</span>  
AArch32 Mode. Set to the value of PSTATE.M\[3:0\] on taking an exception to EL3, and copied to PSTATE.M\[3:0\] on executing an exception return operation in EL3.

| **M\[3:0\]** | **Meaning** | **Applies when**             |
|--------------|-------------|------------------------------|
| `'0000'`     | User.       |                              |
| `'0001'`     | FIQ.        |                              |
| `'0010'`     | IRQ.        |                              |
| `'0011'`     | Supervisor. |                              |
| `'0110'`     | Monitor.    | When FEAT_EL3 is implemented |
| `'0111'`     | Abort.      |                              |
| `'1010'`     | Hyp.        |                              |
| `'1011'`     | Undefined.  |                              |
| `'1111'`     | System.     |                              |

Other values are reserved. If SPSR_EL3.M\[3:0\] has a Reserved value, or a value for an unimplemented Exception level, executing an exception return operation in EL3 is an illegal return event, as described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-4-Exception-return?lang=en#mdsec_illegal_exception_returns_from_aarch64_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-4-Exception-return?lang=en#mdsec_illegal_exception_returns_from_aarch64_state">‘Illegal return events from AArch64 state’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_spsr_el3_fieldset_1">When GetSPSR_EL3_M4() == `'0'`:</span>  
<div id="aarch64_spsr_el3_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a94?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a94" />

</div>

An exception return from EL3 using AArch64 makes SPSR_EL3 become <span class="small">UNKNOWN</span>.

<span id="field_aarch64_spsr_el3_fieldset_1_reserved">Bits \[63:37\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_1_uinj">UINJ, bit \[36\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_1_uinj_uinj">When FEAT_UINJ is implemented:</span>  
Inject Undefined Instruction exception. Set to 0 on taking an exception to EL3, and copied to PSTATE.UINJ on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_uinj_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_1_pacm">PACM, bit \[35\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_1_pacm_pacm">When FEAT_PAuth_LR is implemented:</span>  
PACM. Set to the value of PSTATE.PACM on taking an exception to EL3, and copied to PSTATE.PACM on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_pacm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_1_exlock">EXLOCK, bit \[34\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_1_exlock_exlock">When FEAT_GCS is implemented:</span>  
Exception return state lock. Set to the value of PSTATE.EXLOCK on taking an exception to EL3, and copied to PSTATE.EXLOCK on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_exlock_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_SPSR_EL3_fieldset_1_Reserved">Bit \[33\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_1_pm">PM, bit \[32\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_1_pm_pm">When FEAT_EBEP is implemented, or FEAT_SPE_EXC is implemented, or FEAT_TRBE_EXC is implemented:</span>  
Profiling exception mask bit. Set to the value of PSTATE.PM on taking an exception to EL3, and copied to PSTATE.PM on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_pm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_spsr_el3_fieldset_1_n">N, bit \[31\]</span>  
Negative Condition flag. Set to the value of PSTATE.N on taking an exception to EL3, and copied to PSTATE.N on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_z">Z, bit \[30\]</span>  
Zero Condition flag. Set to the value of PSTATE.Z on taking an exception to EL3, and copied to PSTATE.Z on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_c">C, bit \[29\]</span>  
Carry Condition flag. Set to the value of PSTATE.C on taking an exception to EL3, and copied to PSTATE.C on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_v">V, bit \[28\]</span>  
Overflow Condition flag. Set to the value of PSTATE.V on taking an exception to EL3, and copied to PSTATE.V on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[27:26\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_1_tco">TCO, bit \[25\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_1_tco_tco">When FEAT_MTE is implemented:</span>  
Tag Check Override. Set to the value of PSTATE.TCO on taking an exception to EL3, and copied to PSTATE.TCO on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_tco_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_1_dit">DIT, bit \[24\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_1_dit_dit">When FEAT_DIT is implemented:</span>  
Data Independent Timing. Set to the value of PSTATE.DIT on taking an exception to EL3, and copied to PSTATE.DIT on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_dit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_1_uao">UAO, bit \[23\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_1_uao_uao">When FEAT_UAO is implemented:</span>  
User Access Override. Set to the value of PSTATE.UAO on taking an exception to EL3, and copied to PSTATE.UAO on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_uao_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_1_pan">PAN, bit \[22\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_1_pan_pan">When FEAT_PAN is implemented:</span>  
Privileged Access Never. Set to the value of PSTATE.PAN on taking an exception to EL3, and copied to PSTATE.PAN on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_pan_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_spsr_el3_fieldset_1_ss">SS, bit \[21\]</span>  
Software Step. Set to the value of PSTATE.SS on taking an exception to EL3, and conditionally copied to PSTATE.SS on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_il">IL, bit \[20\]</span>  
Illegal Execution state. Set to the value of PSTATE.IL on taking an exception to EL3, and copied to PSTATE.IL on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[19:14\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_1_allint">ALLINT, bit \[13\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_1_allint_allint">When FEAT_NMI is implemented:</span>  
All IRQ or FIQ interrupts mask. Set to the value of PSTATE.ALLINT on taking an exception to EL3, and copied to PSTATE.ALLINT on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_allint_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_1_ssbs">SSBS, bit \[12\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_1_ssbs_ssbs">When FEAT_SSBS is implemented:</span>  
Speculative Store Bypass. Set to the value of PSTATE.SSBS on taking an exception to EL3, and copied to PSTATE.SSBS on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_ssbs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_el3_fieldset_1_btype">BTYPE, bits \[11:10\]</span>  
<span id="field_aarch64_spsr_el3_fieldset_1_btype_btype">When FEAT_BTI is implemented:</span>  
Branch Type Indicator. Set to the value of PSTATE.BTYPE on taking an exception to EL3, and copied to PSTATE.BTYPE on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_btype_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_spsr_el3_fieldset_1_d">D, bit \[9\]</span>  
Debug exception mask. Set to the value of PSTATE.D on taking an exception to EL3, and copied to PSTATE.D on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_a">A, bit \[8\]</span>  
SError exception mask. Set to the value of PSTATE.A on taking an exception to EL3, and copied to PSTATE.A on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_i">I, bit \[7\]</span>  
IRQ interrupt mask. Set to the value of PSTATE.I on taking an exception to EL3, and copied to PSTATE.I on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_f">F, bit \[6\]</span>  
FIQ interrupt mask. Set to the value of PSTATE.F on taking an exception to EL3, and copied to PSTATE.F on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[5\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_spsr_el3_fieldset_1_m4">M\[4\], bit \[4\]</span>  
Execution state. Set to 0, the value of PSTATE.nRW, on taking an exception to EL3 from AArch64 state, and copied to PSTATE.nRW on executing an exception return operation in EL3.

| **M\[4\]** | **Meaning**              |
|------------|--------------------------|
| `'0'`      | AArch64 execution state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_el3_fieldset_1_m3_0">M\[3:0\], bits \[3:0\]</span>  
AArch64 Exception level and selected Stack Pointer.

| **M\[3:0\]** | **Meaning**             | **Applies when**             |
|--------------|-------------------------|------------------------------|
| `'0000'`     | EL0.                    |                              |
| `'0100'`     | EL1 with SP_EL0 (EL1t). |                              |
| `'0101'`     | EL1 with SP_EL1 (EL1h). |                              |
| `'1000'`     | EL2 with SP_EL0 (EL2t). |                              |
| `'1001'`     | EL2 with SP_EL2 (EL2h). |                              |
| `'1100'`     | EL3 with SP_EL0 (EL3t). | When FEAT_EL3 is implemented |
| `'1101'`     | EL3 with SP_EL3 (EL3h). | When FEAT_EL3 is implemented |

Other values are reserved. If SPSR_EL3.M\[3:0\] has a Reserved value, or a value for an unimplemented Exception level, executing an exception return operation in EL3 is an illegal return event, as described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-4-Exception-return?lang=en#mdsec_illegal_exception_returns_from_aarch64_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-4-Exception-return?lang=en#mdsec_illegal_exception_returns_from_aarch64_state">‘Illegal return events from AArch64 state’</a>.

The bits in this field are interpreted as follows:

- M\[3:2\] is set to the value of PSTATE.EL on taking an exception to EL3 and copied to PSTATE.EL on executing an exception return operation in EL3.
- M\[1\] is unused and is 0 for all non-reserved values.
- M\[0\] is set to the value of PSTATE.SP on taking an exception to EL3 and copied to PSTATE.SP on executing an exception return operation in EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing SPSR_EL3

The MSR (register) and MRS instructions used to access SPSR_EL3 are data-independent-time instructions as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SPSR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0100'` | `'0000'` | `'000'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSPSR_EL3();
    end;

###### `MSR SPSR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0100'` | `'0000'` | `'000'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_GCS) && GetCurrentEXLOCKEN() && !Halted() && PSTATE.EXLOCK == '1' then
            EXLOCKException();
        else
            DirectWriteSPSR_EL3(X{64}(t));
        end;
    end;
