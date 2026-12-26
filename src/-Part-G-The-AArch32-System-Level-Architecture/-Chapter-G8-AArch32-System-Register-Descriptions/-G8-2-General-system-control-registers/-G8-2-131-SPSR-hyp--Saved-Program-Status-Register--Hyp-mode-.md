##### ​G8.2.131
SPSR_hyp, Saved Program Status Register (Hyp mode)

##### G8.2.131 SPSR_hyp, Saved Program Status Register (Hyp mode)

The SPSR_hyp characteristics are:

Purpose  
Holds the saved process state when an exception is taken to Hyp mode.

<!-- -->

Configuration  
AArch32 System register SPSR_hyp bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-22-SPSR-EL2--Saved-Program-Status-Register--EL2-?lang=en#reg_aarch64_spsr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-22-SPSR-EL2--Saved-Program-Status-Register--EL2-?lang=en#reg_aarch64_spsr_el2">SPSR_EL2[31:0]</a>.

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to SPSR_hyp are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
SPSR_hyp is a 32-bit register.

###### Field descriptions

<div id="aarch32_spsr_hyp_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2fc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2fc" />

</div>

<span id="field_aarch32_spsr_hyp_fieldset_0_n">N, bit \[31\]</span>  
Negative Condition flag. Set to the value of PSTATE.N on taking an exception to Hyp mode, and copied to PSTATE.N on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_z">Z, bit \[30\]</span>  
Zero Condition flag. Set to the value of PSTATE.Z on taking an exception to Hyp mode, and copied to PSTATE.Z on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_c">C, bit \[29\]</span>  
Carry Condition flag. Set to the value of PSTATE.C on taking an exception to Hyp mode, and copied to PSTATE.C on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_v">V, bit \[28\]</span>  
Overflow Condition flag. Set to the value of PSTATE.V on taking an exception to Hyp mode, and copied to PSTATE.V on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_q">Q, bit \[27\]</span>  
Overflow or saturation flag. Set to the value of PSTATE.Q on taking an exception to Hyp mode, and copied to PSTATE.Q on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_it">IT, bits \[15:10, 26:25\]</span>  
The IT field is split as follows:

- IT\[1:0\] is bits\[26:25\].
- IT\[7:2\] is bits\[15:10\].

If-Then. Set to the value of PSTATE.IT on taking an exception to Hyp mode, and copied to PSTATE.IT on executing an exception return operation in Hyp mode.

On executing an exception return operation in Hyp mode, SPSR_hyp.IT must contain a value that is valid for the instruction being returned to.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_reserved">Bit \[24\]</span>  
In previous versions of the architecture, the {J, T} bits determined the AArch32 Instruction set state.

Armv8 does not support either Jazelle state or T32EE state.

Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_spsr_hyp_fieldset_0_ssbs">SSBS, bit \[23\]</span>  
<span id="field_aarch32_spsr_hyp_fieldset_0_ssbs_ssbs">When FEAT_SSBS is implemented:</span>  
Speculative Store Bypass. Set to the value of PSTATE.SSBS on taking an exception to Hyp mode, and copied to PSTATE.SSBS on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_spsr_hyp_fieldset_0_ssbs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_spsr_hyp_fieldset_0_pan">PAN, bit \[22\]</span>  
<span id="field_aarch32_spsr_hyp_fieldset_0_pan_pan">When FEAT_PAN is implemented:</span>  
Privileged Access Never. Set to the value of PSTATE.PAN on taking an exception to Hyp mode, and copied to PSTATE.PAN on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_spsr_hyp_fieldset_0_pan_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_spsr_hyp_fieldset_0_dit">DIT, bit \[21\]</span>  
<span id="field_aarch32_spsr_hyp_fieldset_0_dit_dit">When FEAT_DIT is implemented:</span>  
Data Independent Timing. Set to the value of PSTATE.DIT on taking an exception to Hyp mode, and copied to PSTATE.DIT on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_spsr_hyp_fieldset_0_dit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_il">IL, bit \[20\]</span>  
Illegal Execution state. Set to the value of PSTATE.IL on taking an exception to Hyp mode, and copied to PSTATE.IL on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_ge">GE, bits \[19:16\]</span>  
Greater than or Equal flags. Set to the value of PSTATE.GE on taking an exception to Hyp mode, and copied to PSTATE.GE on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_e">E, bit \[9\]</span>  
Endianness. Set to the value of PSTATE.E on taking an exception to Hyp mode, and copied to PSTATE.E on executing an exception return operation in Hyp mode.

If the implementation does not support big-endian operation, SPSR_hyp.E is <span class="small">RES0</span>. If the implementation does not support little-endian operation, SPSR_hyp.E is <span class="small">RES1</span>. On executing an exception return operation in Hyp mode, if the implementation does not support big-endian operation at the Exception level being returned to, SPSR_hyp.E is <span class="small">RES0</span>, and if the implementation does not support little-endian operation at the Exception level being returned to, SPSR_hyp.E is <span class="small">RES1</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_a">A, bit \[8\]</span>  
SError exception mask. Set to the value of PSTATE.A on taking an exception to Hyp mode, and copied to PSTATE.A on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_i">I, bit \[7\]</span>  
IRQ interrupt mask. Set to the value of PSTATE.I on taking an exception to Hyp mode, and copied to PSTATE.I on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_f">F, bit \[6\]</span>  
FIQ interrupt mask. Set to the value of PSTATE.F on taking an exception to Hyp mode, and copied to PSTATE.F on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_t">T, bit \[5\]</span>  
T32 Instruction set state. Set to the value of PSTATE.T on taking an exception to Hyp mode, and copied to PSTATE.T on executing an exception return operation in Hyp mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_spsr_hyp_fieldset_0_m4_0">M\[4:0\], bits \[4:0\]</span>  
Mode. Set to the value of PSTATE.M\[4:0\] on taking an exception to Hyp mode, and copied to PSTATE.M\[4:0\] on executing an exception return operation in Hyp mode.

| **M\[4:0\]** | **Meaning** | **Applies when**             |
|--------------|-------------|------------------------------|
| `'10000'`    | User.       |                              |
| `'10001'`    | FIQ.        |                              |
| `'10010'`    | IRQ.        |                              |
| `'10011'`    | Supervisor. |                              |
| `'10111'`    | Abort.      |                              |
| `'11010'`    | Hyp.        | When FEAT_EL3 is implemented |
| `'11011'`    | Undefined.  |                              |
| `'11111'`    | System.     |                              |

Other values are reserved. If SPSR_hyp.M\[4:0\] has a Reserved value, or a value for an unimplemented Exception level, executing an exception return operation in Hyp mode is an illegal return event, as described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">‘Illegal return events from AArch32 state’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing SPSR_hyp

SPSR_hyp is accessible only in Monitor mode.

The MSR (register) and MRS instructions used to access SPSR_hyp are data-independent-time instructions as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS{<c>}{<q>} <Rd>, SPSR_hyp`

| **R** | **M** | **M1**   |
|-------|-------|----------|
| `'1'` | `'1'` | `'1110'` |

###### `MSR{<c>}{<q>} SPSR_hyp, <Rn>`

| **R** | **M** | **M1**   |
|-------|-------|----------|
| `'1'` | `'1'` | `'1110'` |
