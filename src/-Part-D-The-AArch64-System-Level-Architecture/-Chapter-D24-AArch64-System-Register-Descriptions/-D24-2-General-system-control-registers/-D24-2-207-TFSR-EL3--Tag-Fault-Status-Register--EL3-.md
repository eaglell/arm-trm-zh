##### ​D24.2.207
TFSR_EL3, Tag Fault Status Register (EL3)

##### D24.2.207 TFSR_EL3, Tag Fault Status Register (EL3)

The TFSR_EL3 characteristics are:

Purpose  
Holds accumulated Tag Check Faults occurring at EL3 that are not taken precisely.

<!-- -->

Configuration  
This register is present only when FEAT_MTE_ASYNC is implemented or FEAT_MTE2 is implemented. Otherwise, direct accesses to TFSR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TFSR_EL3 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_tfsr_el3_fieldset_0">When FEAT_MTE_ASYNC is not implemented:</span>  
<div id="aarch64_tfsr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89de1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89de1" />

</div>

<span id="field_aarch64_tfsr_el3_fieldset_0_reserved">Bits \[63:0\]</span>  
Reserved, RAZ.

<!-- -->

<span id="fieldset_aarch64_tfsr_el3_fieldset_1">Otherwise:</span>  
<div id="aarch64_tfsr_el3_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab7a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab7a" />

</div>

<span id="field_aarch64_tfsr_el3_fieldset_1_reserved">Bits \[63:1\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_tfsr_el3_fieldset_1_tf0">TF0, bit \[0\]</span>  
Tag Check Fault. Asynchronously set to 1 when a Tag Check Fault using a virtual address with bit\[55\] == `'0'` occurs.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TFSR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TFSR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0101'` | `'0110'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTFSR_EL3();
    end;

###### `MSR TFSR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0101'` | `'0110'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteTFSR_EL3(X{64}(t));
    end;
