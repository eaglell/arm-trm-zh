##### ​D24.2.227
VPIDR_EL2, Virtualization Processor ID Register

##### D24.2.227 VPIDR_EL2, Virtualization Processor ID Register

The VPIDR_EL2 characteristics are:

Purpose  
Holds the value of the Virtualization Processor ID. This is the value returned by EL1 reads of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1">MIDR_EL1</a>.

<!-- -->

Configuration  
AArch64 System register VPIDR_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-171-VPIDR--Virtualization-Processor-ID-Register?lang=en#reg_aarch32_vpidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-171-VPIDR--Virtualization-Processor-ID-Register?lang=en#reg_aarch32_vpidr">VPIDR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to VPIDR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented, reads of this register return the value of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1">MIDR_EL1</a> and writes to the register are ignored.

This register has no effect if EL2 is not enabled in the current Security state.

<!-- -->

Attributes  
VPIDR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_vpidr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89edb?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89edb" />

</div>

<span id="field_aarch64_vpidr_el2_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_vpidr_el2_fieldset_0_implementer">Implementer, bits \[31:24\]</span>  
The Implementer code. This field must hold an implementer code that has been assigned by Arm.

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

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vpidr_el2_fieldset_0_variant">Variant, bits \[23:20\]</span>  
An <span class="small">IMPLEMENTATION DEFINED</span> variant number. Typically, this field is used to distinguish between different product variants, or major revisions of a product.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vpidr_el2_fieldset_0_architecture">Architecture, bits \[19:16\]</span>  
Architecture version.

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

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vpidr_el2_fieldset_0_partnum">PartNum, bits \[15:4\]</span>  
An <span class="small">IMPLEMENTATION DEFINED</span> primary part number for the device.

On processors implemented by Arm, if the top four bits of the primary part number are `0x0` or `0x7`, the variant and architecture are encoded differently.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vpidr_el2_fieldset_0_revision">Revision, bits \[3:0\]</span>  
An <span class="small">IMPLEMENTATION DEFINED</span> revision number for the device.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing VPIDR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, VPIDR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0000'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x088);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadVPIDR_EL2();
    elsif PSTATE.EL == EL3 then
        if !HaveEL(EL2) then
            X{64}(t) = DirectReadMIDR_EL1();
        else
            X{64}(t) = DirectReadVPIDR_EL2();
        end;
    end;

###### `MSR VPIDR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0000'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x088) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteVPIDR_EL2(X{64}(t));
    elsif PSTATE.EL == EL3 then
        if !HaveEL(EL2) then
            return;
        else
            DirectWriteVPIDR_EL2(X{64}(t));
        end;
    end;

###### `MRS <Xt>, MIDR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().MIDR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() then
            X{64}(t) = DirectReadVPIDR_EL2();
        else
            X{64}(t) = DirectReadMIDR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadMIDR_EL1();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMIDR_EL1();
    end;
