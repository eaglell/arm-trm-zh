##### ​I5.5.8
AMCNTENCLR, Activity Monitors Count Enable Clear
Register

##### I5.5.8 AMCNTENCLR, Activity Monitors Count Enable Clear Register

The AMCNTENCLR characteristics are:

Purpose  
Disable control bits for the architected and auxiliary activity monitors event counters, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n">AMEVCNTR0&lt;n&gt;</a> and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n">AMEVCNTR1&lt;n&gt;</a>.

<!-- -->

Configuration  
External register AMCNTENCLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-4-AMCNTENCLR0-EL0--Activity-Monitors-Count-Enable-Clear-Register-0?lang=en#reg_aarch64_amcntenclr0_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-4-AMCNTENCLR0-EL0--Activity-Monitors-Count-Enable-Clear-Register-0?lang=en#reg_aarch64_amcntenclr0_el0">AMCNTENCLR0_EL0[31:0]</a>.

External register AMCNTENCLR bits \[63:32\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-5-AMCNTENCLR1-EL0--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch64_amcntenclr1_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-5-AMCNTENCLR1-EL0--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch64_amcntenclr1_el0">AMCNTENCLR1_EL0[31:0]</a>.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMCNTENCLR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT64 is implemented. Otherwise, direct accesses to AMCNTENCLR are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMCNTENCLR is a 64-bit register.

###### Field descriptions

<div id="amu_amcntenclr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b093?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b093" />

</div>

<span id="field_amu_amcntenclr_fieldset_0_reserved">Bits \[63:48\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_amu_amcntenclr_fieldset_0_p1n">P1\<n\>, bit \[n+32\], for n = 15 to 0</span>  
Activity monitor event counter disable bit for <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n">AMEVCNTR1&lt;n&gt;</a>.

Possible values of each bit are:

| **P1\<n\>** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`       | When read, means that <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n">AMEVCNTR1&lt;n&gt;</a> is disabled. |
| `'1'`       | When read, means that <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n">AMEVCNTR1&lt;n&gt;</a> is enabled.  |

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x00000000`.

When n \>= UInt(AMU.AMCGCR.CG1NC), access to this field is RAZ/WI.

<!-- -->

<span id="field_AMU_AMCNTENCLR_fieldset_0_Reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[15:4\]  
Reserved, RAZ/WI.

This field is reserved for additional architected activity monitor event counters, which Arm might define in a future version of the Activity Monitors architecture.

<!-- -->

<span id="field_amu_amcntenclr_fieldset_0_p0n">P0\<n\>, bit \[n\], for n = 3 to 0</span>  
Activity monitor event counter disable bit for <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n">AMEVCNTR0&lt;n&gt;</a>.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_amu_amcgcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_amu_amcgcr">AMCGCR</a>.CG0NC identifies the number of architected activity monitor event counters. In an implementation that includes FEAT_AMUv1, the number of architected activity monitor event counters is 4.

Possible values of each bit are:

| **P0\<n\>** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`       | When read, means that <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n">AMEVCNTR0&lt;n&gt;</a> is disabled. |
| `'1'`       | When read, means that <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n">AMEVCNTR0&lt;n&gt;</a> is enabled.  |

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x00000000`.

When n \>= 4, access to this field is RAZ/WI.

###### Accessing AMCNTENCLR

If there are no auxiliary monitor event counters implemented, reads of AMCNTENCLR\[63:32\] are RAZ. Software must treat reserved accesses as <span class="small">RES0</span>. See <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-3-Access-requirements-for-reserved-and-unallocated-registers?lang=en#cegbcacc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-3-Access-requirements-for-reserved-and-unallocated-registers?lang=en#cegbcacc">Access requirements for reserved and unallocated registers</a>.

> #### Note
>
> There are no implemented auxiliary activity monitor event counters when <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_amu_amcfgr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_amu_amcfgr">AMCFGR</a>.NCG == `'0000'`.

Accesses to this register use the following encodings:

Accessible at offset `0xC20` from the AMU block

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.
