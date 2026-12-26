##### ​D24.12.14
MPAMCTL_EL3, MPAM Control Register (EL3)

##### D24.12.14 MPAMCTL_EL3, MPAM Control Register (EL3)

The MPAMCTL_EL3 characteristics are:

Purpose  
Controls the generation of MPAM information for memory requests when executing at EL3 and at lower ELs.

<!-- -->

Configuration  
AArch64 System register MPAMCTL_EL3 bit \[63\] is architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-13-MPAMCTL-EL2--MPAM-Control-Register--EL2-?lang=en#reg_aarch64_mpamctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-13-MPAMCTL-EL2--MPAM-Control-Register--EL2-?lang=en#reg_aarch64_mpamctl_el2">MPAMCTL_EL2[63]</a> when EL3 is implemented and EL2 is implemented.

AArch64 System register MPAMCTL_EL3 bit \[63\] is architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-12-MPAMCTL-EL1--MPAM-Control-Register--EL1-?lang=en#reg_aarch64_mpamctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-12-MPAMCTL-EL1--MPAM-Control-Register--EL1-?lang=en#reg_aarch64_mpamctl_el1">MPAMCTL_EL1[63]</a> when EL3 is implemented and EL1 is implemented.

This register is present only when FEAT_MPAMv2 is implemented. Otherwise, direct accesses to MPAMCTL_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
MPAMCTL_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_mpamctl_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d24?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d24" />

</div>

<span id="field_aarch64_mpamctl_el3_fieldset_0_mpamen">MPAMEN, bit \[63\]</span>  
MPAM Enable. MPAM is enabled when MPAMEN == 1. When disabled, all PARTIDs and PMGs are output as their default value in the corresponding ID space.

| **MPAMEN** | **Meaning**                                                                                          |
|------------|------------------------------------------------------------------------------------------------------|
| `'0'`      | The default PARTID and default PMG are output in MPAM information when executing at any ELn.         |
| `'1'`      | MPAM information is output based on the MPAMn_ELx register for ELn according the MPAM configuration. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch64_mpamctl_el3_fieldset_0_ntraplower">nTRAPLOWER, bit \[62\]</span>  
Trap direct accesses to MPAM System registers that are not <span class="small">UNDEFINED</span> from all ELn lower than EL3.

| **nTRAPLOWER** | **Meaning**                                                               |
|----------------|---------------------------------------------------------------------------|
| `'0'`          | Force direct accesses of MPAM System registers to trap to EL3.            |
| `'1'`          | Do not force trapping of direct accesses of MPAM System registers to EL3. |

> #### Note
>
> This trap is higher priority than any of the traps controlled by MPAM \_EL2 registers.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch64_mpamctl_el3_fieldset_0_reserved">Bits \[61:53\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_mpamctl_el3_fieldset_0_en_alt_ipmg">EN_ALT_IPMG, bit \[52\]</span>  
<span id="field_aarch64_mpamctl_el3_fieldset_0_en_alt_ipmg_en_alt_ipmg">When MPAMIDR_EL1.HAS_INSTR_ALT_ID == `'1'`:</span>  
Enables use of the alternative PMG configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.altPMG for instruction fetch accesses originating at EL3.

| **EN_ALT_IPMG** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`           | The alternative PMG configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.altPMG is not used for generating MPAM information for instruction fetch accesses. |
| `'1'`           | The alternative PMG configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.altPMG is used for generating MPAM information for instruction fetch accesses.     |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpamctl_el3_fieldset_0_en_alt_ipmg_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_mpamctl_el3_fieldset_0_en_alt_ipartid">EN_ALT_IPARTID, bit \[51\]</span>  
<span id="field_aarch64_mpamctl_el3_fieldset_0_en_alt_ipartid_en_alt_ipartid">When MPAMIDR_EL1.HAS_INSTR_ALT_ID == `'1'`:</span>  
Enables use of the alternative PARTID configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.altPARTID for instruction fetch accesses originating at EL3.

| **EN_ALT_IPARTID** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`              | The alternative PARTID configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.altPARTID is not used for generating MPAM information for instruction fetch accesses. |
| `'1'`              | The alternative PARTID configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.altPARTID is used for generating MPAM information for instruction fetch accesses.     |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpamctl_el3_fieldset_0_en_alt_ipartid_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_MPAMCTL_EL3_fieldset_0_Reserved">Bits \[50:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing MPAMCTL_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MPAMCTL_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0101'` | `'010'` |

    if !IsFeatureImplemented(FEAT_MPAMv2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMPAMCTL_EL3();
    end;

###### `MSR MPAMCTL_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0101'` | `'010'` |

    if !IsFeatureImplemented(FEAT_MPAMv2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteMPAMCTL_EL3(X{64}(t));
    end;
