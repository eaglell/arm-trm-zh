##### ​C5.2.26
SPSR_und, Saved Program Status Register (Undefined mode)

##### C5.2.26 SPSR_und, Saved Program Status Register (Undefined mode)

The SPSR_und characteristics are:

Purpose  
Holds the saved process state when an exception is taken to Undefined mode.

<!-- -->

Configuration  
AArch64 System register SPSR_und bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-135-SPSR-und--Saved-Program-Status-Register--Undefined-mode-?lang=en#reg_aarch32_spsr_und" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-135-SPSR-und--Saved-Program-Status-Register--Undefined-mode-?lang=en#reg_aarch32_spsr_und">SPSR_und[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to SPSR_und are <span class="small">UNDEFINED</span>.

If EL1 only supports execution in AArch64 state, this register is <span class="small">RES0</span> from EL2 and EL3.

This register is a Special-purpose register.

<!-- -->

Attributes  
SPSR_und is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_spsr_und_fieldset_0">When FEAT_AA32EL1 is not implemented:</span>  
<div id="aarch64_spsr_und_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b185?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b185" />

</div>

<span id="field_aarch64_spsr_und_fieldset_0_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_spsr_und_fieldset_1">Otherwise:</span>  
<div id="aarch64_spsr_und_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae68?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae68" />

</div>

<span id="field_aarch64_spsr_und_fieldset_1_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_spsr_und_fieldset_1_n">N, bit \[31\]</span>  
Negative Condition flag. Set to the value of PSTATE.N on taking an exception to Undefined mode, and copied to PSTATE.N on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_z">Z, bit \[30\]</span>  
Zero Condition flag. Set to the value of PSTATE.Z on taking an exception to Undefined mode, and copied to PSTATE.Z on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_c">C, bit \[29\]</span>  
Carry Condition flag. Set to the value of PSTATE.C on taking an exception to Undefined mode, and copied to PSTATE.C on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_v">V, bit \[28\]</span>  
Overflow Condition flag. Set to the value of PSTATE.V on taking an exception to Undefined mode, and copied to PSTATE.V on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_q">Q, bit \[27\]</span>  
Overflow or saturation flag. Set to the value of PSTATE.Q on taking an exception to Undefined mode, and copied to PSTATE.Q on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_it">IT, bits \[15:10, 26:25\]</span>  
The IT field is split as follows:

- IT\[1:0\] is bits\[26:25\].
- IT\[7:2\] is bits\[15:10\].

If-Then. Set to the value of PSTATE.IT on taking an exception to Undefined mode, and copied to PSTATE.IT on executing an exception return operation in Undefined mode.

On executing an exception return operation in Undefined mode, SPSR_und.IT must contain a value that is valid for the instruction being returned to.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_SPSR_und_fieldset_1_Reserved">Bit \[24\]</span>  
In previous versions of the architecture, the {J, T} bits determined the AArch32 Instruction set state.

Armv8 does not support either Jazelle state or T32EE state.

Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_und_fieldset_1_ssbs">SSBS, bit \[23\]</span>  
<span id="field_aarch64_spsr_und_fieldset_1_ssbs_ssbs">When FEAT_SSBS is implemented:</span>  
Speculative Store Bypass. Set to the value of PSTATE.SSBS on taking an exception to Undefined mode, and copied to PSTATE.SSBS on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_ssbs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_und_fieldset_1_pan">PAN, bit \[22\]</span>  
<span id="field_aarch64_spsr_und_fieldset_1_pan_pan">When FEAT_PAN is implemented:</span>  
Privileged Access Never. Set to the value of PSTATE.PAN on taking an exception to Undefined mode, and copied to PSTATE.PAN on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_pan_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_spsr_und_fieldset_1_dit">DIT, bit \[21\]</span>  
<span id="field_aarch64_spsr_und_fieldset_1_dit_dit">When FEAT_DIT is implemented:</span>  
Data Independent Timing. Set to the value of PSTATE.DIT on taking an exception to Undefined mode, and copied to PSTATE.DIT on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_dit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_spsr_und_fieldset_1_il">IL, bit \[20\]</span>  
Illegal Execution state. Set to the value of PSTATE.IL on taking an exception to Undefined mode, and copied to PSTATE.IL on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_ge">GE, bits \[19:16\]</span>  
Greater than or Equal flags. Set to the value of PSTATE.GE on taking an exception to Undefined mode, and copied to PSTATE.GE on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_e">E, bit \[9\]</span>  
Endianness. Set to the value of PSTATE.E on taking an exception to Undefined mode, and copied to PSTATE.E on executing an exception return operation in Undefined mode.

If the implementation does not support big-endian operation, SPSR_und.E is <span class="small">RES0</span>. If the implementation does not support little-endian operation, SPSR_und.E is <span class="small">RES1</span>. On executing an exception return operation in Undefined mode, if the implementation does not support big-endian operation at the Exception level being returned to, SPSR_und.E is <span class="small">RES0</span>, and if the implementation does not support little-endian operation at the Exception level being returned to, SPSR_und.E is <span class="small">RES1</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_a">A, bit \[8\]</span>  
SError exception mask. Set to the value of PSTATE.A on taking an exception to Undefined mode, and copied to PSTATE.A on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_i">I, bit \[7\]</span>  
IRQ interrupt mask. Set to the value of PSTATE.I on taking an exception to Undefined mode, and copied to PSTATE.I on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_f">F, bit \[6\]</span>  
FIQ interrupt mask. Set to the value of PSTATE.F on taking an exception to Undefined mode, and copied to PSTATE.F on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_t">T, bit \[5\]</span>  
T32 Instruction set state. Set to the value of PSTATE.T on taking an exception to Undefined mode, and copied to PSTATE.T on executing an exception return operation in Undefined mode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_spsr_und_fieldset_1_m4_0">M\[4:0\], bits \[4:0\]</span>  
Mode. Set to the value of PSTATE.M\[4:0\] on taking an exception to Undefined mode, and copied to PSTATE.M\[4:0\] on executing an exception return operation in Undefined mode.

| **M\[4:0\]** | **Meaning** |
|--------------|-------------|
| `'10000'`    | User.       |
| `'10001'`    | FIQ.        |
| `'10010'`    | IRQ.        |
| `'10011'`    | Supervisor. |
| `'10111'`    | Abort.      |
| `'11011'`    | Undefined.  |
| `'11111'`    | System.     |

Other values are reserved. If SPSR_und.M\[4:0\] has a Reserved value, or a value for an unimplemented Exception level, executing an exception return operation in Undefined mode is an illegal return event, as described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">‘Illegal return events from AArch32 state’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing SPSR_und

The MSR (register) and MRS instructions used to access SPSR_und are data-independent-time instructions as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SPSR_und`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0100'` | `'0011'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadSPSR_und();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSPSR_und();
    end;

###### `MSR SPSR_und, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0100'` | `'0011'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteSPSR_und(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteSPSR_und(X{64}(t));
    end;
