##### ​D24.2.163
RMR_EL2, Reset Management Register (EL2)

##### D24.2.163 RMR_EL2, Reset Management Register (EL2)

The RMR_EL2 characteristics are:

Purpose  
When this register is implemented:

- A write to the register at EL2 can request a Warm reset.
- If EL2 can use all Execution states, this register specifies the Execution state that the PE boots into on a Warm reset.

<!-- -->

Configuration  
AArch64 System register RMR_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-72-HRMR--Hyp-Reset-Management-Register?lang=en#reg_aarch32_hrmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-72-HRMR--Hyp-Reset-Management-Register?lang=en#reg_aarch32_hrmr">HRMR[31:0]</a>.

This register is present only when the highest implemented Exception level is EL2 and FEAT_AA64 is implemented. Otherwise, direct accesses to RMR_EL2 are <span class="small">UNDEFINED</span>.

When EL2 is the highest implemented Exception level:

- If EL2 can use all Execution states then this register must be implemented.
- If EL2 cannot use AArch32 then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the register is implemented.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
RMR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_rmr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1a9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1a9" />

</div>

<span id="field_aarch64_rmr_el2_fieldset_0_reserved">Bits \[63:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_rmr_el2_fieldset_0_rr">RR, bit \[1\]</span>  
Reset Request. Setting this bit to 1 requests a Warm reset.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="fieldset_aarch64_rmr_el2_fieldset_0_aa64">AA64, bit \[0\]</span>  
<span id="field_aarch64_rmr_el2_fieldset_0_aa64_aa64">When Implementation can reset into AArch32 state:</span>  
Determines which Execution state the PE boots into after a Warm reset:

| **AA64** | **Meaning** |
|----------|-------------|
| `'0'`    | AArch32.    |
| `'1'`    | AArch64.    |

On coming out of the Warm reset, execution starts at the <span class="small">IMPLEMENTATION DEFINED</span> reset vector address of the specified Execution state.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'1'`.

<span id="field_aarch64_rmr_el2_fieldset_0_aa64_reserved">Otherwise:</span>  
Reserved, RAO/WI.

###### Accessing RMR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, RMR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1100'` | `'0000'` | `'010'` |

    if !(IsHighestEL(EL2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL1 && IsHighestEL(EL2) && EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif PSTATE.EL == EL2 && IsHighestEL(EL2) then
        X{64}(t) = DirectReadRMR_EL2();
    else
        Undefined();
    end;

###### `MSR RMR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1100'` | `'0000'` | `'010'` |

    if !(IsHighestEL(EL2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL1 && IsHighestEL(EL2) && EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif PSTATE.EL == EL2 && IsHighestEL(EL2) then
        DirectWriteRMR_EL2(X{64}(t));
    else
        Undefined();
    end;
