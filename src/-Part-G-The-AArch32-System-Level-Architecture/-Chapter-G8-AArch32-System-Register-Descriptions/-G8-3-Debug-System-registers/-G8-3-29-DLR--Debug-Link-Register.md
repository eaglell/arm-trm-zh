##### ​G8.3.29 DLR,
Debug Link Register

##### G8.3.29 DLR, Debug Link Register

The DLR characteristics are:

Purpose  
In Debug state, holds the address to restart from.

<!-- -->

Configuration  
AArch32 System register DLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0">DLR_EL0[31:0]</a>.

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to DLR are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
DLR is a 32-bit register.

###### Field descriptions

<div id="aarch32_dlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89aaf?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89aaf" />

</div>

<span id="field_aarch32_dlr_fieldset_0_addr">ADDR, bits \[31:0\]</span>  
Restart address.

###### Accessing DLR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'011'`  | `'0100'` | `'0101'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif !Halted() then
        Undefined();
    else
        R(t) = DirectReadDLR();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'011'`  | `'0100'` | `'0101'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif !Halted() then
        Undefined();
    else
        DirectWriteDLR(R(t));
    end;
