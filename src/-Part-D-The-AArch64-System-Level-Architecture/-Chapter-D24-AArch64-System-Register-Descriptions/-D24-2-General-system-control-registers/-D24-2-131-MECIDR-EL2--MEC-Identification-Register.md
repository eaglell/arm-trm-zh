##### ​D24.2.131
MECIDR_EL2, MEC Identification Register

##### D24.2.131 MECIDR_EL2, MEC Identification Register

The MECIDR_EL2 characteristics are:

Purpose  
MEC identification register.

<!-- -->

Configuration  
This register is present only when FEAT_MEC is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to MECIDR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
MECIDR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_mecidr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa37?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa37" />

</div>

<span id="field_aarch64_mecidr_el2_fieldset_0_reserved">Bits \[63:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_mecidr_el2_fieldset_0_mecidwidthm1">MECIDWidthm1, bits \[3:0\]</span>  
MECID width minus 1.

The value of this field plus 1 is the MECID width in bits, that this PE supports.

For example, the value `'1111'` indicates that this PE supports a MECID width of 16 bits, and provides 2<sup>16</sup> possible MECID values.

MECIDWidth is defined as MECIDR_EL2.MECIDWidthm1 + 1.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing MECIDR_EL2

For accesses from EL2 and EL3, this register is RO.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MECIDR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1010'` | `'1000'` | `'111'` |

    if !(IsFeatureImplemented(FEAT_MEC) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadMECIDR_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMECIDR_EL2();
    end;
