##### ​D24.12.10
MPAMBWIDR_EL1, MPAM PE-side Bandwidth Controls ID
Register

##### D24.12.10 MPAMBWIDR_EL1, MPAM PE-side Bandwidth Controls ID Register

The MPAMBWIDR_EL1 characteristics are:

Purpose  
Indicates the supported PE-side memory bandwidth parameter values.

<!-- -->

Configuration  
This register is present only when FEAT_MPAM_PE_BW_CTRL is implemented. Otherwise, direct accesses to MPAMBWIDR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
MPAMBWIDR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_mpambwidr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d17?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d17" />

</div>

<span id="field_aarch64_mpambwidr_el1_fieldset_0_has_hw_scale">HAS_HW_SCALE, bit \[63\]</span>  
Indicates whether hardware support for auto-scaling of MPAMBWn_ELx.MAX and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>.CAP limits is available.

If FEAT_SME is implemented, also indicates whether hardware support for auto-scaling of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1">MPAMBWSM_EL1</a>.MAX is available.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **HAS_HW_SCALE** | **Meaning**                                           |
|------------------|-------------------------------------------------------|
| `'0'`            | Hardware support for auto-scaling is not implemented. |
| `'1'`            | Hardware support for auto-scaling is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_aarch64_mpambwidr_el1_fieldset_0_reserved">Bits \[62:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_mpambwidr_el1_fieldset_0_max_lim">MAX_LIM, bits \[31:30\]</span>  
Indicates the implemented maximum bandwidth limit partitioning behaviors.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MAX_LIM** | **Meaning**                                               |
|-------------|-----------------------------------------------------------|
| `'00'`      | Both soft limit and hard limit behaviors are implemented. |
| `'01'`      | Soft limit behavior is implemented.                       |
| `'10'`      | Hard limit behavior is implemented.                       |

Access to this field is RO.

<!-- -->

<span id="field_AArch64_MPAMBWIDR_EL1_fieldset_0_Reserved">Bits \[29:6\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_mpambwidr_el1_fieldset_0_bwa_wd">BWA_WD, bits \[5:0\]</span>  
Indicates the number of implemented bits in the bandwidth allocation fields MPAMBWn_ELx.MAX and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-9-MPAMBWCAP-EL2--MPAM-PE-side-Maximum-Bandwidth-Limit-Virtualization-Register?lang=en#reg_aarch64_mpambwcap_el2">MPAMBWCAP_EL2</a>.CAP.

If FEAT_SME is implemented, this field also indicates the number of implemented bits in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-11-MPAMBWSM-EL1--MPAM-Streaming-Mode-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambwsm_el1">MPAMBWSM_EL1</a>.MAX.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BWA_WD**           | **Meaning**                                                    |
|----------------------|----------------------------------------------------------------|
| `'000001'..'010000'` | Number of implemented bits in the bandwidth allocation fields. |

Access to this field is RO.

###### Accessing MPAMBWIDR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MPAMBWIDR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0100'` | `'101'` |

    if !IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MPAMBW3_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MPAMBW3_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EL2Enabled() && MPAMBW2_EL2().nTRAP_MPAMBWIDR_EL1 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadMPAMBWIDR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MPAMBW3_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadMPAMBWIDR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMPAMBWIDR_EL1();
    end;
