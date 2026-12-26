##### ​D24.2.128
MAIR_EL1, Memory Attribute Indirection Register (EL1)

##### D24.2.128 MAIR_EL1, Memory Attribute Indirection Register (EL1)

The MAIR_EL1 characteristics are:

Purpose  
Provides the memory attribute encodings corresponding to the possible AttrIndx values in a Long-descriptor format translation table entry for stage 1 translations at EL1.

<!-- -->

Configuration  
AArch64 System register MAIR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-122-PRRR--Primary-Region-Remap-Register?lang=en#reg_aarch32_prrr">PRRR[31:0]</a> when (EL3 is not implemented or EL3 is using AArch64) and TTBCR.EAE == `'0'`.

AArch64 System register MAIR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0">MAIR0[31:0]</a> when (EL3 is not implemented or EL3 is using AArch64) and TTBCR.EAE == `'1'`.

AArch64 System register MAIR_EL1 bits \[63:32\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-119-NMRR--Normal-Memory-Remap-Register?lang=en#reg_aarch32_nmrr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-119-NMRR--Normal-Memory-Remap-Register?lang=en#reg_aarch32_nmrr">NMRR[31:0]</a> when (EL3 is not implemented or EL3 is using AArch64) and TTBCR.EAE == `'0'`.

AArch64 System register MAIR_EL1 bits \[63:32\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1">MAIR1[31:0]</a> when (EL3 is not implemented or EL3 is using AArch64) and TTBCR.EAE == `'1'`.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to MAIR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
MAIR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_mair_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afec?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afec" />

</div>

MAIR_EL1 is permitted to be cached in a TLB.

<span id="field_aarch64_mair_el1_fieldset_0_attrn">Attr\<n\>, bits \[8n+7:8n\], for n = 7 to 0</span>  
Memory Attribute encoding.

When FEAT_AIE is implemented and stage 1 Attributes Index Extension is enabled and AttrIndx\[3\] in a Long descriptor format translation table entry is 0, or when FEAT_AIE is not implemented, AttrIndx\[2:0\] gives the value of \<n\> in Attr\<n\>.

When FEAT_AIE is implemented and stage 1 Attributes Index Extension is enabled and AttrIndx\[3\] in a Long descriptor format translation table entry is 1, see MAIR2_EL1.Attr

Attr is encoded as follows:

| Attr         |                                                                       | Meaning                                                                                                                                                                                                                                     |
|--------------|-----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ‘0000dd00’   |                                                                       | Device memory. See encoding of ‘dd’ for the type of Device memory.                                                                                                                                                                          |
| ‘0000dd01’   |                                                                       | If FEAT_XS is implemented: Device memory with the XS attribute set to 0. See encoding of ‘dd’ for the type of Device memory. Otherwise, <span class="small">UNPREDICTABLE</span>.                                                           |
| ‘0000dd1x’   |                                                                       | <span class="small">UNPREDICTABLE</span>.                                                                                                                                                                                                   |
| ‘ooooiiii’   | where oooo != 0000 and iiii != 0000                                   | Normal memory. See encoding of ‘oooo’ and ‘iiii’ for the type of Normal memory.                                                                                                                                                             |
| `'01000000'` |                                                                       | If FEAT_XS is implemented: Normal Inner Non-cacheable, Outer Non-cacheable memory with the XS attribute set to 0. Otherwise, <span class="small">UNPREDICTABLE</span>.                                                                      |
| `'10100000'` |                                                                       | If FEAT_XS is implemented: Normal Inner Write-through Cacheable, Outer Write-through Cacheable, Read-Allocate, No-Write Allocate, Non-transient memory with the XS attribute set to 0. Otherwise, <span class="small">UNPREDICTABLE</span>. |
| `'11110000'` |                                                                       | If FEAT_MTE2 is implemented: Tagged Normal Inner Write-Back, Outer Write-Back, Read-Allocate, Write-Allocate Non-transient memory. Otherwise, <span class="small">UNPREDICTABLE</span>.                                                     |
| `'xxxx0000'` | where xxxx != 0000 and xxxx != 0100 and xxxx != 1010 and xxxx != 1111 | <span class="small">UNPREDICTABLE</span>.                                                                                                                                                                                                   |

`dd` is encoded as follows:

| ‘dd’   | Meaning               |
|--------|-----------------------|
| `'00'` | Device-nGnRnE memory. |
| `'01'` | Device-nGnRE memory.  |
| `'10'` | Device-nGRE memory.   |
| `'11'` | Device-GRE memory.    |

`oooo` is encoded as follows:

| ‘oooo’   |                | Meaning                                           |
|----------|----------------|---------------------------------------------------|
| `'0000'` |                | See encoding of Attr.                             |
| ‘00RW’   | where RW != 00 | Normal memory, Outer Write-Through Transient.     |
| `'0100'` |                | Normal memory, Outer Non-cacheable.               |
| ‘01RW’   | where RW != 00 | Normal memory, Outer Write-Back Transient.        |
| ‘10RW’   |                | Normal memory, Outer Write-Through Non-transient. |
| ‘11RW’   |                | Normal memory, Outer Write-Back Non-transient.    |

`R` encodes the Outer Read-Allocate policy and `W` encodes the Outer Write-Allocate policy.

`iiii` is encoded as follows:

| ‘iiii’   |                | Meaning                                           |
|----------|----------------|---------------------------------------------------|
| `'0000'` |                | See encoding of Attr.                             |
| ‘00RW’   | where RW != 00 | Normal memory, Inner Write-Through Transient.     |
| `'0100'` |                | Normal memory, Inner Non-cacheable.               |
| ‘01RW’   | where RW != 00 | Normal memory, Inner Write-Back Transient.        |
| ‘10RW’   |                | Normal memory, Inner Write-Through Non-transient. |
| ‘11RW’   |                | Normal memory, Inner Write-Back Non-transient.    |

`R` encodes the Inner Read-Allocate policy and `W` encodes the Inner Write-Allocate policy.

In `oooo` and `iiii`, `R` and `W` are encoded as follows:

| ‘R’ or ‘W’ | Meaning      |
|------------|--------------|
| `'0'`      | No Allocate. |
| `'1'`      | Allocate.    |

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, stage 1 Inner Write-Back Cacheable, Outer Write-Back Cacheable memory types have the XS attribute set to 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing MAIR_EL1

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name `MAIR_EL1` or `MAIR_EL12` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MAIR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TRVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().MAIR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x140);
        else
            X{64}(t) = DirectReadMAIR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadMAIR_EL2();
        else
            X{64}(t) = DirectReadMAIR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMAIR_EL1();
    end;

###### `MSR MAIR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().MAIR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x140) = X{64}(t);
        else
            DirectWriteMAIR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            DirectWriteMAIR_EL2(X{64}(t));
        else
            DirectWriteMAIR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteMAIR_EL1(X{64}(t));
    end;

###### `When FEAT_VHE is implemented MRS <Xt>, MAIR_EL12`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'1010'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            X{64}(t) = NVMem(0x140);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadMAIR_EL1();
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadMAIR_EL1();
        else
            Undefined();
        end;
    end;

###### `When FEAT_VHE is implemented MSR MAIR_EL12, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'1010'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            NVMem(0x140) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            DirectWriteMAIR_EL1(X{64}(t));
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            DirectWriteMAIR_EL1(X{64}(t));
        else
            Undefined();
        end;
    end;
