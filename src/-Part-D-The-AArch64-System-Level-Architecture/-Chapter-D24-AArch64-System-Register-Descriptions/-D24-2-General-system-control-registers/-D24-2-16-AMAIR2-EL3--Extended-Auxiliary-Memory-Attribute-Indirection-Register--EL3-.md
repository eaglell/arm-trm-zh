##### ​D24.2.16
AMAIR2_EL3, Extended Auxiliary Memory Attribute Indirection
Register (EL3)

##### D24.2.16 AMAIR2_EL3, Extended Auxiliary Memory Attribute Indirection Register (EL3)

The AMAIR2_EL3 characteristics are:

Purpose  
Provides <span class="small">IMPLEMENTATION DEFINED</span> memory attributes for the memory regions specified by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-127-MAIR2-EL3--Extended-Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair2_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-127-MAIR2-EL3--Extended-Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair2_el3">MAIR2_EL3</a>.

<!-- -->

Configuration  
This register is present only when FEAT_AIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to AMAIR2_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
AMAIR2_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_amair2_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a29e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a29e" />

</div>

AMAIR2_EL3 is permitted to be cached in a TLB.

<span id="field_aarch64_amair2_el3_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing AMAIR2_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, AMAIR2_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0011'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_AIE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadAMAIR2_EL3();
    end;

###### `MSR AMAIR2_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0011'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_AIE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().AMAIR2_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteAMAIR2_EL3(X{64}(t));
        end;
    end;
