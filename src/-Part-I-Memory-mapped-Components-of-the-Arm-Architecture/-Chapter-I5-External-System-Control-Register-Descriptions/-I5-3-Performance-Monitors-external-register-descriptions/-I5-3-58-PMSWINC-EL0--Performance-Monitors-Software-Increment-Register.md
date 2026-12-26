##### ​I5.3.58
PMSWINC_EL0, Performance Monitors Software Increment
Register

##### I5.3.58 PMSWINC_EL0, Performance Monitors Software Increment Register

The PMSWINC_EL0 characteristics are:

Purpose  
Increments a counter that is configured to count the Software increment event, event `0x00`. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0000--SW-INCR--Instruction-architecturally-executed--Condition-code-check-pass--software-increment?lang=en#event_sw_incr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0000--SW-INCR--Instruction-architecturally-executed--Condition-code-check-pass--software-increment?lang=en#event_sw_incr">‘SW_INCR’</a>.

<!-- -->

Configuration  
External register PMSWINC_EL0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-23-PMSWINC-EL0--Performance-Monitors-Software-Increment-Register?lang=en#reg_aarch64_pmswinc_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-23-PMSWINC-EL0--Performance-Monitors-Software-Increment-Register?lang=en#reg_aarch64_pmswinc_el0">PMSWINC_EL0[31:0]</a>.

External register PMSWINC_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-17-PMSWINC--Performance-Monitors-Software-Increment-register?lang=en#reg_aarch32_pmswinc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-17-PMSWINC--Performance-Monitors-Software-Increment-register?lang=en#reg_aarch32_pmswinc">PMSWINC[31:0]</a>.

This register is present only when FEAT_PMUv3_EXT32 is implemented, FEAT_PMUv3p9 is not implemented, and an implementation implements PMSWINC_EL0.

PMSWINC_EL0 is in the Core power domain.

If this register is implemented, use of it is deprecated.

If 1 is written to bit \[n\] from the external debug interface, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether or not a SW_INCR event is created for counter n. This is consistent with not implementing the register in the external debug interface.

<!-- -->

Attributes  
PMSWINC_EL0 is a 32-bit register.

###### Field descriptions

<div id="pmu_pmswinc_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad9b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad9b" />

</div>

<span id="field_pmu_pmswinc_el0_fieldset_0_reserved">Bit \[31\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmswinc_el0_fieldset_0_pm">P\<m\>, bit \[m\], for m = 30 to 0</span>  
Event counter software increment bit for <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-29-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_pmu_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-29-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_pmu_pmevcntrn_el0">PMEVCNTR&lt;m&gt;_EL0</a>.

| **P\<m\>** | **Meaning**                                                                                                          |
|------------|----------------------------------------------------------------------------------------------------------------------|
| `'0'`      | No action. The write to this bit is ignored.                                                                         |
| `'1'`      | It is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether a SW_INCR event is generated for event counter m. |

Accessing this field has the following behavior:

- When m \>= NUM_PMU_COUNTERS, access to this field is RAZ/WI.
- When SoftwareLockStatus(addrdesc), access to this field is RAZ/WI.
- Otherwise, access to this field is WO/RAZ.

###### Accessing PMSWINC_EL0

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3p9">FEAT_PMUv3p9</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_ext64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_ext64">FEAT_PMUv3_EXT64</a> are implemented, this location is used for accesses to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-61-PMZR-EL0--Performance-Monitors-Zero-with-Mask?lang=en#reg_pmu_pmzr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-61-PMZR-EL0--Performance-Monitors-Zero-with-Mask?lang=en#reg_pmu_pmzr_el0">PMZR_EL0</a>.

Accesses to this register use the following encodings:

Accessible at offset `0xCA0` from the PMU block

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are WI.
- Otherwise, accesses to this register are WO.
