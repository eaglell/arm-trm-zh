##### ​D24.5.32
SPMCFGR_EL1, System Performance Monitors Configuration
Register

##### D24.5.32 SPMCFGR_EL1, System Performance Monitors Configuration Register

The SPMCFGR_EL1 characteristics are:

Purpose  
Describes the capabilities of System PMU \<s\>.

<!-- -->

Configuration  
This register is present only when FEAT_SPMU is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SPMCFGR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SPMCFGR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_spmcfgr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a39d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a39d" />

</div>

<span id="field_aarch64_spmcfgr_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_spmcfgr_el1_fieldset_0_ncg">NCG, bits \[31:28\]</span>  
Counter Groups.

Defines the number of counter groups implemented by System PMU \<s\>, minus one.

If this field is zero, then one counter group is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-33-SPMCGCR-n--EL1--System-PMU-Counter-Group-Configuration-Registers--n---0---1?lang=en#reg_aarch64_spmcgcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-33-SPMCGCR-n--EL1--System-PMU-Counter-Group-Configuration-Registers--n---0---1?lang=en#reg_aarch64_spmcgcrn_el1">SPMCGCR&lt;n&gt;_EL1</a> read-as-zero.

Otherwise, for each counter group \<m\>, SPMCGCR\<m DIV 8\>\_EL1.N\<m MOD 8\> defines the number of counters in the group.

Locating the first counter in each group depends on the number of implemented groups. Each counter group starts with counter:

- SPMEVTYPER\<m×32\>\_EL0, meaning there are at most 32 counters per group, if there are 2 counter groups.
- SPMEVTYPER\<m×16\>\_EL0, meaning there are at most 16 counters per group, if there are 3 or 4 counter groups.
- SPMEVTYPER\<m×8\>\_EL0, meaning there are at most 8 counters per group, if there are between 5 and 8 counter groups.
- SPMEVTYPER\<m×4\>\_EL0, meaning there are at most 4 counters per group, if there are more than 8 counter groups.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_AArch64_SPMCFGR_EL1_fieldset_0_Reserved">Bits \[27:25\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_spmcfgr_el1_fieldset_0_hdbg">HDBG, bit \[24\]</span>  
Halt-on-debug supported. For more information on this field, see ‘CoreSight PMU Architecture’.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_spmcfgr_el1_fieldset_0_tro">TRO, bit \[23\]</span>  
Trace output supported. For more information on this field, see ‘CoreSight PMU Architecture’.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_spmcfgr_el1_fieldset_0_ss">SS, bit \[22\]</span>  
Snapshot supported. For more information on this field, see ‘CoreSight PMU Architecture’.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_spmcfgr_el1_fieldset_0_fzo">FZO, bit \[21\]</span>  
Freeze-on-overflow supported. For more information on this field, see ‘CoreSight PMU Architecture’.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_spmcfgr_el1_fieldset_0_msi">MSI, bit \[20\]</span>  
Message-signaled interrupts supported. For more information on this field, see ‘CoreSight PMU Architecture’.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

Bit \[19\]  
Reserved, RAO.

<!-- -->

Bit \[18\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_spmcfgr_el1_fieldset_0_na">NA, bit \[17\]</span>  
No write access when running. For more information on this field, see ‘CoreSight PMU Architecture’.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_spmcfgr_el1_fieldset_0_ex">EX, bit \[16\]</span>  
Export supported. For more information on this field, see ‘CoreSight PMU Architecture’.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

Bits \[15:14\]  
Reserved, RAZ.

<!-- -->

<span id="field_aarch64_spmcfgr_el1_fieldset_0_size">SIZE, bits \[13:8\]</span>  
Counter size. The size of the largest counter implemented by System PMU \<s\>.

| **SIZE**   | **Meaning**      |
|------------|------------------|
| `'000111'` | 8-bit counters.  |
| `'001001'` | 10-bit counters. |
| `'001011'` | 12-bit counters. |
| `'001111'` | 16-bit counters. |
| `'010011'` | 20-bit counters. |
| `'010111'` | 24-bit counters. |
| `'011111'` | 32-bit counters. |
| `'100011'` | 36-bit counters. |
| `'100111'` | 40-bit counters. |
| `'101011'` | 44-bit counters. |
| `'101111'` | 48-bit counters. |
| `'110011'` | 52-bit counters. |
| `'110111'` | 56-bit counters. |
| `'111111'` | 64-bit counters. |

All other values are reserved.

Not all counters must be this size. For example, a System PMU might include a mix of 32-bit and 64-bit counters.

<!-- -->

<span id="field_aarch64_spmcfgr_el1_fieldset_0_n">N, bits \[7:0\]</span>  
Number of event counters implemented by System PMU \<s\>, minus 1.

| **N**        | **Meaning**                                                        |
|--------------|--------------------------------------------------------------------|
| `0x00..0x3F` | Number of event counters implemented by System PMU \<s\>, minus 1. |

All other values are reserved.

###### Accessing SPMCFGR_EL1

To access SPMCFGR_EL1 for System PMU \<s\>, set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0">SPMSELR_EL0</a>.SYSPMUSEL to s.

SPMCFGR_EL1 reads-as-zero if System PMU \<s\> is not implemented.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SPMCFGR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'000'` | `'1001'` | `'1101'` | `'111'` |

    if !(IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nSPMID == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && SPMACCESSR_EL2()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadSPMCFGR_EL1(UInt(SPMSELR_EL0().SYSPMUSEL));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadSPMCFGR_EL1(UInt(SPMSELR_EL0().SYSPMUSEL));
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSPMCFGR_EL1(UInt(SPMSELR_EL0().SYSPMUSEL));
    end;
