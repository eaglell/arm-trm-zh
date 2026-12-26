##### ​D24.12.6
MPAMBW1_EL1, MPAM PE-side Maximum Bandwidth Control Register
(EL1)

##### D24.12.6 MPAMBW1_EL1, MPAM PE-side Maximum Bandwidth Control Register (EL1)

The MPAMBW1_EL1 characteristics are:

Purpose  
Enables software to configure a maximum fraction of memory bandwidth that the PE is permitted to use when executing at EL1 with its current PARTID.

<!-- -->

Configuration  
This register is present only when FEAT_MPAM_PE_BW_CTRL is implemented. Otherwise, direct accesses to MPAMBW1_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
MPAMBW1_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_mpambw1_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa41?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa41" />

</div>

<span id="fieldset_aarch64_mpambw1_el1_fieldset_0_hw_scale_enable">HW_SCALE_ENABLE, bit \[63\]</span>  
<span id="field_aarch64_mpambw1_el1_fieldset_0_hw_scale_enable_hw_scale_enable">When MPAMBWIDR_EL1.HAS_HW_SCALE == `'1'`:</span>  
Enables hardware bandwidth scaling of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1">MPAMBW1_EL1</a>.MAX value.

| **HW_SCALE_ENABLE** | **Meaning**                                                           |
|---------------------|-----------------------------------------------------------------------|
| `'0'`               | PE-side memory bandwidth control hardware scaling at EL1 is disabled. |
| `'1'`               | PE-side memory bandwidth control hardware scaling at EL1 is enabled.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpambw1_el1_fieldset_0_hw_scale_enable_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_mpambw1_el1_fieldset_0_enabled">ENABLED, bit \[62\]</span>  
Enables the PE-side memory bandwidth control when at EL1.

| **ENABLED** | **Meaning**                                              |
|-------------|----------------------------------------------------------|
| `'0'`       | The PE-side memory bandwidth control at EL1 is disabled. |
| `'1'`       | The PE-side memory bandwidth control at EL1 is enabled.  |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_mpambw1_el1_fieldset_0_hardlim">HARDLIM, bit \[61\]</span>  
PE-side Maximum Bandwidth Limit Behavior Selection.

| **HARDLIM** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`       | Soft limit: when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1">MPAMBW1_EL1</a>.MAX bandwidth is exceeded, the PE is unregulated unless the downstream memory path is saturated. It is <span class="small">IMPLEMENTATION DEFINED</span> how hardware determines when the downstream memory path is saturated.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `'1'`       | Hard limit: when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1">MPAMBW1_EL1</a>.MAX bandwidth is exceeded, the PE does not use any more bandwidth until the memory bandwidth for the PE falls below <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-6-MPAMBW1-EL1--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL1-?lang=en#reg_aarch64_mpambw1_el1">MPAMBW1_EL1</a>.MAX. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When MPAMBWIDR_EL1.MAX_LIM == `'01'`, access to this field is RAZ/WI.
- When MPAMBWIDR_EL1.MAX_LIM == `'10'`, access to this field is RAO/WI.
- When MPAMBWIDR_EL1.MAX_LIM == `'00'`, access to this field is RW.

<!-- -->

<span id="field_aarch64_mpambw1_el1_fieldset_0_reserved">Bits \[60:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_mpambw1_el1_fieldset_0_max">MAX, bits \[31:0\]</span>  
<span id="field_aarch64_mpambw1_el1_fieldset_0_max_max">When MPAMBWIDR_EL1.HAS_HW_SCALE == `'1'` and MPAMBW1_EL1.HW_SCALE_ENABLE == `'1'`:</span>  
Maximum memory bandwidth allocated to the PE when executing at EL1 with its current PARTID.

The value is represented as a multiplier of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits \[31:16\] represent the integer part of the value.

Bits \[15:(16 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD)\] represent the fractional part of the value. When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD indicates a width less than 16 bits, bits \[(15 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD):0\] are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_mpambw1_el1_fieldset_0_max_conditional">Otherwise</span>  
<span id="field_aarch64_mpambw1_el1_fieldset_0_max_conditional_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mpambw1_el1_fieldset_0_max_conditional_max">MAX, bits \[15:0\]</span>  
Maximum memory bandwidth allocated to the PE when executing at EL1 with its current PARTID.

The value is represented as a fraction of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits \[15:(16 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD)\] represent the fractional part of the value. When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD indicates a width less than 16 bits, bits \[(15 - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-10-MPAMBWIDR-EL1--MPAM-PE-side-Bandwidth-Controls-ID-Register?lang=en#reg_aarch64_mpambwidr_el1">MPAMBWIDR_EL1</a>.BWA_WD):0\] are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing MPAMBW1_EL1

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name `MPAMBW1_EL1` or `MPAMBW1_EL12` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MPAMBW1_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0101'` | `'100'` |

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
        elsif EL2Enabled() && MPAMBW2_EL2().nTRAP_MPAMBW1_EL1 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x908);
        else
            X{64}(t) = DirectReadMPAMBW1_EL1();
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
        elsif ELIsInHost(EL2) then
            X{64}(t) = DirectReadMPAMBW2_EL2();
        else
            X{64}(t) = DirectReadMPAMBW1_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMPAMBW1_EL1();
    end;

###### `MSR MPAMBW1_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0101'` | `'100'` |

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
        elsif EL2Enabled() && MPAMBW2_EL2().nTRAP_MPAMBW1_EL1 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x908) = X{64}(t);
        else
            DirectWriteMPAMBW1_EL1(X{64}(t));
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
        elsif ELIsInHost(EL2) then
            DirectWriteMPAMBW2_EL2(X{64}(t));
        else
            DirectWriteMPAMBW1_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteMPAMBW1_EL1(X{64}(t));
    end;

###### `When FEAT_VHE is implemented MRS <Xt>, MPAMBW1_EL12`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'1010'` | `'0101'` | `'100'` |

    if !IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MPAMBW3_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            X{64}(t) = NVMem(0x908);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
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
                AArch64_SystemAccessTrap(EL2, 0x18);
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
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
                X{64}(t) = DirectReadMPAMBW1_EL1();
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadMPAMBW1_EL1();
        else
            Undefined();
        end;
    end;

###### `When FEAT_VHE is implemented MSR MPAMBW1_EL12, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'1010'` | `'0101'` | `'100'` |

    if !IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MPAMBW3_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            NVMem(0x908) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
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
                AArch64_SystemAccessTrap(EL2, 0x18);
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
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
                DirectWriteMPAMBW1_EL1(X{64}(t));
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            DirectWriteMPAMBW1_EL1(X{64}(t));
        else
            Undefined();
        end;
    end;
