##### ​I5.5.14 AMCR,
Activity Monitors Control Register

##### I5.5.14 AMCR, Activity Monitors Control Register

The AMCR characteristics are:

Purpose  
Global control register for the activity monitors implementation. AMCR is applicable to both the architected and the auxiliary counter groups.

<!-- -->

Configuration  
External register AMCR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-8-AMCR-EL0--Activity-Monitors-Control-Register?lang=en#reg_aarch64_amcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-8-AMCR-EL0--Activity-Monitors-Control-Register?lang=en#reg_aarch64_amcr_el0">AMCR_EL0[31:0]</a> when FEAT_AMU_EXT32 is implemented.

External register AMCR bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-8-AMCR-EL0--Activity-Monitors-Control-Register?lang=en#reg_aarch64_amcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-8-AMCR-EL0--Activity-Monitors-Control-Register?lang=en#reg_aarch64_amcr_el0">AMCR_EL0[63:0]</a> when FEAT_AMU_EXT64 is implemented.

External register AMCR bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-7-AMCR--Activity-Monitors-Control-Register?lang=en#reg_aarch32_amcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-7-AMCR--Activity-Monitors-Control-Register?lang=en#reg_aarch32_amcr">AMCR[31:0]</a>.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMCR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMCR are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMCR is a:

- 64-bit register when FEAT_AMU_EXT64 is implemented.
- 32-bit register otherwise.

###### Field descriptions

<span id="fieldset_amu_amcr_fieldset_0">When FEAT_AMU_EXT64 is implemented:</span>  
<div id="amu_amcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0ba?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0ba" />

</div>

<span id="field_amu_amcr_fieldset_0_reserved">Bits \[63:18\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_amu_amcr_fieldset_0_cg1rz">CG1RZ, bit \[17\]</span>  
<span id="field_amu_amcr_fieldset_0_cg1rz_cg1rz">When FEAT_AMUv1p1 is implemented:</span>  
Counter Group 1 Read Zero.

| **CG1RZ** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | System register reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n">AMEVCNTR1&lt;n&gt;</a> return the event count at all implemented and enabled Exception levels.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `'1'`     | If the current Exception level is the highest implemented Exception level, System register reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n">AMEVCNTR1&lt;n&gt;</a> return the event count. Otherwise, reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n">AMEVCNTR1&lt;n&gt;</a> return a zero value. |

> #### Note
>
> Reads from the memory-mapped view of AMEVCNTR1\<n\> are unaffected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_amu_amcr_fieldset_0_cg1rz_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AMU_AMCR_fieldset_0_Reserved">Bits \[16:11\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_amu_amcr_fieldset_0_hdbg">HDBG, bit \[10\]</span>  
This bit controls whether activity monitor counting is halted when the PE is halted in Debug state.

| **HDBG** | **Meaning**                                                                  |
|----------|------------------------------------------------------------------------------|
| `'0'`    | Activity monitors do not halt counting when the PE is halted in Debug state. |
| `'1'`    | Activity monitors halt counting when the PE is halted in Debug state.        |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[9:0\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_amu_amcr_fieldset_1">Otherwise:</span>  
<div id="amu_amcr_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d76?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d76" />

</div>

<span id="field_amu_amcr_fieldset_1_reserved">Bits \[31:18\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_amu_amcr_fieldset_1_cg1rz">CG1RZ, bit \[17\]</span>  
<span id="field_amu_amcr_fieldset_1_cg1rz_cg1rz">When FEAT_AMUv1p1 is implemented:</span>  
Counter Group 1 Read Zero.

| **CG1RZ** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | System register reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n">AMEVCNTR1&lt;n&gt;</a> return the event count at all implemented and enabled Exception levels.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `'1'`     | If the current Exception level is the highest implemented Exception level, System register reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n">AMEVCNTR1&lt;n&gt;</a> return the event count. Otherwise, reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n">AMEVCNTR1&lt;n&gt;</a> return a zero value. |

> #### Note
>
> Reads from the memory-mapped view of AMEVCNTR1\<n\> are unaffected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_amu_amcr_fieldset_1_cg1rz_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AMU_AMCR_fieldset_1_Reserved">Bits \[16:11\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_amu_amcr_fieldset_1_hdbg">HDBG, bit \[10\]</span>  
This bit controls whether activity monitor counting is halted when the PE is halted in Debug state.

| **HDBG** | **Meaning**                                                                  |
|----------|------------------------------------------------------------------------------|
| `'0'`    | Activity monitors do not halt counting when the PE is halted in Debug state. |
| `'1'`    | Activity monitors halt counting when the PE is halted in Debug state.        |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[9:0\]  
Reserved, <span class="small">RES0</span>.

###### Accessing AMCR

Accesses to this register use the following encodings:

**When FEAT_AMU_EXT32 is implemented**

Accessible at offset `0xE04` from the AMU block

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.

**When FEAT_AMU_EXT64 is implemented**

Accessible at offset `0xE10` from the AMU block

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.
