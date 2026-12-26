##### ​D24.2.169
RVBAR_EL3, Reset Vector Base Address Register (if EL3
implemented)

##### D24.2.169 RVBAR_EL3, Reset Vector Base Address Register (if EL3 implemented)

The RVBAR_EL3 characteristics are:

Purpose  
If EL3 is the highest Exception level implemented, contains the <span class="small">IMPLEMENTATION DEFINED</span> address that execution starts from after reset when executing in AArch64 state.

<!-- -->

Configuration  
This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to RVBAR_EL3 are <span class="small">UNDEFINED</span>.

Only implemented if the highest Exception level implemented is EL3.

<!-- -->

Attributes  
RVBAR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_rvbar_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e7b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e7b" />

</div>

<span id="field_aarch64_rvbar_el3_fieldset_0_resetaddress">ResetAddress, bits \[63:0\]</span>  
The <span class="small">IMPLEMENTATION DEFINED</span> address that execution starts from after reset when executing in 64-bit state. Bits\[1:0\] of this register are 00, as this address must be aligned, and the address must be within the physical address size supported by the PE.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing RVBAR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, RVBAR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1100'` | `'0000'` | `'001'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL3 && IsHighestEL(EL3) then
        X{64}(t) = DirectReadRVBAR_EL3();
    else
        Undefined();
    end;
