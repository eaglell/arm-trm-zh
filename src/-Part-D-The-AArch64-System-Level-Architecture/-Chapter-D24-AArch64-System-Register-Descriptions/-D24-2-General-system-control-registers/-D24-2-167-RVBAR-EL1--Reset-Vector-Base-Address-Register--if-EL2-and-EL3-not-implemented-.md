##### ​D24.2.167
RVBAR_EL1, Reset Vector Base Address Register (if EL2 and EL3 not
implemented)

##### D24.2.167 RVBAR_EL1, Reset Vector Base Address Register (if EL2 and EL3 not implemented)

The RVBAR_EL1 characteristics are:

Purpose  
If EL1 is the highest Exception level implemented, contains the <span class="small">IMPLEMENTATION DEFINED</span> address that execution starts from after reset when executing in AArch64 state.

<!-- -->

Configuration  
This register is present only when the highest implemented Exception level is EL1 and FEAT_AA64 is implemented. Otherwise, direct accesses to RVBAR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
RVBAR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_rvbar_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae02?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae02" />

</div>

<span id="field_aarch64_rvbar_el1_fieldset_0_resetaddress">ResetAddress, bits \[63:0\]</span>  
The <span class="small">IMPLEMENTATION DEFINED</span> address that execution starts from after reset when executing in 64-bit state. Bits\[1:0\] of this register are 00, as this address must be aligned, and the address must be within the physical address size supported by the PE.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing RVBAR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, RVBAR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1100'` | `'0000'` | `'001'` |

    if !(IsHighestEL(EL1) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL1 && IsHighestEL(EL1) then
        X{64}(t) = DirectReadRVBAR_EL1();
    else
        Undefined();
    end;
