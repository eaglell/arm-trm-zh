##### ​D21.1.8
FEAT_MPAM versions

##### D21.1.8 FEAT_MPAM versions

<div class="documents-inline-definition-list">

R <sub>YSNTG</sub>  
<div id="ysntg">

An MPAM PE implements either MPAMv1 or MPAMv2.

MPAMv1 includes versions v0p1, v1p0, and v1p1:

| Version | Major version reported by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-94-ID-AA64PFR0-EL1--AArch64-Processor-Feature-Register-0?lang=en#reg_aarch64_id_aa64pfr0_el1">ID_AA64PFR0_EL1</a>.MPAM | Minor version reported by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-95-ID-AA64PFR1-EL1--AArch64-Processor-Feature-Register-1?lang=en#reg_aarch64_id_aa64pfr1_el1">ID_AA64PFR1_EL1</a>.MPAM_frac |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| v0p1    | `0b0000`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | `0b0001`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| v1p0    | `0b0001`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | `0b0000`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| v1p1    | `0b0001`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | `0b0001`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

MPAMv2 is identified by:

| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-96-ID-AA64PFR2-EL1--AArch64-Processor-Feature-Register-2?lang=en#reg_aarch64_id_aa64pfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-96-ID-AA64PFR2-EL1--AArch64-Processor-Feature-Register-2?lang=en#reg_aarch64_id_aa64pfr2_el1">ID_AA64PFR2_EL1</a>.MPAM2 \| Support for FEAT_MPAMv2 \| |                           |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| `0b0000`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | MPAMv2 is not implemented |
| `0b0001`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | MPAMv2 is implemented     |

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TGCKZ</sub>  
<div id="tgckz">

v1p0 is the base version. v0p1 and v1p1 include features beyond the base version and are the same except that v0p1 implements the *Force Secure PARTIDs to Non-secure* feature. MPAMv2 includes additional features beyond MPAMv1, and does not implement MPAMv1 features related to PARTID space selection, as specified in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#tbl_mpam_pe_features" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#tbl_mpam_pe_features">MPAM PE features table</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KTQFR</sub>  
<div id="ktqfr">

The MPAM PE features by MPAM version are:

<div>

| MPAM PE feature                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1">MPAMIDR_EL1</a> ID field | v0p1       | v1p0       | v1p1       | MPAM for RME | MPAMv2     |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|------------|------------|--------------|------------|
| PARTID virtualization<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_a"><sup>a</sup></a>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | HAS_HCR                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Optional   | Optional   | Optional   | Optional     | Prohibited |
| Force Secure PARTID to Non-secure<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_b"><sup>b</sup></a>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | HAS_FORCE_NS                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Required   | Prohibited | Prohibited | Prohibited   | Prohibited |
| Secure Default PARTID<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_b"><sup>b</sup></a>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | HAS_SDEFLT                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Optional   | Prohibited | Optional   | Optional     | Prohibited |
| TIDR in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2">MPAM2_EL2</a>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | HAS_TIDR                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Required   | Prohibited | Required   | Required     | Prohibited |
| Four PARTID spaces                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | SP4                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Prohibited | Prohibited | Prohibited | Required     | Prohibited |
| Alternative PARTID spaces<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_c" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_c"><sup>c</sup></a>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | HAS_ALTSP                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Prohibited | Prohibited | Prohibited | Required     | Prohibited |
| <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_mpam_pe_bw_ctrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_mpam_pe_bw_ctrl">FEAT_MPAM_PE_BW_CTRL</a><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_d" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_d"><sup>d</sup></a> | HAS_BW_CTRL                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Optional   | Prohibited | Optional   | Optional     | Optional   |
| FEAT_MPAMv2_ALT_ID<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_e" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_e"><sup>e</sup></a>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | HAS_ALT_ID                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Prohibited | Prohibited | Prohibited | Prohibited   | Optional   |
| Alternative ID for instruction fetches<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_f" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_pe_features_f"><sup>f</sup></a>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | HAS_INSTR_ALT_ID                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Prohibited | Prohibited | Prohibited | Prohibited   | Optional   |

Table D21-4 MPAM PE features by MPAM version

<div>

<span id="fn_tbl_mpam_pe_features_a">a.</span> See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-1-PARTID-virtualization-for-MPAMv1?lang=en#mpam_partid_virtualization" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-1-PARTID-virtualization-for-MPAMv1?lang=en#mpam_partid_virtualization">PARTID virtualization</a>.

<span id="fn_tbl_mpam_pe_features_b">b.</span> See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-5-Effect-of-the-MPAM3-EL3--SDEFLT--FORCE-NS--controls-on-PE-Secure-state-execution?lang=en#mpam_effect_mpam_el3_sdeflt_force_ns_on_pe_secure_state_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-5-Effect-of-the-MPAM3-EL3--SDEFLT--FORCE-NS--controls-on-PE-Secure-state-execution?lang=en#mpam_effect_mpam_el3_sdeflt_force_ns_on_pe_secure_state_execution">Effect of the MPAM3_EL3.{SDEFLT, FORCE_NS} controls on PE Secure state execution</a>.

<span id="fn_tbl_mpam_pe_features_c">c.</span> See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3">In an MPAM PE with FEAT_RME, selection of primary or alternative PARTID space</a>.

<span id="fn_tbl_mpam_pe_features_d">d.</span> See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-8-PE-side-Maximum-bandwidth-limit-injection-control?lang=en#mpam_pe_injection_control" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-8-PE-side-Maximum-bandwidth-limit-injection-control?lang=en#mpam_pe_injection_control">MPAM PE-side Maximum bandwidth limit injection control</a>.

<span id="fn_tbl_mpam_pe_features_e">e.</span> See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-3-Alternative-PARTIDs--for-MPAMv2?lang=en#mpam_alternative_partids" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-3-Alternative-PARTIDs--for-MPAMv2?lang=en#mpam_alternative_partids">Alternative PARTIDs, for MPAMv2</a>

<span id="fn_tbl_mpam_pe_features_f">f.</span> See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-3-Alternative-PARTIDs--for-MPAMv2?lang=en#mpam_alternative_partids" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-3-Alternative-PARTIDs--for-MPAMv2?lang=en#mpam_alternative_partids">Alternative PARTIDs, for MPAMv2</a>

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MQDXN</sub>  
<div id="mqdxn">

The MPAM system features by MPAMv1 version are:

<div>

| MPAMv1 system feature                                                                                                                                                                                                                                                                                                                                                                                                                                              | v0p1       | v1p0       | v1p1       | MPAM for RME |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|------------|------------|--------------|
| MPAM_NS signal<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_sys_features_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_sys_features_a"><sup>a</sup></a> | Required   | Required   | Required   | Prohibited   |
| MPAM_SP signal<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_sys_features_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#fn_tbl_mpam_sys_features_a"><sup>a</sup></a> | Prohibited | Prohibited | Prohibited | Required     |

Table D21-5 MPAM system features by MPAMv1 version

<div>

<span id="fn_tbl_mpam_sys_features_a">a.</span> See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-5-Encoding-PARTID-spaces-onto-PARTID-space-signals--for-MPAMv1?lang=en#mpam_encoding_partid_spaces_onto_partid_space_signals" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-5-Encoding-PARTID-spaces-onto-PARTID-space-signals--for-MPAMv1?lang=en#mpam_encoding_partid_spaces_onto_partid_space_signals">Encoding PARTID spaces onto PARTID space signals</a>.

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VQQHN</sub>  
<div id="vqqhn">

MPAM for RME supports the Realm Management Extension (RME) in systems, MPAM PEs, and *MPAM Memory System Components* (MPAM MSCs).

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZDLYQ</sub>  
<div id="zdlyq">

MPAM for RME is required in a PE that implements both RME and MPAMv1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>THBNP</sub>  
<div id="thbnp">

MPAM for RME has different requirements for MPAMv1 or MPAMv2. For more information on the requirements for MPAMv2, see *Arm<sup>®</sup> Memory System Resource Partitioning and Monitoring (MPAM) System Component Specification* (ARM IHI 0099).

</div>

</div>

###### D21.1.8.1 Interoperation of SoC components implementing different MPAM versions

<div class="documents-inline-definition-list">

R <sub>FMKND</sub>  
<div id="fmknd">

If any PE implements MPAMv2, then all MPAM PEs in the system implement MPAMv2.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JVGNT</sub>  
<div id="jvgnt">

In a system where all MPAM PEs implement MPAMv1, there is no requirement that they implement the same MPAMv1 version. However, if they implement different MPAMv1 versions, then software issues might arise.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JCHFV</sub>  
<div id="jchfv">

There is no required relationship between the MPAMv1 version of an MPAM PE and the MPAMv1 version of an MPAM MSC accessed by that MPAM PE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FNHWY</sub>  
<div id="fnhwy">

MPAMv2 PEs do not generate an MPAM_SP or an MPAM_NS signal.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YBQTY</sub>  
<div id="ybqty">

If a system contains MPAMv2 PEs and MPAMv1 MSCs, MPAM PE memory accesses are presented to the MPAMv1 MSCs as though the PARTID Space is Non-secure.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LGNJW</sub>  
<div id="lgnjw">

If a system contains MPAMv1 PEs and MPAMv2 MSCs, the MPAMv2 MSCs ignore the MPAM_SP PARTID space and MPAM_NS bits in request metadata generated from the MPAMv1 PEs.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QCVZV</sub>  
<div id="qcvzv">

In a system with MPAMv1.x PEs and MPAMv2 MSCs, the MPAMv2 MSCs cannot distinguish Secure, Non-secure, Root, or Realm PARTID spaces. Arm recommends that Non-secure software owns the MPAM resource partitioning and monitoring configuration for those MSCs.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KGCTV</sub>  
<div id="kgctv">

For more information, see:

- *Arm<sup>®</sup> Memory System Resource Partitioning and Monitoring (MPAM) System Component Specification* (ARM IHI 0099).

</div>

</div>
