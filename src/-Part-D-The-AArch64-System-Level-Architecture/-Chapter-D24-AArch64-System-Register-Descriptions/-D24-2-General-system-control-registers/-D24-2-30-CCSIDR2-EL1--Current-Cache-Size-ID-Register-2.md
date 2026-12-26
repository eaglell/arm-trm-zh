##### ​D24.2.30
CCSIDR2_EL1, Current Cache Size ID Register 2

##### D24.2.30 CCSIDR2_EL1, Current Cache Size ID Register 2

The CCSIDR2_EL1 characteristics are:

Purpose  
Provides the information about the architecture of the currently selected cache from bits\[63:32\] of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-31-CCSIDR-EL1--Current-Cache-Size-ID-Register?lang=en#reg_aarch64_ccsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-31-CCSIDR-EL1--Current-Cache-Size-ID-Register?lang=en#reg_aarch64_ccsidr_el1">CCSIDR_EL1</a>.

<!-- -->

Configuration  
AArch64 System register CCSIDR2_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-25-CCSIDR2--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch32_ccsidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-25-CCSIDR2--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch32_ccsidr2">CCSIDR2[31:0]</a>.

AArch64 System register CCSIDR2_EL1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-31-CCSIDR-EL1--Current-Cache-Size-ID-Register?lang=en#reg_aarch64_ccsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-31-CCSIDR-EL1--Current-Cache-Size-ID-Register?lang=en#reg_aarch64_ccsidr_el1">CCSIDR_EL1[63:32]</a> when FEAT_CCIDX is implemented.

This register is present only when FEAT_CCIDX is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to CCSIDR2_EL1 are <span class="small">UNDEFINED</span>.

In an implementation which does not support AArch32 at EL1, it is <span class="small">IMPLEMENTATION DEFINED</span> whether reading this register gives an <span class="small">UNKNOWN</span> value or is <span class="small">UNDEFINED</span>.

The implementation includes one CCSIDR2_EL1 for each cache that it can access. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-40-CSSELR-EL1--Cache-Size-Selection-Register?lang=en#reg_aarch64_csselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-40-CSSELR-EL1--Cache-Size-Selection-Register?lang=en#reg_aarch64_csselr_el1">CSSELR_EL1</a> selects which Cache Size ID Register is accessible.

<!-- -->

Attributes  
CCSIDR2_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_ccsidr2_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ace6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ace6" />

</div>

<span id="field_aarch64_ccsidr2_el1_fieldset_0_reserved">Bits \[63:24\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_ccsidr2_el1_fieldset_0_numsets">NumSets, bits \[23:0\]</span>  
(Number of sets in cache) - 1, therefore a value of 0 indicates 1 set in the cache. The number of sets does not have to be a power of 2.

###### Accessing CCSIDR2_EL1

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-40-CSSELR-EL1--Cache-Size-Selection-Register?lang=en#reg_aarch64_csselr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-40-CSSELR-EL1--Cache-Size-Selection-Register?lang=en#reg_aarch64_csselr_el1">CSSELR_EL1</a>.{TnD, Level, InD} is programmed to a cache level that is not implemented, then on a read of the CCSIDR2_EL1 the behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>, and can be one of the following:

- The CCSIDR2_EL1 read is treated as NOP.
- The CCSIDR2_EL1 read is <span class="small">UNDEFINED</span>. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_idst" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_idst">FEAT_IDST</a> is implemented, this is permitted to be reported with EC syndrome value `0x18`.
- The CCSIDR2_EL1 read returns an <span class="small">UNKNOWN</span> value.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CCSIDR2_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'001'` | `'0000'` | `'0000'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_CCIDX) && IsFeatureImplemented(FEAT_AA64)) then
        UnimplementedIDRegister();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID2 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadCCSIDR2_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadCCSIDR2_EL1();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCCSIDR2_EL1();
    end;
