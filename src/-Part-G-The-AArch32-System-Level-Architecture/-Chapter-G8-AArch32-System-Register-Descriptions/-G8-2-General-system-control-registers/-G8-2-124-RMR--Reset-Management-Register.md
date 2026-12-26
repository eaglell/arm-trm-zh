##### ​G8.2.124
RMR, Reset Management Register

##### G8.2.124 RMR, Reset Management Register

The RMR characteristics are:

Purpose  
If EL1 or EL3 is the highest implemented Exception level and this register is implemented:

- A write to the register at the highest implemented Exception level can request a Warm reset.
- If the highest implemented Exception level can use AArch32 and AArch64, this register specifies the Execution state that the PE boots into on a Warm reset.

<!-- -->

Configuration  
AArch32 System register RMR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-162-RMR-EL1--Reset-Management-Register--EL1-?lang=en#reg_aarch64_rmr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-162-RMR-EL1--Reset-Management-Register--EL1-?lang=en#reg_aarch64_rmr_el1">RMR_EL1[31:0]</a> when the highest implemented Exception level is EL1.

AArch32 System register RMR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-164-RMR-EL3--Reset-Management-Register--EL3-?lang=en#reg_aarch64_rmr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-164-RMR-EL3--Reset-Management-Register--EL3-?lang=en#reg_aarch64_rmr_el3">RMR_EL3[31:0]</a> when EL3 is implemented.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to RMR are <span class="small">UNDEFINED</span>.

Only implemented if EL1 or EL3 is the highest implemented Exception level. In this case:

- If the highest implemented Exception level can use AArch32 and AArch64 then this register must be implemented.
- If the highest implemented Exception level cannot use AArch64 then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the register is implemented.

<!-- -->

Attributes  
RMR is a 32-bit register.

###### Field descriptions

<div id="aarch32_rmr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b25?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b25" />

</div>

<span id="field_aarch32_rmr_fieldset_0_reserved">Bits \[31:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_rmr_fieldset_0_rr">RR, bit \[1\]</span>  
Reset Request. Setting this bit to 1 requests a Warm reset.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="fieldset_aarch32_rmr_fieldset_0_aa64">AA64, bit \[0\]</span>  
<span id="field_aarch32_rmr_fieldset_0_aa64_aa64">When Implementation can reset into AArch64 state:</span>  
Determines which Execution state the PE boots into after a Warm reset:

| **AA64** | **Meaning** |
|----------|-------------|
| `'0'`    | AArch32.    |
| `'1'`    | AArch64.    |

On coming out of the Warm reset, execution starts at the <span class="small">IMPLEMENTATION DEFINED</span> reset vector address of the specified Execution state.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_aarch32_rmr_fieldset_0_aa64_reserved">Otherwise:</span>  
Reserved, RAZ/WI.

###### Accessing RMR

When EL3 is implemented, Arm deprecates accessing this register from any PE mode other than Monitor mode.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1100'` | `'0000'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL IN {EL1, EL3} && IsHighestEL(PSTATE.EL) then
        R(t) = DirectReadRMR();
    else
        Undefined();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1100'` | `'0000'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsHighestEL(EL1) then
            DirectWriteRMR(R(t));
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if CP15SDISABLE == HIGH then
            Undefined();
        elsif CP15SDISABLE2 == HIGH then
            Undefined();
        else
            DirectWriteRMR(R(t));
        end;
    end;
