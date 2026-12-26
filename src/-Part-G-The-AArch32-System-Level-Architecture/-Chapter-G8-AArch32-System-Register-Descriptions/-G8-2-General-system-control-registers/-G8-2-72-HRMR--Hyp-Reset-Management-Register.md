##### ​G8.2.72
HRMR, Hyp Reset Management Register

##### G8.2.72 HRMR, Hyp Reset Management Register

The HRMR characteristics are:

Purpose  
If EL2 is the highest implemented Exception level and this register is implemented:

- A write to the register at EL2 can request a Warm reset.
- If EL2 can use AArch32 and AArch64, this register specifies the Execution state that the PE boots into on a Warm reset.

<!-- -->

Configuration  
AArch32 System register HRMR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-163-RMR-EL2--Reset-Management-Register--EL2-?lang=en#reg_aarch64_rmr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-163-RMR-EL2--Reset-Management-Register--EL2-?lang=en#reg_aarch64_rmr_el2">RMR_EL2[31:0]</a>.

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to HRMR are <span class="small">UNDEFINED</span>.

Only implemented if EL2 is the highest implemented Exception level. In this case:

- If EL2 can use AArch32 and AArch64 then this register must be implemented.
- If EL2 cannot use AArch64 then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the register is implemented.

<!-- -->

Attributes  
HRMR is a 32-bit register.

###### Field descriptions

<div id="aarch32_hrmr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a21e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a21e" />

</div>

<span id="field_aarch32_hrmr_fieldset_0_reserved">Bits \[31:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_hrmr_fieldset_0_rr">RR, bit \[1\]</span>  
Reset Request. Setting this bit to 1 requests a Warm reset.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="fieldset_aarch32_hrmr_fieldset_0_aa64">AA64, bit \[0\]</span>  
<span id="field_aarch32_hrmr_fieldset_0_aa64_aa64">When Implementation can reset into AArch64 state:</span>  
Determines which Execution state the PE boots into after a Warm reset:

| **AA64** | **Meaning** |
|----------|-------------|
| `'0'`    | AArch32.    |
| `'1'`    | AArch64.    |

On coming out of the Warm reset, execution starts at the <span class="small">IMPLEMENTATION DEFINED</span> reset vector address of the specified Execution state.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_aarch32_hrmr_fieldset_0_aa64_reserved">Otherwise:</span>  
Reserved, RAZ/WI.

###### Accessing HRMR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'1100'` | `'0000'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL1 && EL2Enabled() && IsHighestEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif PSTATE.EL == EL1 && EL2Enabled() && IsHighestEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif PSTATE.EL == EL2 && IsHighestEL(EL2) then
        R(t) = DirectReadHRMR();
    else
        Undefined();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'1100'` | `'0000'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL1 && EL2Enabled() && IsHighestEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif PSTATE.EL == EL1 && EL2Enabled() && IsHighestEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif PSTATE.EL == EL2 && IsHighestEL(EL2) then
        DirectWriteHRMR(R(t));
    else
        Undefined();
    end;
