##### ​C5.2.13 PM,
Profiling Exception Mask

##### C5.2.13 PM, Profiling Exception Mask

The PM characteristics are:

Purpose  
Allows access to the Profiling exception Mask bit.

<!-- -->

Configuration  
This register is present only when (FEAT_EBEP is implemented, or FEAT_SPE_EXC is implemented, or FEAT_TRBE_EXC is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to PM are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
PM is a 64-bit register.

###### Field descriptions

<div id="aarch64_pm_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a21f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a21f" />

</div>

<span id="field_aarch64_pm_fieldset_0_reserved">Bits \[63:33\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pm_fieldset_0_pm">PM, bit \[32\]</span>  
PMU Exception Mask.

| **PM** | **Meaning**                                          |
|--------|------------------------------------------------------|
| `'0'`  | Does not cause the Profiling exception to be masked. |
| `'1'`  | Causes the Profiling exception to be masked.         |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_PM_fieldset_0_Reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing PM

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PM`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0100'` | `'0011'` | `'001'` |

    if !((IsFeatureImplemented(FEAT_EBEP) || IsFeatureImplemented(FEAT_SPE_EXC) || IsFeatureImplemented(FEAT_TRBE_EXC)) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        X{64}(t) = Zeros{31}::PSTATE.PM::Zeros{32};
    elsif PSTATE.EL == EL2 then
        X{64}(t) = Zeros{31}::PSTATE.PM::Zeros{32};
    elsif PSTATE.EL == EL3 then
        X{64}(t) = Zeros{31}::PSTATE.PM::Zeros{32};
    end;

###### `MSR PM, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0100'` | `'0011'` | `'001'` |

    if !((IsFeatureImplemented(FEAT_EBEP) || IsFeatureImplemented(FEAT_SPE_EXC) || IsFeatureImplemented(FEAT_TRBE_EXC)) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        PSTATE.PM = X{64}(t)[32];
    elsif PSTATE.EL == EL2 then
        PSTATE.PM = X{64}(t)[32];
    elsif PSTATE.EL == EL3 then
        PSTATE.PM = X{64}(t)[32];
    end;

###### `MSR PM, #<imm>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'00'`  | `'001'` | `'0100'` | `'001x'` | `'000'` |
