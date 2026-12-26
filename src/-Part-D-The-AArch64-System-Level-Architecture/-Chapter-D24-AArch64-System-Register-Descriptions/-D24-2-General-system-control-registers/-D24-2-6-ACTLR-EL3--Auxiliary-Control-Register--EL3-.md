##### ​D24.2.6
ACTLR_EL3, Auxiliary Control Register (EL3)

##### D24.2.6 ACTLR_EL3, Auxiliary Control Register (EL3)

The ACTLR_EL3 characteristics are:

Purpose  
Provides <span class="small">IMPLEMENTATION DEFINED</span> configuration and control options for EL3.

<!-- -->

Configuration  
This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to ACTLR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ACTLR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_actlr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bf4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bf4" />

</div>

<span id="field_aarch64_actlr_el3_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing ACTLR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ACTLR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0000'` | `'001'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadACTLR_EL3();
    end;

###### `MSR ACTLR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0000'` | `'001'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().ACTLR_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteACTLR_EL3(X{64}(t));
        end;
    end;
