##### ​D24.2.162
RMR_EL1, Reset Management Register (EL1)

##### D24.2.162 RMR_EL1, Reset Management Register (EL1)

The RMR_EL1 characteristics are:

Purpose  
When this register is implemented:

- A write to the register at EL1 can request a Warm reset.
- If EL1 can use all Execution states, this register specifies the Execution state that the PE boots into on a Warm reset.

<!-- -->

Configuration  
AArch64 System register RMR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-124-RMR--Reset-Management-Register?lang=en#reg_aarch32_rmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-124-RMR--Reset-Management-Register?lang=en#reg_aarch32_rmr">RMR[31:0]</a> when the highest implemented Exception level is EL1.

This register is present only when the highest implemented Exception level is EL1 and FEAT_AA64 is implemented. Otherwise, direct accesses to RMR_EL1 are <span class="small">UNDEFINED</span>.

When EL1 is the highest implemented Exception level:

- If EL1 can use all Execution states then this register must be implemented.
- If EL1 cannot use AArch32 then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the register is implemented.

<!-- -->

Attributes  
RMR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_rmr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a145?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a145" />

</div>

<span id="field_aarch64_rmr_el1_fieldset_0_reserved">Bits \[63:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_rmr_el1_fieldset_0_rr">RR, bit \[1\]</span>  
Reset Request. Setting this bit to 1 requests a Warm reset.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="fieldset_aarch64_rmr_el1_fieldset_0_aa64">AA64, bit \[0\]</span>  
<span id="field_aarch64_rmr_el1_fieldset_0_aa64_aa64">When Implementation can reset into AArch32 state:</span>  
Determines which Execution state the PE boots into after a Warm reset:

| **AA64** | **Meaning** |
|----------|-------------|
| `'0'`    | AArch32.    |
| `'1'`    | AArch64.    |

On coming out of the Warm reset, execution starts at the <span class="small">IMPLEMENTATION DEFINED</span> reset vector address of the specified Execution state.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'1'`.

<span id="field_aarch64_rmr_el1_fieldset_0_aa64_reserved">Otherwise:</span>  
Reserved, RAO/WI.

###### Accessing RMR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, RMR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1100'` | `'0000'` | `'010'` |

    if !(IsHighestEL(EL1) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL1 && IsHighestEL(EL1) then
        X{64}(t) = DirectReadRMR_EL1();
    else
        Undefined();
    end;

###### `MSR RMR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1100'` | `'0000'` | `'010'` |

    if !(IsHighestEL(EL1) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL1 && IsHighestEL(EL1) then
        DirectWriteRMR_EL1(X{64}(t));
    else
        Undefined();
    end;
