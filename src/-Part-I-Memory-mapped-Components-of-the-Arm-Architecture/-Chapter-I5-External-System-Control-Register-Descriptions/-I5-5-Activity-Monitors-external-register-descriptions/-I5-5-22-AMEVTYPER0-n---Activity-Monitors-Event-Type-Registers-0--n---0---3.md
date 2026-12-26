##### ​I5.5.22
AMEVTYPER0<n>, Activity Monitors Event Type Registers 0, n
= 0 - 3

##### I5.5.22 AMEVTYPER0\<n\>, Activity Monitors Event Type Registers 0, n = 0 - 3

The AMEVTYPER0\<n\> characteristics are:

Purpose  
Provides information on the events that an architected activity monitor event counter <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n">AMEVCNTR0&lt;n&gt;</a> counts.

<!-- -->

Configuration  
External register AMEVTYPER0\<n\> bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-13-AMEVTYPER0-n--EL0--Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch64_amevtyper0n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-13-AMEVTYPER0-n--EL0--Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch64_amevtyper0n_el0">AMEVTYPER0&lt;n&gt;_EL0[31:0]</a> when FEAT_AMU_EXT32 is implemented.

External register AMEVTYPER0\<n\> bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-13-AMEVTYPER0-n--EL0--Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch64_amevtyper0n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-13-AMEVTYPER0-n--EL0--Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch64_amevtyper0n_el0">AMEVTYPER0&lt;n&gt;_EL0[63:0]</a> when FEAT_AMU_EXT64 is implemented.

External register AMEVTYPER0\<n\> bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-10-AMEVTYPER0-n---Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch32_amevtyper0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-10-AMEVTYPER0-n---Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch32_amevtyper0n">AMEVTYPER0&lt;n&gt;[31:0]</a>.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMEVTYPER0\<n\> is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMEVTYPER0\<n\> are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMEVTYPER0\<n\> is a:

- 64-bit register when FEAT_AMU_EXT64 is implemented.
- 32-bit register otherwise.

###### Field descriptions

<span id="fieldset_amu_amevtyper0_fieldset_0">When FEAT_AMU_EXT64 is implemented:</span>  
<div id="amu_amevtyper0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b367?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b367" />

</div>

<span id="field_amu_amevtyper0_fieldset_0_reserved">Bits \[63:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_amu_amevtyper0_fieldset_0_evtcount">evtCount, bits \[15:0\]</span>  
Event to count. The event number of the event that is counted by the architected activity monitor event counter <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n">AMEVCNTR0&lt;n&gt;</a>. The value of this field is architecturally mandated for each architected counter.

The following table shows the mapping between required event numbers and the corresponding counters:

| **evtCount** | **Meaning**                 | **Applies when** |
|--------------|-----------------------------|------------------|
| `0x0011`     | Processor frequency cycles. | When n == 0      |
| `0x4004`     | Constant frequency cycles.  | When n == 1      |
| `0x0008`     | Instructions retired.       | When n == 2      |
| `0x4005`     | Memory stall cycles.        | When n == 3      |

Access to this field is RO.

<!-- -->

<span id="fieldset_amu_amevtyper0_fieldset_1">Otherwise:</span>  
<div id="amu_amevtyper0_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e5d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e5d" />

</div>

<span id="field_amu_amevtyper0_fieldset_1_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_amu_amevtyper0_fieldset_1_evtcount">evtCount, bits \[15:0\]</span>  
Event to count. The event number of the event that is counted by the architected activity monitor event counter <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n">AMEVCNTR0&lt;n&gt;</a>. The value of this field is architecturally mandated for each architected counter.

The following table shows the mapping between required event numbers and the corresponding counters:

| **evtCount** | **Meaning**                 | **Applies when** |
|--------------|-----------------------------|------------------|
| `0x0011`     | Processor frequency cycles. | When n == 0      |
| `0x4004`     | Constant frequency cycles.  | When n == 1      |
| `0x0008`     | Instructions retired.       | When n == 2      |
| `0x4005`     | Memory stall cycles.        | When n == 3      |

Access to this field is RO.

###### Accessing AMEVTYPER0\<n\>

If \<n\> is greater than or equal to the number of architected activity monitor event counters, reads of AMEVTYPER0\<n\> are RAZ. Software must treat reserved accesses as <span class="small">RES0</span>. See <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-3-Access-requirements-for-reserved-and-unallocated-registers?lang=en#cegbcacc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-3-Access-requirements-for-reserved-and-unallocated-registers?lang=en#cegbcacc">Access requirements for reserved and unallocated registers</a>.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_amu_amcgcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_amu_amcgcr">AMCGCR</a>.CG0NC identifies the number of architected activity monitor event counters.

Accesses to this register use the following encodings:

**When FEAT_AMU_EXT64 is implemented**

Accessible at offset `0x400 + (8 * n)` from the AMU block, where n = 0-3

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.

**When FEAT_AMU_EXT32 is implemented**

Accessible at offset `0x400 + (4 * n)` from the AMU block, where n = 0-3

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.
