##### ​D24.2.82 ID_AA64DFR1_EL1, AArch64 Debug
Feature Register 1

##### D24.2.82 ID_AA64DFR1_EL1, AArch64 Debug Feature Register 1

The ID_AA64DFR1_EL1 characteristics are:

Purpose  
Provides top-level information about the debug system in AArch64.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64DFR1_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_AA64DFR1_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_id_aa64dfr1_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b06a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b06a" />

</div>

<span id="fieldset_aarch64_id_aa64dfr1_el1_fieldset_0_abl_cmps">ABL_CMPs, bits \[63:56\]</span>  
<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_abl_cmps_abl_cmps">When FEAT_ABLE is implemented:</span>  
Number of breakpoints that support address linking, minus 1.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ABL_CMPs** | **Meaning**                                                 |
|--------------|-------------------------------------------------------------|
| `0x00..0x3F` | Number of breakpoints that support address linking minus 1. |

All other values are reserved.

The number of breakpoints that support address linking is never more than either the number of breakpoints or the number of watchpoints.

Access to this field is RO.

<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_abl_cmps_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_dpfzs">DPFZS, bits \[55:52\]</span>  
Behavior of the cycle counter when event counting is frozen by a Statistical Profiling management event.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **DPFZS** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`  | The cycle counter <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0</a> is never affected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0">PMCR_EL0</a>.FZS.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `'0001'`  | The cycle counter <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0</a> does not count when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0">PMCR_EL0</a>.DP is 1 and counting by event counters accessible to EL1 is frozen by the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0">PMCR_EL0</a>.FZS mechanism. |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spe_dpfzs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spe_dpfzs">FEAT_SPE_DPFZS</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_ebep">EBEP, bits \[51:48\]</span>  
Exception-based event profiling.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EBEP** | **Meaning**                                      |
|----------|--------------------------------------------------|
| `'0000'` | Exception-based event profiling not implemented. |
| `'0001'` | Exception-based event profiling implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep">FEAT_EBEP</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_ite">ITE, bits \[47:44\]</span>  
Instrumentation Trace Extension.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ITE**  | **Meaning**                                      |
|----------|--------------------------------------------------|
| `'0000'` | Instrumentation Trace Extension not implemented. |
| `'0001'` | Instrumentation Trace Extension implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ite" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ite">FEAT_ITE</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_able">ABLE, bits \[43:40\]</span>  
Address Breakpoint Linking Extension.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ABLE** | **Meaning**                                           |
|----------|-------------------------------------------------------|
| `'0000'` | Address Breakpoint Linking Extension not implemented. |
| `'0001'` | Address Breakpoint Linking Extension implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_able" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_able">FEAT_ABLE</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_pmicntr">PMICNTR, bits \[39:36\]</span>  
PMU fixed-function instruction counter.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PMICNTR** | **Meaning**                                             |
|-------------|---------------------------------------------------------|
| `'0000'`    | PMU fixed-function instruction counter not implemented. |
| `'0001'`    | PMU fixed-function instruction counter implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_icntr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_icntr">FEAT_PMUv3_ICNTR</a> implements the functionality identified by the value `'0001'`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a> is not implemented, then the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_spmu">SPMU, bits \[35:32\]</span>  
System PMU extension.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SPMU** | **Meaning**                                  |
|----------|----------------------------------------------|
| `'0000'` | System PMU extension not implemented.        |
| `'0001'` | System PMU extension implemented.            |
| `'0010'` | As `'0001'`, and adds support for SPMZR_EL0. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spmu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spmu">FEAT_SPMU</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spmu2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spmu2">FEAT_SPMU2</a> implements the functionality identified by the value `'0010'`.

From Armv9.5, the value `'0001'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_ctx_cmps">CTX_CMPs, bits \[31:24\]</span>  
Context-aware breakpoints.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CTX_CMPs** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0x00`       | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1">ID_AA64DFR0_EL1</a>.CTX_CMPs is the number of context-aware breakpoints, minus 1. |
| `0x01..0x3F` | Number of context-aware breakpoints minus 1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

All other values are reserved.

If 16 or fewer context-aware breakpoints are implemented, then the value of this field is either `0x00` or the same as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1">ID_AA64DFR0_EL1</a>.CTX_CMPs. If more than 16 context-aware breakpoints are implemented, then the value `0x00` is not permitted.

Values greater than ID_AA64DFR1_EL1.BRPs are not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_wrps">WRPs, bits \[23:16\]</span>  
Watchpoints.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **WRPs**     | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0x00`       | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1">ID_AA64DFR0_EL1</a>.WRPs is the number of watchpoints, minus 1. |
| `0x01..0x3F` | Number of watchpoints minus 1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_brps">BRPs, bits \[15:8\]</span>  
Breakpoints.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BRPs**     | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0x00`       | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1">ID_AA64DFR0_EL1</a>.BRPs is the number of breakpoints, minus 1. |
| `0x01..0x3F` | Number of breakpoints minus 1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

All other values are reserved.

If more than 16 breakpoints are implemented, or the index of the highest numbered context-aware breakpoint is not the number of breakpoints minus 1, then the value `0x00` is not permitted.

Nonzero values less than <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1">ID_AA64DFR0_EL1</a>.BRPs are not permitted.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_aa64dfr1_el1_fieldset_0_syspmuid">SYSPMUID, bits \[7:0\]</span>  
<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_syspmuid_syspmuid">When FEAT_SPMU is implemented:</span>  
System PMU ID. Indicates the largest value that can be written to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0">SPMSELR_EL0</a>.SYSPMUSEL.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SYSPMUID** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0x00..0x1F` | The largest supported value that can be written to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0">SPMSELR_EL0</a>.SYSPMUSEL. |

All other values are reserved.

Since System PMUs might not be contiguously accessible, this field does not necessarily indicate the total number of accessible System PMUs.

Access to this field is RO.

<span id="field_aarch64_id_aa64dfr1_el1_fieldset_0_syspmuid_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing ID_AA64DFR1_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_AA64DFR1_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0101'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID3 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64DFR1_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64DFR1_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_AA64DFR1_EL1();
    end;
