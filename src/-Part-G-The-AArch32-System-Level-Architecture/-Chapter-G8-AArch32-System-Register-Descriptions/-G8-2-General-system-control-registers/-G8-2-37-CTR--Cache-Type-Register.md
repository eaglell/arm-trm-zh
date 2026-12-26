##### ​G8.2.37 CTR,
Cache Type Register

##### G8.2.37 CTR, Cache Type Register

The CTR characteristics are:

Purpose  
Provides information about the architecture of the caches.

<!-- -->

Configuration  
AArch32 System register CTR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to CTR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CTR is a 32-bit register.

###### Field descriptions

<div id="aarch32_ctr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a857?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a857" />

</div>

<span id="field_aarch32_ctr_fieldset_0_reserved">Bit \[31\]</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="field_AArch32_CTR_fieldset_0_Reserved">Bit \[30\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_ctr_fieldset_0_dic">DIC, bit \[29\]</span>  
Instruction cache invalidation requirements for data to instruction coherence.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **DIC** | **Meaning**                                                                                                   |
|---------|---------------------------------------------------------------------------------------------------------------|
| `'0'`   | Instruction cache invalidation to the Point of Unification is required for data to instruction coherence.     |
| `'1'`   | Instruction cache invalidation to the Point of Unification is not required for data to instruction coherence. |

All PEs in the same Inner Shareable shareability domain must have a common value of this field.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_ctr_fieldset_0_idc">IDC, bit \[28\]</span>  
Data cache clean requirements for instruction to data coherence. The meaning of this bit is:

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **IDC** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Data cache clean to the Point of Unification is required for instruction to data coherence, unless <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr">CLIDR</a>.LoC == `'000'` or (<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr">CLIDR</a>.LoUIS == `'000'` and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr">CLIDR</a>.LoUU == `'000'`). |
| `'1'`   | Data cache clean to the Point of Unification is not required for instruction to data coherence.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

If CTR.DIC is 1, then the value reported in this field must be 1.

The Effective value of IDC is 1 if any of the following are true:

- CTR.IDC == 1.
- CLIDR.LoC == `'000'`.
- CLIDR.LoUIS == `'000'` and CLIDR.LoUU == `'000'`.

All PEs in the same Inner Shareable shareability domain must have a common Effective value of IDC.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_ctr_fieldset_0_cwg">CWG, bits \[27:24\]</span>  
Cache writeback granule. Log<sub>2</sub> of the number of words of the maximum size of memory that can be:

- Overwritten as a result of the eviction of a cache entry that has had a memory location in it modified.
- Cleaned as the result of a DC clean instruction.
- Invalidated as the result of a DC invalidate instruction.

A value of `'0000'` indicates that this register does not provide Cache writeback granule information and either:

- The architectural maximum of 512 words (2KB) must be assumed.
- The Cache writeback granule can be determined from maximum cache line size encoded in the Cache Size ID Registers.

Values greater than `'1001'` are reserved.

Arm recommends that an implementation that does not support cache write-back implements this field as `'0001'`. This applies, for example, to an implementation that supports only write-through caches.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_ctr_fieldset_0_erg">ERG, bits \[23:20\]</span>  
Exclusives reservation granule. Log<sub>2</sub> of the number of words of the maximum size of the reservation granule that has been implemented for the Load-Exclusive and Store-Exclusive instructions.

The use of the value `'0000'` is deprecated.

The value `'0001'` and values greater than `'1001'` are reserved.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_ctr_fieldset_0_dminline">DminLine, bits \[19:16\]</span>  
Log<sub>2</sub> of the number of words in the smallest cache line of all the data caches and unified caches between the PE and endpoint that are affected by data cache maintenance operations performed by the PE.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_ctr_fieldset_0_l1ip">L1Ip, bits \[15:14\]</span>  
Level 1 instruction cache policy. Indicates the indexing and tagging policy for the L1 instruction cache.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **L1Ip** | **Meaning**                                      |
|----------|--------------------------------------------------|
| `'00'`   | Reserved.                                        |
| `'01'`   | ASID-tagged Virtual Index, Virtual Tag (AIVIVT). |
| `'10'`   | Virtual Index, Physical Tag (VIPT).              |
| `'11'`   | Physical Index, Physical Tag (PIPT).             |

From Armv8.0, the value `'01'` is not permitted.

Access to this field is RO.

<!-- -->

Bits \[13:4\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_ctr_fieldset_0_iminline">IminLine, bits \[3:0\]</span>  
Log<sub>2</sub> of the number of words in the smallest cache line of all the instruction caches between the PE and endpoint that are affected by instruction cache maintenance operations performed by the PE.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing CTR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0000'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID2 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID2 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadCTR();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadCTR();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadCTR();
    end;
