##### ​D24.2.41
CTR_EL0, Cache Type Register

##### D24.2.41 CTR_EL0, Cache Type Register

The CTR_EL0 characteristics are:

Purpose  
Provides information about the architecture of the caches.

<!-- -->

Configuration  
AArch64 System register CTR_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr">CTR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CTR_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CTR_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_ctr_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4f4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4f4" />

</div>

<span id="field_aarch64_ctr_el0_fieldset_0_reserved">Bits \[63:48\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_ctr_el0_fieldset_0_tcwg">TCWG, bits \[47:44\]</span>  
<span id="field_aarch64_ctr_el0_fieldset_0_tcwg_tcwg">When FEAT_MTE2 is implemented:</span>  
Tag cache writeback granule. Log<sub>2</sub> of the number of words of the maximum size of memory that can be:

- Overwritten as a result of the eviction of an MTE tag cache entry that has had a memory location in it modified.
- Cleaned as the result of a DC clean tag instruction or a DC clean tag and data instruction.
- Invalidated as the result of a DC invalidate tag instruction or a DC invalidate tag and data instruction.

A value of `'0000'` indicates that this register does not provide Tag cache writeback granule information and either:

- The architectural maximum of 512 words (2KB) must be assumed.
- The Tag cache writeback granule can be determined from maximum cache line size encoded in the Cache Size ID Registers.

Values greater than `'1001'` are reserved.

Arm recommends that an implementation that does not support cache write-back implements this field as `'0001'`. This applies, for example, to an implementation that supports only write-through caches.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_aarch64_ctr_el0_fieldset_0_tcwg_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_CTR_EL0_fieldset_0_Reserved">Bits \[43:38\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_ctr_el0_fieldset_0_tminline">TminLine, bits \[37:32\]</span>  
<span id="field_aarch64_ctr_el0_fieldset_0_tminline_tminline">When FEAT_MTE2 is implemented:</span>  
Tag minimum Line. Log<sub>2</sub> of the number of words covered by Allocation Tags in the smallest cache line of all caches between the PE and endpoint which can contain Allocation Tags and that are affected by cache maintenance operations performed by the PE that operate on Allocation Tags.

> #### Note
>
> - For an implementation with at least one unified data and tag cache before the PoC, where cache lines contain 64 bytes of data and 4 Allocation Tags, this will be log<sub>2</sub>(64/4) = 4, and the same as DminLine.
> - For an implementation with Allocation Tags in separate tag cache lines in each tag cache before the PoC, and 128 Allocation Tags per line, this will be log<sub>2</sub>(128\*16/4) = 9.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_aarch64_ctr_el0_fieldset_0_tminline_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[31\]  
Reserved, <span class="small">RES1</span>.

<!-- -->

Bit \[30\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_ctr_el0_fieldset_0_dic">DIC, bit \[29\]</span>  
Instruction cache invalidation requirements for data to instruction coherence.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **DIC** | **Meaning**                                                                                                   |
|---------|---------------------------------------------------------------------------------------------------------------|
| `'0'`   | Instruction cache invalidation to the Point of Unification is required for data to instruction coherence.     |
| `'1'`   | Instruction cache invalidation to the Point of Unification is not required for data to instruction coherence. |

All PEs in the same Inner Shareable shareability domain must have a common value of this field.

> #### Note
>
> If CTR_EL0.DIC is 1, instruction cache maintenance is not required after overwriting instructions, including for different VA aliases of the affected Locations, regardless of the value of CTR_EL0.L1Ip.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_ctr_el0_fieldset_0_idc">IDC, bit \[28\]</span>  
Data cache clean requirements for instruction to data coherence. The meaning of this bit is:

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **IDC** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Data cache clean to the Point of Unification is required for instruction to data coherence, unless <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1">CLIDR_EL1</a>.LoC == `'000'` or (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1">CLIDR_EL1</a>.LoUIS == `'000'` and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1">CLIDR_EL1</a>.LoUU == `'000'`). |
| `'1'`   | Data cache clean to the Point of Unification is not required for instruction to data coherence.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

If CTR_EL0.DIC is 1 then the value reported in this field must also be 1.

The Effective value of IDC is 1 if any of the following are true:

- CTR_EL0.IDC == 1.
- CLIDR_EL1.LoC == `'000'`.
- CLIDR_EL1.LoUIS == `'000'` and CLIDR_EL1.LoUU == `'000'`.

All PEs in the same Inner Shareable shareability domain must have a common Effective value of IDC.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_ctr_el0_fieldset_0_cwg">CWG, bits \[27:24\]</span>  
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

<span id="field_aarch64_ctr_el0_fieldset_0_erg">ERG, bits \[23:20\]</span>  
Exclusives reservation granule. Log<sub>2</sub> of the number of words of the maximum size of the reservation granule that has been implemented for the Load-Exclusive and Store-Exclusive instructions.

The use of the value `'0000'` is deprecated.

The value `'0001'` and values greater than `'1001'` are reserved.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_ctr_el0_fieldset_0_dminline">DminLine, bits \[19:16\]</span>  
Log<sub>2</sub> of the number of words in the smallest cache line of all the data caches and unified caches between the PE and endpoint that are affected by data cache maintenance operations performed by the PE.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_ctr_el0_fieldset_0_l1ip">L1Ip, bits \[15:14\]</span>  
Level 1 instruction cache policy. Indicates the indexing and tagging policy for the L1 instruction cache.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **L1Ip** | **Meaning**                                      |
|----------|--------------------------------------------------|
| `'00'`   | Reserved.                                        |
| `'01'`   | ASID-tagged Virtual Index, Virtual Tag (AIVIVT). |
| `'10'`   | Virtual Index, Physical Tag (VIPT).              |
| `'11'`   | Physical Index, Physical Tag (PIPT).             |

From Armv8.0, the value `'01'` is reserved.

Access to this field is RO.

<!-- -->

Bits \[13:4\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_ctr_el0_fieldset_0_iminline">IminLine, bits \[3:0\]</span>  
Log<sub>2</sub> of the number of words in the smallest cache line of all the instruction caches between the PE and endpoint that are affected by instruction cache maintenance operations performed by the PE.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing CTR_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CTR_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0000'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif EffectivelyAtEL0NotInHost() then
        if SCTLR_EL1().UCT == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && HCR_EL2().TID2 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().CTR_EL0 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadCTR_EL0();
        end;
    elsif EffectivelyAtEL0InHost() then
        if SCTLR_EL2().UCT == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadCTR_EL0();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID2 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().CTR_EL0 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadCTR_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadCTR_EL0();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCTR_EL0();
    end;
