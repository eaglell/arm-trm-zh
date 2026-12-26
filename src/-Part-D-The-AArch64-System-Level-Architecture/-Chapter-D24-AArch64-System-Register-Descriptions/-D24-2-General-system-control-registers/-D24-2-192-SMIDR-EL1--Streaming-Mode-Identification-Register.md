##### ​D24.2.192
SMIDR_EL1, Streaming Mode Identification Register

##### D24.2.192 SMIDR_EL1, Streaming Mode Identification Register

The SMIDR_EL1 characteristics are:

Purpose  
Provides additional identification mechanisms for scheduling purposes, for a PE that supports Streaming SVE mode.

<!-- -->

Configuration  
This register is present only when FEAT_SME is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SMIDR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SMIDR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_smidr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a495?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a495" />

</div>

<span id="field_aarch64_smidr_el1_fieldset_0_reserved">Bits \[63:60\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_smidr_el1_fieldset_0_nsmc">NSMC, bits \[59:56\]</span>  
If SMIDR_EL1.{SH,Affinity} indicates that the implementation of Streaming SVE mode is shared, then this field identifies the number of SMCUs, minus 1, associated with the concatenated SMIDR_EL1.{Affinity2,Affinity} 32-bit value.

If SMIDR_EL1.{SH,Affinity} indicates that the implementation of Streaming SVE mode is not shared, then this field is zero and should be ignored by software.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NSMC**         | **Meaning**                                                                                                        |
|------------------|--------------------------------------------------------------------------------------------------------------------|
| `'0000'`         | The implementation of Streaming SVE mode associated with this PE is not shared or is a single SMCU.                |
| `'0001'..'1110'` | The number of SMCUs in the group of SMCUs providing the implementation of Streaming SVE mode for this PE, minus 1. |
| `'1111'`         | Reserved.                                                                                                          |

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_smidr_el1_fieldset_0_hip">HIP, bits \[55:52\]</span>  
<span id="field_aarch64_smidr_el1_fieldset_0_hip_hip">When FEAT_SME2p2 is implemented and SMIDR_EL1.SMPS == `'1'`:</span>  
Highest Implemented Priority. If Streaming SVE mode execution priority is supported, this field indicates the range of priority levels implemented by the PE, and the Highest Implemented Priority value.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **HIP**          | **Meaning**                                                                                                                                             |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`         | All streaming execution priorities from 0 to 15 are implemented. The Highest Implemented Priority value is 15.                                          |
| `'0001'..'1111'` | All streaming execution priorities less than or equal to this value are implemented. The Highest Implemented Priority value is the value of this field. |

Access to this field is RO.

<span id="field_aarch64_smidr_el1_fieldset_0_hip_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_smidr_el1_fieldset_0_affinity2">Affinity2, bits \[51:32\]</span>  
The most significant 20 bits of the SMCU affinity for this PE, to be used in conjunction with SMIDR_EL1.Affinity.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_smidr_el1_fieldset_0_implementer">Implementer, bits \[31:24\]</span>  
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

It is not required that this value is the same as the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1">MIDR_EL1</a>.Implementer.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_smidr_el1_fieldset_0_revision">Revision, bits \[23:16\]</span>  
Revision number for the Streaming Mode Compute Unit (SMCU).

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_smidr_el1_fieldset_0_smps">SMPS, bit \[15\]</span>  
Indicates support for Streaming SVE mode execution priority.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SMPS** | **Meaning**                     |
|----------|---------------------------------|
| `'0'`    | Priority control not supported. |
| `'1'`    | Priority control supported.     |

Access to this field is RO.

<!-- -->

<span id="field_aarch64_smidr_el1_fieldset_0_sh">SH, bits \[14:13\]</span>  
Indicates whether the implementation of Streaming SVE mode in this PE is shared with other PEs.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SH** | **Meaning**                                                            |
|--------|------------------------------------------------------------------------|
| `'00'` | Refer to SMIDR_EL1.Affinity.                                           |
| `'01'` | Reserved.                                                              |
| `'10'` | The implementation of Streaming SVE mode is not shared with other PEs. |
| `'11'` | The implementation of Streaming SVE mode is shared with other PEs.     |

Access to this field is RO.

<!-- -->

<span id="field_AArch64_SMIDR_EL1_fieldset_0_Reserved">Bit \[12\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_smidr_el1_fieldset_0_affinity">Affinity, bits \[11:0\]</span>  
The least significant 12 bits of the SMCU affinity for this PE.

If the implementation of Streaming SVE mode is shared, then the concatenated SMIDR_EL1.{Affinity2,Affinity} 32-bit value identifies which shared SMCUs are associated with this PE. Every PE that shares the same SMCUs has the same 32-bit affinity value. The 32-bit affinity value is unique within the system as a whole.

The SMIDR_EL1.SH field indicates whether the implementation of Streaming SVE mode is shared with other PEs. However, if SMIDR_EL1.SH is zero, then SMIDR_EL1.Affinity is used to indicate whether the implementation of Streaming SVE is shared, as follows:

- If SMIDR_EL1.Affinity is zero, then the implementation of Streaming SVE mode is not shared with other PEs.
- If SMIDR_EL1.Affinity is not zero, then the implementation of Streaming SVE mode is shared with other PEs.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing SMIDR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SMIDR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'001'` | `'0000'` | `'0000'` | `'110'` |

    if !(IsFeatureImplemented(FEAT_SME) && IsFeatureImplemented(FEAT_AA64)) then
        UnimplementedIDRegister();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadSMIDR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadSMIDR_EL1();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSMIDR_EL1();
    end;
