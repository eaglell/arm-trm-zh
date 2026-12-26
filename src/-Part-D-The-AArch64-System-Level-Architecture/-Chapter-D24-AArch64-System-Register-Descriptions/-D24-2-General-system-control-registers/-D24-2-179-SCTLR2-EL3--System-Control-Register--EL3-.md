##### ​D24.2.179
SCTLR2_EL3, System Control Register (EL3)

##### D24.2.179 SCTLR2_EL3, System Control Register (EL3)

The SCTLR2_EL3 characteristics are:

Purpose  
Provides top-level control of the system, including its memory system, at EL3.

<!-- -->

Configuration  
This register is present only when FEAT_SCTLR2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SCTLR2_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SCTLR2_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_sctlr2_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f44?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f44" />

</div>

<span id="field_aarch64_sctlr2_el3_fieldset_0_reserved">Bits \[63:25\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr2_el3_fieldset_0_btd">BTD, bit \[24\]</span>  
<span id="field_aarch64_sctlr2_el3_fieldset_0_btd_btd">When FEAT_PAuth_EnhCtl is implemented:</span>  
Controls the implicit BTI behavior of the following instructions at EL3:

- `PACIASP` and `PACIBSP`

| **BTD** | **Meaning**                                                             |
|---------|-------------------------------------------------------------------------|
| `'0'`   | The implicit BTI behavior of the instructions is unaffected.            |
| `'1'`   | When the instructions are executed, they have no implicit BTI behavior. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<span id="field_aarch64_sctlr2_el3_fieldset_0_btd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_SCTLR2_EL3_fieldset_0_Reserved">Bits \[23:12\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr2_el3_fieldset_0_cptm">CPTM, bit \[11\]</span>  
<span id="field_aarch64_sctlr2_el3_fieldset_0_cptm_cptm">When FEAT_CPA2 is implemented:</span>  
This field controls Checked Pointer Arithmetic for Multiplication at EL3.

| **CPTM** | **Meaning**                                           |
|----------|-------------------------------------------------------|
| `'0'`    | Pointer Arithmetic for Multiplication is not checked. |
| `'1'`    | Pointer Arithmetic for Multiplication is checked.     |

If the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-179-SCTLR2-EL3--System-Control-Register--EL3-?lang=en#reg_aarch64_sctlr2_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-179-SCTLR2-EL3--System-Control-Register--EL3-?lang=en#reg_aarch64_sctlr2_el3">SCTLR2_EL3</a>.CPTA is 0, then the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<span id="field_aarch64_sctlr2_el3_fieldset_0_cptm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[10\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr2_el3_fieldset_0_cpta">CPTA, bit \[9\]</span>  
<span id="field_aarch64_sctlr2_el3_fieldset_0_cpta_cpta">When FEAT_CPA2 is implemented:</span>  
This field controls Checked Pointer Arithmetic for Addition at EL3.

| **CPTA** | **Meaning**                                     |
|----------|-------------------------------------------------|
| `'0'`    | Pointer Arithmetic for Addition is not checked. |
| `'1'`    | Pointer Arithmetic for Addition is checked.     |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<span id="field_aarch64_sctlr2_el3_fieldset_0_cpta_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr2_el3_fieldset_0_enpacm">EnPACM, bit \[7\]</span>  
<span id="field_aarch64_sctlr2_el3_fieldset_0_enpacm_enpacm">When FEAT_PAuth_LR is implemented:</span>  
PACM Enable at EL3. Controls the effect of a PACM instruction at EL3.

| **EnPACM** | **Meaning**                                                  |
|------------|--------------------------------------------------------------|
| `'0'`      | The effects of PACM are disabled at EL3.                     |
| `'1'`      | A PACM instruction at EL3 causes PSTATE.PACM to be set to 1. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<span id="field_aarch64_sctlr2_el3_fieldset_0_enpacm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[6:5\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr2_el3_fieldset_0_enanerr">EnANERR, bit \[4\]</span>  
<span id="field_aarch64_sctlr2_el3_fieldset_0_enanerr_enanerr">When FEAT_ANERR is implemented:</span>  
Enable Asynchronous Normal Read Error.

| **EnANERR** | **Meaning**                                                                                                                             |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`       | External aborts on Normal memory reads generate synchronous Data Abort exceptions in the EL3 translation regime.                        |
| `'1'`       | External aborts on Normal memory reads generate synchronous Data Abort or asynchronous SError exceptions in the EL3 translation regime. |

<span class="small">IMPLEMENTATION SPECIFIC</span> exceptions to applications of this field are described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdsec_taking_error_exceptions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdsec_taking_error_exceptions">‘Taking error exceptions’</a>.

Setting this field to 0 does not guarantee that the PE is able to take a synchronous Data Abort exception for an External abort on a Normal memory read in every case. There might be <span class="small">IMPLEMENTATION SPECIFIC</span> circumstances when an error on a load cannot be taken synchronously. These circumstances should be rare enough that treating such occurrences as fatal does not cause a significant increase in failure rate.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> is implemented, SCTLR2_EL3.EnANERR is 0, and the access generating the External abort is due to any Active element of an SVE Non-fault vector load instruction or an Active element that is not the First active element of an SVE First-fault vector load instruction, then no exception is generated and the External abort is reported in the FFR.

Setting this field to 0 might have a performance impact for Normal memory reads.

This field is ignored by the PE and treated as one when all of the following are true:

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_aderr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_aderr">FEAT_ADERR</a> is implemented.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-92-ID-AA64MMFR3-EL1--AArch64-Memory-Model-Feature-Register-3?lang=en#reg_aarch64_id_aa64mmfr3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-92-ID-AA64MMFR3-EL1--AArch64-Memory-Model-Feature-Register-3?lang=en#reg_aarch64_id_aa64mmfr3_el1">ID_AA64MMFR3_EL1</a>.ANERR reads as `'0010'`.
- SCTLR2_EL3.EnADERR is 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<span id="field_aarch64_sctlr2_el3_fieldset_0_enanerr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr2_el3_fieldset_0_enaderr">EnADERR, bit \[3\]</span>  
<span id="field_aarch64_sctlr2_el3_fieldset_0_enaderr_enaderr">When FEAT_ADERR is implemented:</span>  
Enable Asynchronous Device Read Error.

| **EnADERR** | **Meaning**                                                                                                                             |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`       | External aborts on Device memory reads generate synchronous Data Abort exceptions in the EL3 translation regime.                        |
| `'1'`       | External aborts on Device memory reads generate synchronous Data Abort or asynchronous SError exceptions in the EL3 translation regime. |

<span class="small">IMPLEMENTATION SPECIFIC</span> exceptions to applications of this field are described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdsec_taking_error_exceptions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdsec_taking_error_exceptions">‘Taking error exceptions’</a>.

Setting this field to 0 does not guarantee that the PE is able to take a synchronous Data Abort exception for an External abort on a Device memory read in every case. There might be <span class="small">IMPLEMENTATION SPECIFIC</span> circumstances when an error on a load cannot be taken synchronously. These circumstances should be rare enough that treating such occurrences as fatal does not cause a significant increase in failure rate.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> is implemented, SCTLR2_EL3.EnADERR is 0, and the access generating the External abort is due to any Active element of an SVE Non-fault vector load instruction or an Active element that is not the First active element of an SVE First-fault vector load instruction, then no exception is generated and the External abort is reported in the FFR.

Setting this field to 0 might have a performance impact for Device memory reads.

This field is ignored by the PE and treated as one when all of the following are true:

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_anerr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_anerr">FEAT_ANERR</a> is implemented.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-92-ID-AA64MMFR3-EL1--AArch64-Memory-Model-Feature-Register-3?lang=en#reg_aarch64_id_aa64mmfr3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-92-ID-AA64MMFR3-EL1--AArch64-Memory-Model-Feature-Register-3?lang=en#reg_aarch64_id_aa64mmfr3_el1">ID_AA64MMFR3_EL1</a>.ADERR reads as `'0010'`.
- SCTLR2_EL3.EnANERR is 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<span id="field_aarch64_sctlr2_el3_fieldset_0_enaderr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[2\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr2_el3_fieldset_0_emec">EMEC, bit \[1\]</span>  
<span id="field_aarch64_sctlr2_el3_fieldset_0_emec_emec">When FEAT_MEC is implemented:</span>  
Enables MEC. When enabled, memory accesses to the Realm physical address space are associated with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-136-MECID-RL-A-EL3--Realm-PA-space-Alternate-MECID-for-EL3-stage-1-translation-regime?lang=en#reg_aarch64_mecid_rl_a_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-136-MECID-RL-A-EL3--Realm-PA-space-Alternate-MECID-for-EL3-stage-1-translation-regime?lang=en#reg_aarch64_mecid_rl_a_el3">MECID_RL_A_EL3</a>.

| **EMEC** | **Meaning**                                              |
|----------|----------------------------------------------------------|
| `'0'`    | MEC is not enabled for the Realm physical address space. |
| `'1'`    | MEC is enabled for the Realm physical address space.     |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<span id="field_aarch64_sctlr2_el3_fieldset_0_emec_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[0\]  
Reserved, <span class="small">RES0</span>.

###### Accessing SCTLR2_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SCTLR2_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0000'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_SCTLR2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSCTLR2_EL3();
    end;

###### `MSR SCTLR2_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0000'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_SCTLR2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().SCTLR2_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteSCTLR2_EL3(X{64}(t));
        end;
    end;
