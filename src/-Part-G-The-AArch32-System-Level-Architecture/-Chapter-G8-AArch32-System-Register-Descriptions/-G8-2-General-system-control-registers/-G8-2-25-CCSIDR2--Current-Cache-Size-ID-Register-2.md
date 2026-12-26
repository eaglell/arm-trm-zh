##### ​G8.2.25
CCSIDR2, Current Cache Size ID Register 2

##### G8.2.25 CCSIDR2, Current Cache Size ID Register 2

The CCSIDR2 characteristics are:

Purpose  
Provides information about the architecture of the currently selected cache.

<!-- -->

Configuration  
AArch32 System register CCSIDR2 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-30-CCSIDR2-EL1--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch64_ccsidr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-30-CCSIDR2-EL1--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch64_ccsidr2_el1">CCSIDR2_EL1[31:0]</a>.

AArch32 System register CCSIDR2 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-31-CCSIDR-EL1--Current-Cache-Size-ID-Register?lang=en#reg_aarch64_ccsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-31-CCSIDR-EL1--Current-Cache-Size-ID-Register?lang=en#reg_aarch64_ccsidr_el1">CCSIDR_EL1[63:32]</a>.

This register is present only when FEAT_AA32EL1 is implemented and FEAT_CCIDX is implemented. Otherwise, direct accesses to CCSIDR2 are <span class="small">UNDEFINED</span>.

The implementation includes one CCSIDR2 for each cache that it can access. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr">CSSELR</a> and the Security state select which Cache Size ID Register is accessible.

<!-- -->

Attributes  
CCSIDR2 is a 32-bit register.

###### Field descriptions

<div id="aarch32_ccsidr2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8990d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8990d" />

</div>

<span id="field_aarch32_ccsidr2_fieldset_0_reserved">Bits \[31:24\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_ccsidr2_fieldset_0_numsets">NumSets, bits \[23:0\]</span>  
(Number of sets in cache) - 1, therefore a value of 0 indicates 1 set in the cache. The number of sets does not have to be a power of 2.

###### Accessing CCSIDR2

If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr">CSSELR</a>.{Level, InD} is programmed to a cache level that is not implemented, then on a read of the CCSIDR2 the behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>, and can be one of the following:

- The CCSIDR2 read is treated as NOP.
- The CCSIDR2 read is <span class="small">UNDEFINED</span>.
- The CCSIDR2 read returns an <span class="small">UNKNOWN</span> value.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'001'`  | `'0000'` | `'0000'` | `'010'`  |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_CCIDX)) then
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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID2 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_EVT) && HCR2().TID4 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadCCSIDR2();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadCCSIDR2();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadCCSIDR2();
    end;
