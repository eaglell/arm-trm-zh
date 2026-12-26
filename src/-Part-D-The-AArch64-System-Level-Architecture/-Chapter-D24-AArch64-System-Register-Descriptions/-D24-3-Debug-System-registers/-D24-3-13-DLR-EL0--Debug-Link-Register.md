##### ​D24.3.13
DLR_EL0, Debug Link Register

##### D24.3.13 DLR_EL0, Debug Link Register

The DLR_EL0 characteristics are:

Purpose  
In Debug state, holds the address to restart from.

<!-- -->

Configuration  
AArch64 System register DLR_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-29-DLR--Debug-Link-Register?lang=en#reg_aarch32_dlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-29-DLR--Debug-Link-Register?lang=en#reg_aarch32_dlr">DLR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DLR_EL0 are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
DLR_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_dlr_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2e7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2e7" />

</div>

<span id="field_aarch64_dlr_el0_fieldset_0_addr">ADDR, bits \[63:0\]</span>  
Restart address.

###### Accessing DLR_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, DLR_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0101'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !Halted() then
        Undefined();
    else
        X{64}(t) = DirectReadDLR_EL0();
    end;

###### `MSR DLR_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0101'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !Halted() then
        Undefined();
    else
        DirectWriteDLR_EL0(X{64}(t));
    end;
