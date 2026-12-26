##### ​D24.2.43
DCZID_EL0, Data Cache Zero ID Register

##### D24.2.43 DCZID_EL0, Data Cache Zero ID Register

The DCZID_EL0 characteristics are:

Purpose  
Indicates the block size that is written with byte values of 0 by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva">DC ZVA</a> (Data Cache Zero by Address) System instruction.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented, this register indicates the granularity at which the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva">DC GVA</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva">DC GZVA</a> instructions write.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mtetc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mtetc">FEAT_MTETC</a> is implemented, this register indicates the granularity at which the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-30-DC-GBVA--Data-Cache-set-Allocation-Tag-block-by-VA?lang=en#reg_aarch64_dc_gbva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-30-DC-GBVA--Data-Cache-set-Allocation-Tag-block-by-VA?lang=en#reg_aarch64_dc_gbva">DC GBVA</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-39-DC-ZGBVA--Data-Cache-Zero-Allocation-tag-block-by-VA?lang=en#reg_aarch64_dc_zgbva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-39-DC-ZGBVA--Data-Cache-Zero-Allocation-tag-block-by-VA?lang=en#reg_aarch64_dc_zgbva">DC ZGBVA</a> instructions write.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DCZID_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DCZID_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_dczid_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898d1?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898d1" />

</div>

<span id="field_aarch64_dczid_el0_fieldset_0_reserved">Bits \[63:9\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_dczid_el0_fieldset_0_tbs">TBS, bits \[8:5\]</span>  
<span id="field_aarch64_dczid_el0_fieldset_0_tbs_tbs">When FEAT_MTETC is implemented:</span>  
Log<sub>2</sub> of the block size in words written by a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-39-DC-ZGBVA--Data-Cache-Zero-Allocation-tag-block-by-VA?lang=en#reg_aarch64_dc_zgbva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-39-DC-ZGBVA--Data-Cache-Zero-Allocation-tag-block-by-VA?lang=en#reg_aarch64_dc_zgbva">DC ZGBVA</a> or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-30-DC-GBVA--Data-Cache-set-Allocation-Tag-block-by-VA?lang=en#reg_aarch64_dc_gbva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-30-DC-GBVA--Data-Cache-set-Allocation-Tag-block-by-VA?lang=en#reg_aarch64_dc_gbva">DC GBVA</a> instruction. The maximum size supported is 2KB, indicated by value `'1001'`.

The minimum supported size is 16B (1 Allocation tag) indicated by the value `'0010'`.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_aarch64_dczid_el0_fieldset_0_tbs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_dczid_el0_fieldset_0_dzp">DZP, bit \[4\]</span>  
Data Zero Prohibited. This field indicates whether use of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva">DC ZVA</a> instructions is permitted or prohibited.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented, this field indicates whether use of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva">DC GVA</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva">DC GZVA</a> instructions are permitted or prohibited.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mtetc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mtetc">FEAT_MTETC</a> is implemented, this field indicates whether use of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-30-DC-GBVA--Data-Cache-set-Allocation-Tag-block-by-VA?lang=en#reg_aarch64_dc_gbva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-30-DC-GBVA--Data-Cache-set-Allocation-Tag-block-by-VA?lang=en#reg_aarch64_dc_gbva">DC GBVA</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-39-DC-ZGBVA--Data-Cache-Zero-Allocation-tag-block-by-VA?lang=en#reg_aarch64_dc_zgbva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-39-DC-ZGBVA--Data-Cache-Zero-Allocation-tag-block-by-VA?lang=en#reg_aarch64_dc_zgbva">DC ZGBVA</a> instructions are permitted or prohibited.

| **DZP** | **Meaning**                  |
|---------|------------------------------|
| `'0'`   | Instructions are permitted.  |
| `'1'`   | Instructions are prohibited. |

Accessing this field has the following behavior:

- Access to this field is RAO/WI if all of the following are true:
  - EffectivelyAtEL0NotInHost().
  - SCTLR_EL1.DZE == `'0'` or (EL2Enabled() and HCR_EL2.TDZ == `'1'`).
- Access to this field is RAO/WI if all of the following are true:
  - EffectivelyAtEL0InHost().
  - SCTLR_EL2.DZE == `'0'`.
- Access to this field is RAO/WI if all of the following are true:
  - EL1 is the current Exception level.
  - EL2Enabled().
  - HCR_EL2.TDZ == `'1'`.
- Otherwise, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch64_dczid_el0_fieldset_0_bs">BS, bits \[3:0\]</span>  
Log<sub>2</sub> of the block size in words written by a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva">DC ZVA</a> instruction. The maximum size supported is 2KB, indicated by value `'1001'`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is implemented, then this field determines the block size written by a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva">DC GVA</a> or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva">DC GZVA</a> instruction and the minimum size supported is 16 bytes, indicated by value `'0010'`.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BS**   | **Meaning**                  |
|----------|------------------------------|
| `'0000'` | The block size is 1 word.    |
| `'0001'` | The block size is 2 words.   |
| `'0010'` | The block size is 4 words.   |
| `'0011'` | The block size is 8 words.   |
| `'0100'` | The block size is 16 words.  |
| `'0101'` | The block size is 32 words.  |
| `'0110'` | The block size is 64 words.  |
| `'0111'` | The block size is 128 words. |
| `'1000'` | The block size is 256 words. |
| `'1001'` | The block size is 512 words. |
| `'1111'` | Reserved.                    |

Access to this field is RO.

###### Accessing DCZID_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, DCZID_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0000'` | `'0000'` | `'111'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif EffectivelyAtEL0NotInHost() then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().DCZID_EL0 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadDCZID_EL0();
        end;
    elsif EffectivelyAtEL0InHost() then
        X{64}(t) = DirectReadDCZID_EL0();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().DCZID_EL0 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadDCZID_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadDCZID_EL0();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadDCZID_EL0();
    end;
