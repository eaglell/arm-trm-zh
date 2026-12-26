##### ​C5.2.11
NZCV, Condition Flags

##### C5.2.11 NZCV, Condition Flags

The NZCV characteristics are:

Purpose  
Allows access to the condition flags.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to NZCV are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
NZCV is a 64-bit register.

###### Field descriptions

<div id="aarch64_nzcv_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89800?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89800" />

</div>

<span id="field_aarch64_nzcv_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_nzcv_fieldset_0_n">N, bit \[31\]</span>  
Negative condition flag. Set to 1 if the result of the last flag-setting instruction was negative.

<!-- -->

<span id="field_aarch64_nzcv_fieldset_0_z">Z, bit \[30\]</span>  
Zero condition flag. Set to 1 if the result of the last flag-setting instruction was zero, and to 0 otherwise. A result of zero often indicates an equal result from a comparison.

<!-- -->

<span id="field_aarch64_nzcv_fieldset_0_c">C, bit \[29\]</span>  
Carry condition flag. Set to 1 if the last flag-setting instruction resulted in a carry condition, for example an unsigned overflow on an addition.

<!-- -->

<span id="field_aarch64_nzcv_fieldset_0_v">V, bit \[28\]</span>  
Overflow condition flag. Set to 1 if the last flag-setting instruction resulted in an overflow condition, for example a signed overflow on an addition.

<!-- -->

<span id="field_AArch64_NZCV_fieldset_0_Reserved">Bits \[27:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing NZCV

The MSR (register) and MRS instructions used to access NZCV are data-independent-time instructions as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, NZCV`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        X{64}(t) = Zeros{32}::PSTATE.[N,Z,C,V]::Zeros{28};
    elsif PSTATE.EL == EL1 then
        X{64}(t) = Zeros{32}::PSTATE.[N,Z,C,V]::Zeros{28};
    elsif PSTATE.EL == EL2 then
        X{64}(t) = Zeros{32}::PSTATE.[N,Z,C,V]::Zeros{28};
    elsif PSTATE.EL == EL3 then
        X{64}(t) = Zeros{32}::PSTATE.[N,Z,C,V]::Zeros{28};
    end;

###### `MSR NZCV, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        PSTATE.[N,Z,C,V] = X{64}(t)[31:28];
    elsif PSTATE.EL == EL1 then
        PSTATE.[N,Z,C,V] = X{64}(t)[31:28];
    elsif PSTATE.EL == EL2 then
        PSTATE.[N,Z,C,V] = X{64}(t)[31:28];
    elsif PSTATE.EL == EL3 then
        PSTATE.[N,Z,C,V] = X{64}(t)[31:28];
    end;
