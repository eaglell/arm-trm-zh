##### ​G8.2.113
MIDR, Main ID Register

##### G8.2.113 MIDR, Main ID Register

The MIDR characteristics are:

Purpose  
Provides identification information for the PE, including an implementer code for the device and a device ID number.

<!-- -->

Configuration  
AArch32 System register MIDR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1">MIDR_EL1[31:0]</a>.

AArch32 System register MIDR bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-52-MIDR-EL1--Main-ID-Register?lang=en#reg_ext_midr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-52-MIDR-EL1--Main-ID-Register?lang=en#reg_ext_midr_el1">MIDR_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to MIDR are <span class="small">UNDEFINED</span>.

Some fields of the MIDR are <span class="small">IMPLEMENTATION DEFINED</span>. For more information about the values of these fields for a particular Armv8 implementation, and any <span class="small">IMPLEMENTATION SPECIFIC</span> significance of these values, see the product documentation.

<!-- -->

Attributes  
MIDR is a 32-bit register.

###### Field descriptions

<div id="aarch32_midr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a437?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a437" />

</div>

<span id="field_aarch32_midr_fieldset_0_implementer">Implementer, bits \[31:24\]</span>  
The Implementer code. This field must hold an implementer code that has been assigned by Arm.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Implementer** | **Meaning**                              |
|-----------------|------------------------------------------|
| `0x00`          | Reserved for software use.               |
| `0x41`          | Arm Limited.                             |
| `0x42`          | Broadcom Corporation.                    |
| `0x43`          | Cavium Inc.                              |
| `0x44`          | Digital Equipment Corporation.           |
| `0x46`          | Fujitsu Ltd.                             |
| `0x49`          | Infineon Technologies AG.                |
| `0x4D`          | Motorola or Freescale Semiconductor Inc. |
| `0x4E`          | NVIDIA Corporation.                      |
| `0x50`          | Applied Micro Circuits Corporation.      |
| `0x51`          | Qualcomm Inc.                            |
| `0x56`          | Marvell International Ltd.               |
| `0x69`          | Intel Corporation.                       |
| `0xC0`          | Ampere Computing.                        |

Arm can assign codes that are not published in this manual. All values not assigned by Arm are reserved and must not be used.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_midr_fieldset_0_variant">Variant, bits \[23:20\]</span>  
Variant number. Typically, this field is used to distinguish between different product variants, or major revisions of a product.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_midr_fieldset_0_architecture">Architecture, bits \[19:16\]</span>  
Architecture version.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Architecture** | **Meaning**                                                                 |
|------------------|-----------------------------------------------------------------------------|
| `'0001'`         | Armv4.                                                                      |
| `'0010'`         | Armv4T.                                                                     |
| `'0011'`         | Armv5 (obsolete).                                                           |
| `'0100'`         | Armv5T.                                                                     |
| `'0101'`         | Armv5TE.                                                                    |
| `'0110'`         | Armv5TEJ.                                                                   |
| `'0111'`         | Armv6.                                                                      |
| `'1111'`         | Architectural features are individually identified in the ID\_\* registers. |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_midr_fieldset_0_partnum">PartNum, bits \[15:4\]</span>  
Primary Part Number for the device.

On processors implemented by Arm, if the top four bits of the primary part number are `0x0` or `0x7`, the variant and architecture are encoded differently.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_midr_fieldset_0_revision">Revision, bits \[3:0\]</span>  
Revision number for the device.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing MIDR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) then
            R(t) = DirectReadVPIDR_EL2()[31:0];
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) then
            R(t) = DirectReadVPIDR();
        else
            R(t) = DirectReadMIDR();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadMIDR();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadMIDR();
    end;
