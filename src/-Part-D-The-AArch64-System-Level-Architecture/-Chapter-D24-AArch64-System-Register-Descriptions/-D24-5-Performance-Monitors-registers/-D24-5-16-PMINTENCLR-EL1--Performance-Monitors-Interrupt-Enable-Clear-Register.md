##### ​D24.5.16
PMINTENCLR_EL1, Performance Monitors Interrupt Enable Clear
Register

##### D24.5.16 PMINTENCLR_EL1, Performance Monitors Interrupt Enable Clear Register

The PMINTENCLR_EL1 characteristics are:

Purpose  
Allows software to disable the generation of interrupt requests or, when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep">FEAT_EBEP</a> is implemented, PMU Profiling exceptions on overflows from the following counters:

- The cycle counter <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0</a>.
- The event counters <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0">PMEVCNTR&lt;n&gt;_EL0</a>.
- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_icntr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_icntr">FEAT_PMUv3_ICNTR</a> is implemented, the instruction counter <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0">PMICNTR_EL0</a>.

Reading from this register shows which overflow interrupt requests or PMU Profiling exceptions are enabled.

<!-- -->

Configuration  
AArch64 System register PMINTENCLR_EL1 bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-17-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_pmintenset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-17-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_pmintenset_el1">PMINTENSET_EL1[63:0]</a>.

AArch64 System register PMINTENCLR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-12-PMINTENCLR--Performance-Monitors-Interrupt-Enable-Clear-register?lang=en#reg_aarch32_pmintenclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-12-PMINTENCLR--Performance-Monitors-Interrupt-Enable-Clear-register?lang=en#reg_aarch32_pmintenclr">PMINTENCLR[31:0]</a>.

AArch64 System register PMINTENCLR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-13-PMINTENSET--Performance-Monitors-Interrupt-Enable-Set-register?lang=en#reg_aarch32_pmintenset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-13-PMINTENSET--Performance-Monitors-Interrupt-Enable-Set-register?lang=en#reg_aarch32_pmintenset">PMINTENSET[31:0]</a>.

AArch64 System register PMINTENCLR_EL1 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-38-PMINTENCLR-EL1--Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_pmu_pmintenclr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-38-PMINTENCLR-EL1--Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_pmu_pmintenclr_el1">PMINTENCLR_EL1[31:0]</a>.

AArch64 System register PMINTENCLR_EL1 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-39-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_pmu_pmintenset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-39-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_pmu_pmintenset_el1">PMINTENSET_EL1[31:0]</a>.

AArch64 System register PMINTENCLR_EL1 bits \[63:32\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-38-PMINTENCLR-EL1--Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_pmu_pmintenclr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-38-PMINTENCLR-EL1--Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_pmu_pmintenclr_el1">PMINTENCLR_EL1[63:32]</a> when FEAT_PMUv3p9 is implemented or FEAT_PMUv3_EXT64 is implemented.

AArch64 System register PMINTENCLR_EL1 bits \[63:32\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-39-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_pmu_pmintenset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-39-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_pmu_pmintenset_el1">PMINTENSET_EL1[63:32]</a> when FEAT_PMUv3p9 is implemented or FEAT_PMUv3_EXT64 is implemented.

This register is present only when FEAT_PMUv3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMINTENCLR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PMINTENCLR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pmintenclr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89882?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89882" />

</div>

<span id="field_aarch64_pmintenclr_el1_fieldset_0_reserved">Bits \[63:33\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmintenclr_el1_fieldset_0_f0">F0, bit \[32\]</span>  
<span id="field_aarch64_pmintenclr_el1_fieldset_0_f0_f0">When FEAT_PMUv3_ICNTR is implemented:</span>  
Interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0">PMICNTR_EL0</a> disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0">PMICNTR_EL0</a>. On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0">PMICNTR_EL0</a> enable status.

| **F0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0">PMICNTR_EL0</a> disabled. |
| `'1'`  | Interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0">PMICNTR_EL0</a> enabled.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- Access to this field is RAZ/WI if all of the following are true:
  - EL3 is implemented.
  - PSTATE.EL != EL3.
  - MDCR_EL3.EnPM2 == `'0'`.
- Access to this field is RAZ/WI if all of the following are true:
  - FEAT_FGT2 is implemented.
  - EL2Enabled().
  - EL1 is the current Exception level.
  - (EL3 is implemented and SCR_EL3.FGTEn2 == `'0'`) or (HDFGRTR2_EL2.nPMICFILTR_EL0 == `'0'` and HDFGWTR2_EL2.nPMICFILTR_EL0 == `'0'`).
- Access to this field is WO/RAZ if all of the following are true:
  - FEAT_FGT2 is implemented.
  - EL2Enabled().
  - EL1 is the current Exception level.
  - (EL3 is implemented and SCR_EL3.FGTEn2 == `'0'`) or HDFGRTR2_EL2.nPMICFILTR_EL0 == `'0'`.
- Access to this field is RO if all of the following are true:
  - FEAT_FGT2 is implemented.
  - EL2Enabled().
  - EL1 is the current Exception level.
  - (EL3 is implemented and SCR_EL3.FGTEn2 == `'0'`) or HDFGWTR2_EL2.nPMICFILTR_EL0 == `'0'`.
- Otherwise, access to this field is W1C.

<span id="field_aarch64_pmintenclr_el1_fieldset_0_f0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pmintenclr_el1_fieldset_0_c">C, bit \[31\]</span>  
Interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0</a> disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0</a>. On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0</a> enable status.

| **C** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|-------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'` | Interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0</a> disabled. |
| `'1'` | Interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0</a> enabled.  |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Access to this field is W1C.

<!-- -->

<span id="field_aarch64_pmintenclr_el1_fieldset_0_pm">P\<m\>, bit \[m\], for m = 30 to 0</span>  
Interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0">PMEVCNTR&lt;m&gt;_EL0</a> disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0">PMEVCNTR&lt;m&gt;_EL0</a>. On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0">PMEVCNTR&lt;m&gt;_EL0</a> enable status.

| **P\<m\>** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | Interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0">PMEVCNTR&lt;m&gt;_EL0</a> disabled. |
| `'1'`      | Interrupt request or PMU Profiling exception on unsigned overflow of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0">PMEVCNTR&lt;m&gt;_EL0</a> enabled.  |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= GetNumEventCountersAccessible(), access to this field is RAZ/WI.
- Otherwise, access to this field is W1C.

###### Accessing PMINTENCLR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PMINTENCLR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1110'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMINTEN == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMINTENCLR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMINTENCLR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPMINTENCLR_EL1();
    end;

###### `MSR PMINTENCLR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1110'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMINTEN == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            Write_PMINTENCLR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            Write_PMINTENCLR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        Write_PMINTENCLR_EL1(X{64}(t));
    end;
