##### ​D24.3.14
DSPSR_EL0, Debug Saved Program Status Register

##### D24.3.14 DSPSR_EL0, Debug Saved Program Status Register

The DSPSR_EL0 characteristics are:

Purpose  
Holds the saved process state for Debug state. On entering Debug state, PSTATE information is written to this register. On exiting Debug state, values are copied from this register to PSTATE.

<!-- -->

Configuration  
AArch64 System register DSPSR_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-30-DSPSR--Debug-Saved-Program-Status-Register?lang=en#reg_aarch32_dspsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-30-DSPSR--Debug-Saved-Program-Status-Register?lang=en#reg_aarch32_dspsr">DSPSR[31:0]</a>.

AArch64 System register DSPSR_EL0 bits \[63:32\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2">DSPSR2[31:0]</a> when FEAT_Debugv8p9 is implemented.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DSPSR_EL0 are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
DSPSR_EL0 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_dspsr_el0_fieldset_0">When FEAT_AA32 is implemented and exiting Debug state to AArch32 state:</span>  
<div id="aarch64_dspsr_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8fc?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8fc" />

</div>

<span id="field_aarch64_dspsr_el0_fieldset_0_reserved">Bits \[63:37\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_0_uinj">UINJ, bit \[36\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_0_uinj_uinj">When FEAT_UINJ is implemented:</span>  
Inject Undefined Instruction exception. Copied to PSTATE.UINJ on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_uinj_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_DSPSR_EL0_fieldset_0_Reserved">Bits \[35:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dspsr_el0_fieldset_0_n">N, bit \[31\]</span>  
Negative Condition flag. Copied to PSTATE.N on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_z">Z, bit \[30\]</span>  
Zero Condition flag. Copied to PSTATE.Z on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_c">C, bit \[29\]</span>  
Carry Condition flag. Copied to PSTATE.C on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_v">V, bit \[28\]</span>  
Overflow Condition flag. Copied to PSTATE.V on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_q">Q, bit \[27\]</span>  
Overflow or saturation flag. Copied to PSTATE.Q on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_it">IT, bits \[15:10, 26:25\]</span>  
The IT field is split as follows:

- IT\[1:0\] is bits\[26:25\].
- IT\[7:2\] is bits\[15:10\].

If-Then. Copied to PSTATE.IT on exiting Debug state.

On exiting Debug state, DSPSR_EL0.IT must contain a value that is valid for the instruction being returned to.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_dspsr_el0_fieldset_0_dit">DIT, bit \[24\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_0_dit_dit">When FEAT_DIT is implemented:</span>  
Data Independent Timing. Copied to PSTATE.DIT on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_dit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_0_ssbs">SSBS, bit \[23\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_0_ssbs_ssbs">When FEAT_SSBS is implemented:</span>  
Speculative Store Bypass. Copied to PSTATE.SSBS on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_ssbs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_0_pan">PAN, bit \[22\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_0_pan_pan">When FEAT_PAN is implemented:</span>  
Privileged Access Never. Copied to PSTATE.PAN on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_pan_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dspsr_el0_fieldset_0_ss">SS, bit \[21\]</span>  
Software Step. Copied to PSTATE.SS on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_il">IL, bit \[20\]</span>  
Illegal Execution state. Copied to PSTATE.IL on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_ge">GE, bits \[19:16\]</span>  
Greater than or Equal flags. Copied to PSTATE.GE on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_e">E, bit \[9\]</span>  
Endianness. Copied to PSTATE.E on exiting Debug state.

If the implementation does not support big-endian operation, DSPSR_EL0.E is <span class="small">RES0</span>. If the implementation does not support little-endian operation, DSPSR_EL0.E is <span class="small">RES1</span>. On exiting Debug state, if the implementation does not support big-endian operation at the Exception level being returned to, DSPSR_EL0.E is <span class="small">RES0</span>, and if the implementation does not support little-endian operation at the Exception level being returned to, DSPSR_EL0.E is <span class="small">RES1</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_a">A, bit \[8\]</span>  
SError exception mask. Copied to PSTATE.A on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_i">I, bit \[7\]</span>  
IRQ interrupt mask. Copied to PSTATE.I on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_f">F, bit \[6\]</span>  
FIQ interrupt mask. Copied to PSTATE.F on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_t">T, bit \[5\]</span>  
T32 Instruction set state. Copied to PSTATE.T on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_m4">M\[4\], bit \[4\]</span>  
Execution state. Copied to PSTATE.nRW on exiting Debug state.

| **M\[4\]** | **Meaning**              |
|------------|--------------------------|
| `'1'`      | AArch32 execution state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_0_m3_0">M\[3:0\], bits \[3:0\]</span>  
AArch32 Mode. Copied to PSTATE.M\[3:0\] on exiting Debug state.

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

Other values are reserved. If DSPSR_EL0.M\[3:0\] has a Reserved value, or a value for an unimplemented Exception level, exiting Debug state is an illegal return event, as described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-4-Exception-return?lang=en#mdsec_illegal_exception_returns_from_aarch64_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-4-Exception-return?lang=en#mdsec_illegal_exception_returns_from_aarch64_state">‘Illegal return events from AArch64 state’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_dspsr_el0_fieldset_1">When FEAT_AA64 is implemented and entering or exiting Debug state from or to AArch64 state:</span>  
<div id="aarch64_dspsr_el0_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a599?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a599" />

</div>

<span id="field_aarch64_dspsr_el0_fieldset_1_reserved">Bits \[63:37\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_1_uinj">UINJ, bit \[36\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_1_uinj_uinj">When FEAT_UINJ is implemented:</span>  
Inject Undefined Instruction exception. Set to the value of PSTATE.UINJ on entering Debug state, and copied to PSTATE.UINJ on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_uinj_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_1_pacm">PACM, bit \[35\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_1_pacm_pacm">When FEAT_PAuth_LR is implemented:</span>  
PACM. Set to the value of PSTATE.PACM on entering Debug state, and copied to PSTATE.PACM on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_pacm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_1_exlock">EXLOCK, bit \[34\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_1_exlock_exlock">When FEAT_GCS is implemented:</span>  
Exception return state lock. Set to the value of PSTATE.EXLOCK on entering Debug state, and copied to PSTATE.EXLOCK on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_exlock_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_DSPSR_EL0_fieldset_1_Reserved">Bit \[33\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_1_pm">PM, bit \[32\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_1_pm_pm">When FEAT_EBEP is implemented, or FEAT_SPE_EXC is implemented, or FEAT_TRBE_EXC is implemented:</span>  
Profiling exception mask bit. Set to the value of PSTATE.PM on entering Debug state, and copied to PSTATE.PM on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_pm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dspsr_el0_fieldset_1_n">N, bit \[31\]</span>  
Negative Condition flag. Set to the value of PSTATE.N on entering Debug state, and copied to PSTATE.N on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_z">Z, bit \[30\]</span>  
Zero Condition flag. Set to the value of PSTATE.Z on entering Debug state, and copied to PSTATE.Z on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_c">C, bit \[29\]</span>  
Carry Condition flag. Set to the value of PSTATE.C on entering Debug state, and copied to PSTATE.C on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_v">V, bit \[28\]</span>  
Overflow Condition flag. Set to the value of PSTATE.V on entering Debug state, and copied to PSTATE.V on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[27:26\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_1_tco">TCO, bit \[25\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_1_tco_tco">When FEAT_MTE is implemented:</span>  
Tag Check Override. Set to the value of PSTATE.TCO on entering Debug state, and copied to PSTATE.TCO on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_tco_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_1_dit">DIT, bit \[24\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_1_dit_dit">When FEAT_DIT is implemented:</span>  
Data Independent Timing. Set to the value of PSTATE.DIT on entering Debug state, and copied to PSTATE.DIT on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_dit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_1_uao">UAO, bit \[23\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_1_uao_uao">When FEAT_UAO is implemented:</span>  
User Access Override. Set to the value of PSTATE.UAO on entering Debug state, and copied to PSTATE.UAO on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_uao_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_1_pan">PAN, bit \[22\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_1_pan_pan">When FEAT_PAN is implemented:</span>  
Privileged Access Never. Set to the value of PSTATE.PAN on entering Debug state, and copied to PSTATE.PAN on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_pan_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dspsr_el0_fieldset_1_ss">SS, bit \[21\]</span>  
Software Step. Set to the value of PSTATE.SS on entering Debug state, and conditionally copied to PSTATE.SS on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_il">IL, bit \[20\]</span>  
Illegal Execution state. Set to the value of PSTATE.IL on entering Debug state, and copied to PSTATE.IL on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[19:14\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_1_allint">ALLINT, bit \[13\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_1_allint_allint">When FEAT_NMI is implemented:</span>  
All IRQ or FIQ interrupts mask. Set to the value of PSTATE.ALLINT on entering Debug state, and copied to PSTATE.ALLINT on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_allint_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_1_ssbs">SSBS, bit \[12\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_1_ssbs_ssbs">When FEAT_SSBS is implemented:</span>  
Speculative Store Bypass. Set to the value of PSTATE.SSBS on entering Debug state, and copied to PSTATE.SSBS on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_ssbs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_dspsr_el0_fieldset_1_btype">BTYPE, bits \[11:10\]</span>  
<span id="field_aarch64_dspsr_el0_fieldset_1_btype_btype">When FEAT_BTI is implemented:</span>  
Branch Type Indicator. Set to the value of PSTATE.BTYPE on entering Debug state, and copied to PSTATE.BTYPE on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_btype_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dspsr_el0_fieldset_1_d">D, bit \[9\]</span>  
Debug exception mask. Set to the value of PSTATE.D on entering Debug state, and copied to PSTATE.D on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_a">A, bit \[8\]</span>  
SError exception mask. Set to the value of PSTATE.A on entering Debug state, and copied to PSTATE.A on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_i">I, bit \[7\]</span>  
IRQ interrupt mask. Set to the value of PSTATE.I on entering Debug state, and copied to PSTATE.I on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_f">F, bit \[6\]</span>  
FIQ interrupt mask. Set to the value of PSTATE.F on entering Debug state, and copied to PSTATE.F on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[5\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dspsr_el0_fieldset_1_m4">M\[4\], bit \[4\]</span>  
Execution state. Set to 0, the value of PSTATE.nRW, on entering Debug state from AArch64 state, and copied to PSTATE.nRW on exiting Debug state.

| **M\[4\]** | **Meaning**              |
|------------|--------------------------|
| `'0'`      | AArch64 execution state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dspsr_el0_fieldset_1_m3_0">M\[3:0\], bits \[3:0\]</span>  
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

Other values are reserved. If DSPSR_EL0.M\[3:0\] has a Reserved value, or a value for an unimplemented Exception level, exiting Debug state is an illegal return event, as described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-4-Exception-return?lang=en#mdsec_illegal_exception_returns_from_aarch64_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-4-Exception-return?lang=en#mdsec_illegal_exception_returns_from_aarch64_state">‘Illegal return events from AArch64 state’</a>.

The bits in this field are interpreted as follows:

- M\[3:2\] is set to the value of PSTATE.EL on entering Debug state and copied to PSTATE.EL on exiting Debug state.
- M\[1\] is unused and is 0 for all non-reserved values.
- M\[0\] is set to the value of PSTATE.SP on entering Debug state and copied to PSTATE.SP on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing DSPSR_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, DSPSR_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !Halted() then
        Undefined();
    else
        X{64}(t) = DirectReadDSPSR_EL0();
    end;

###### `MSR DSPSR_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !Halted() then
        Undefined();
    else
        DirectWriteDSPSR_EL0(X{64}(t));
    end;
