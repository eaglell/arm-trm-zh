##### ​G8.3.30
DSPSR, Debug Saved Program Status Register

##### G8.3.30 DSPSR, Debug Saved Program Status Register

The DSPSR characteristics are:

Purpose  
Holds the saved process state for Debug state. On entering Debug state, PSTATE information is written to this register. On exiting Debug state, values are copied from this register to PSTATE.

<!-- -->

Configuration  
AArch32 System register DSPSR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0">DSPSR_EL0[31:0]</a>.

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to DSPSR are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
DSPSR is a 32-bit register.

###### Field descriptions

<div id="aarch32_dspsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a76f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a76f" />

</div>

<span id="field_aarch32_dspsr_fieldset_0_n">N, bit \[31\]</span>  
Negative Condition flag. Set to the value of PSTATE.N on entering Debug state, and copied to PSTATE.N on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_z">Z, bit \[30\]</span>  
Zero Condition flag. Set to the value of PSTATE.Z on entering Debug state, and copied to PSTATE.Z on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_c">C, bit \[29\]</span>  
Carry Condition flag. Set to the value of PSTATE.C on entering Debug state, and copied to PSTATE.C on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_v">V, bit \[28\]</span>  
Overflow Condition flag. Set to the value of PSTATE.V on entering Debug state, and copied to PSTATE.V on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_q">Q, bit \[27\]</span>  
Overflow or saturation flag. Set to the value of PSTATE.Q on entering Debug state, and copied to PSTATE.Q on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_it">IT, bits \[15:10, 26:25\]</span>  
The IT field is split as follows:

- IT\[1:0\] is bits\[26:25\].
- IT\[7:2\] is bits\[15:10\].

If-Then. Set to the value of PSTATE.IT on entering Debug state, and copied to PSTATE.IT on exiting Debug state.

On exiting Debug state, DSPSR.IT must contain a value that is valid for the instruction being returned to.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch32_dspsr_fieldset_0_dit">DIT, bit \[24\]</span>  
<span id="field_aarch32_dspsr_fieldset_0_dit_dit">When FEAT_DIT is implemented:</span>  
Data Independent Timing. Set to the value of PSTATE.DIT on entering Debug state, and copied to PSTATE.DIT on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dspsr_fieldset_0_dit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_dspsr_fieldset_0_ssbs">SSBS, bit \[23\]</span>  
<span id="field_aarch32_dspsr_fieldset_0_ssbs_ssbs">When FEAT_SSBS is implemented:</span>  
Speculative Store Bypass. Set to the value of PSTATE.SSBS on entering Debug state, and copied to PSTATE.SSBS on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dspsr_fieldset_0_ssbs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_dspsr_fieldset_0_pan">PAN, bit \[22\]</span>  
<span id="field_aarch32_dspsr_fieldset_0_pan_pan">When FEAT_PAN is implemented:</span>  
Privileged Access Never. Set to the value of PSTATE.PAN on entering Debug state, and copied to PSTATE.PAN on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_dspsr_fieldset_0_pan_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_ss">SS, bit \[21\]</span>  
Software Step. Set to the value of PSTATE.SS on entering Debug state, and conditionally copied to PSTATE.SS on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_il">IL, bit \[20\]</span>  
Illegal Execution state. Set to the value of PSTATE.IL on entering Debug state, and copied to PSTATE.IL on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_ge">GE, bits \[19:16\]</span>  
Greater than or Equal flags. Set to the value of PSTATE.GE on entering Debug state, and copied to PSTATE.GE on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_e">E, bit \[9\]</span>  
Endianness. Set to the value of PSTATE.E on entering Debug state, and copied to PSTATE.E on exiting Debug state.

If the implementation does not support big-endian operation, DSPSR.E is <span class="small">RES0</span>. If the implementation does not support little-endian operation, DSPSR.E is <span class="small">RES1</span>. On exiting Debug state, if the implementation does not support big-endian operation at the Exception level being returned to, DSPSR.E is <span class="small">RES0</span>, and if the implementation does not support little-endian operation at the Exception level being returned to, DSPSR.E is <span class="small">RES1</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_a">A, bit \[8\]</span>  
SError exception mask. Set to the value of PSTATE.A on entering Debug state, and copied to PSTATE.A on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_i">I, bit \[7\]</span>  
IRQ interrupt mask. Set to the value of PSTATE.I on entering Debug state, and copied to PSTATE.I on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_f">F, bit \[6\]</span>  
FIQ interrupt mask. Set to the value of PSTATE.F on entering Debug state, and copied to PSTATE.F on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_t">T, bit \[5\]</span>  
T32 Instruction set state. Set to the value of PSTATE.T on entering Debug state, and copied to PSTATE.T on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_dspsr_fieldset_0_m4_0">M\[4:0\], bits \[4:0\]</span>  
Mode. Set to the value of PSTATE.M\[4:0\] on entering Debug state, and copied to PSTATE.M\[4:0\] on exiting Debug state.

| **M\[4:0\]** | **Meaning** | **Applies when**             |
|--------------|-------------|------------------------------|
| `'10000'`    | User.       |                              |
| `'10001'`    | FIQ.        |                              |
| `'10010'`    | IRQ.        |                              |
| `'10011'`    | Supervisor. |                              |
| `'10110'`    | Monitor.    | When FEAT_EL3 is implemented |
| `'10111'`    | Abort.      |                              |
| `'11010'`    | Hyp.        | When FEAT_EL3 is implemented |
| `'11011'`    | Undefined.  |                              |
| `'11111'`    | System.     |                              |

Other values are reserved. If DSPSR.M\[4:0\] has a Reserved value, or a value for an unimplemented Exception level, exiting Debug state is an illegal return event, as described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">‘Illegal return events from AArch32 state’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing DSPSR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'011'`  | `'0100'` | `'0101'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif !Halted() then
        Undefined();
    else
        R(t) = DirectReadDSPSR();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'011'`  | `'0100'` | `'0101'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif !Halted() then
        Undefined();
    else
        DirectWriteDSPSR(R(t));
    end;
