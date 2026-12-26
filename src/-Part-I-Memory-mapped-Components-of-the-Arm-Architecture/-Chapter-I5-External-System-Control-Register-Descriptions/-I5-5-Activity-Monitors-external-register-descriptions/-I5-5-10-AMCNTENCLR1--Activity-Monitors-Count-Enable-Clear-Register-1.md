##### ​I5.5.10
AMCNTENCLR1, Activity Monitors Count Enable Clear Register
1

##### I5.5.10 AMCNTENCLR1, Activity Monitors Count Enable Clear Register 1

The AMCNTENCLR1 characteristics are:

Purpose  
Disable control bits for the auxiliary activity monitors event counters, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n">AMEVCNTR1&lt;n&gt;</a>.

<!-- -->

Configuration  
External register AMCNTENCLR1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-5-AMCNTENCLR1-EL0--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch64_amcntenclr1_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-5-AMCNTENCLR1-EL0--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch64_amcntenclr1_el0">AMCNTENCLR1_EL0[31:0]</a>.

External register AMCNTENCLR1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-7-AMCNTENSET1-EL0--Activity-Monitors-Count-Enable-Set-Register-1?lang=en#reg_aarch64_amcntenset1_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-7-AMCNTENSET1-EL0--Activity-Monitors-Count-Enable-Set-Register-1?lang=en#reg_aarch64_amcntenset1_el0">AMCNTENSET1_EL0[31:0]</a>.

External register AMCNTENCLR1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-4-AMCNTENCLR1--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch32_amcntenclr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-4-AMCNTENCLR1--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch32_amcntenclr1">AMCNTENCLR1[31:0]</a>.

External register AMCNTENCLR1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-6-AMCNTENSET1--Activity-Monitors-Count-Enable-Set-Register-1?lang=en#reg_aarch32_amcntenset1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-6-AMCNTENSET1--Activity-Monitors-Count-Enable-Set-Register-1?lang=en#reg_aarch32_amcntenset1">AMCNTENSET1[31:0]</a>.

External register AMCNTENCLR1 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-13-AMCNTENSET1--Activity-Monitors-Count-Enable-Set-Register-1?lang=en#reg_amu_amcntenset1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-13-AMCNTENSET1--Activity-Monitors-Count-Enable-Set-Register-1?lang=en#reg_amu_amcntenset1">AMCNTENSET1[31:0]</a>.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMCNTENCLR1 is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMCNTENCLR1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMCNTENCLR1 is a 32-bit register.

###### Field descriptions

<div id="amu_amcntenclr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a157?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a157" />

</div>

<span id="field_amu_amcntenclr1_fieldset_0_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_amu_amcntenclr1_fieldset_0_pn">P\<n\>, bit \[n\], for n = 15 to 0</span>  
Activity monitor event counter disable bit for <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n">AMEVCNTR1&lt;n&gt;</a>.

Possible values of each bit are:

| **P\<n\>** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | When read, means that <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n">AMEVCNTR1&lt;n&gt;</a> is disabled. |
| `'1'`      | When read, means that <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-21-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_amu_amevcntr1n">AMEVCNTR1&lt;n&gt;</a> is enabled.  |

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x00000000`.

Accessing this field has the following behavior:

- When n \>= UInt(AMU.AMCGCR.CG1NC), access to this field is RAZ/WI.
- When auxiliary activity monitor event counter \<n\> is not implemented, access to this field is RAZ/WI.

###### Accessing AMCNTENCLR1

If there are no auxiliary monitor event counters implemented, reads of AMCNTENCLR1 are RAZ. Software must treat reserved accesses as <span class="small">RES0</span>. See <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-3-Access-requirements-for-reserved-and-unallocated-registers?lang=en#cegbcacc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-3-Access-requirements-for-reserved-and-unallocated-registers?lang=en#cegbcacc">Access requirements for reserved and unallocated registers</a>.

> #### Note
>
> There are no implemented auxiliary activity monitor event counters when <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_amu_amcfgr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_amu_amcfgr">AMCFGR</a>.NCG == `'0000'`.

Accesses to this register use the following encodings:

**When FEAT_AMU_EXT32 is implemented**

Accessible at offset `0xC24` from the AMU block

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.
