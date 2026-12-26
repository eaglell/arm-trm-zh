##### ​D24.2.168
RVBAR_EL2, Reset Vector Base Address Register (if EL3 not
implemented)

##### D24.2.168 RVBAR_EL2, Reset Vector Base Address Register (if EL3 not implemented)

The RVBAR_EL2 characteristics are:

Purpose  
If EL2 is the highest Exception level implemented, contains the <span class="small">IMPLEMENTATION DEFINED</span> address that execution starts from after reset when executing in AArch64 state.

<!-- -->

Configuration  
This register is present only when the highest implemented Exception level is EL2 and FEAT_AA64 is implemented. Otherwise, direct accesses to RVBAR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
RVBAR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_rvbar_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89de7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89de7" />

</div>

<span id="field_aarch64_rvbar_el2_fieldset_0_resetaddress">ResetAddress, bits \[63:0\]</span>  
The <span class="small">IMPLEMENTATION DEFINED</span> address that execution starts from after reset when executing in 64-bit state. Bits\[1:0\] of this register are 00, as this address must be aligned, and the address must be within the physical address size supported by the PE.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing RVBAR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, RVBAR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1100'` | `'0000'` | `'001'` |

    if !(IsHighestEL(EL2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL1 && IsHighestEL(EL2) && EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif PSTATE.EL == EL2 && IsHighestEL(EL2) then
        X{64}(t) = DirectReadRVBAR_EL2();
    else
        Undefined();
    end;
