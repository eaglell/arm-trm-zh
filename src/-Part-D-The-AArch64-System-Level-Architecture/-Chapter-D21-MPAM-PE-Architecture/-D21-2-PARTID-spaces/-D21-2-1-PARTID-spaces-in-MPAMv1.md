##### ​D21.2.1
PARTID spaces in MPAMv1

##### D21.2.1 PARTID spaces in MPAMv1

<div class="documents-inline-definition-list">

R <sub>FMXKY</sub>  
<div id="fmxky">

The following physical PARTID spaces are supported in MPAMv1:

- Non-secure PARTID space.

- If Secure state is implemented, Secure PARTID space.

- If RME is implemented, both of:

  - Realm PARTID space.

  - Root PARTID space.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DTHSD</sub>  
<div id="dthsd">

In an MPAMv1 PE, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1">MPAMIDR_EL1</a>.SP4 reports whether the MPAMv1 PE supports two or four PARTID spaces.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DJRPQ</sub>  
<div id="djrpq">

In an MPAMv1 PE without <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a>, the physical PARTID space sent as part of an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles">MPAM information bundle</a> depends on the Security state and Exception level of the execution producing the request. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_mpamv0p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_mpamv0p1">FEAT_MPAMv0p1</a> is implemented, the physical PARTID space also depends on the state of the *Force Non-secure PARTID space* control, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.FORCE_NS:

| Security state   | PARTID space sent for a request produced by execution at: |                                  |                                  | In MPAM version v0p1, PARTID space sent when MPAM3_EL3.FORCE_NS is 1:                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|------------------|-----------------------------------------------------------|----------------------------------|----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                  | EL3                                                       | EL2                              | EL1 and EL0                      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Non-secure state | \-                                                        | Non-secure physical PARTID space | Non-secure physical PARTID space | No change to the behavior<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-1-PARTID-spaces-in-MPAMv1?lang=en#fn_tbl_mpam_partid_spaces_by_pe_without_feat_rme_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-1-PARTID-spaces-in-MPAMv1?lang=en#fn_tbl_mpam_partid_spaces_by_pe_without_feat_rme_a"><sup>a</sup></a> |
| Secure state     | Secure physical PARTID space                              | Secure physical PARTID space     | Secure physical PARTID space     | Non-secure physical PARTID space                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

Table D21-6 PARTID space sent by an MPAMv1 PE without FEAT_RME

<div>

<span id="fn_tbl_mpam_partid_spaces_by_pe_without_feat_rme_a">a.</span> The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.FORCE_NS control does not affect Non-secure state execution.

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NTMXM</sub>  
<div id="ntmxm">

In an MPAMv1 PE with <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a>, the physical PARTID space sent as part of an MPAM information bundle depends on the Security state and Exception level of the execution producing the request, and the state of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3">alternative PARTID space controls</a>, that select whether a *primary* or *alternative* PARTID space is sent:

| Security state   | If primary selected, the primary PARTID space sent for a request produced by execution at: |                                  |                                  | If alternative selected, the alternative sent:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|------------------|--------------------------------------------------------------------------------------------|----------------------------------|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                  | EL3                                                                                        | EL2                              | EL1 and EL0                      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Non-secure state | \-                                                                                         | Non-secure physical PARTID space | Non-secure physical PARTID space | No change to the behavior<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-1-PARTID-spaces-in-MPAMv1?lang=en#fn_tbl_mpam_partid_spaces_by_pe_with_feat_rme_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-1-PARTID-spaces-in-MPAMv1?lang=en#fn_tbl_mpam_partid_spaces_by_pe_with_feat_rme_a"><sup>a</sup></a>                             |
| Secure state     | \-                                                                                         | Secure physical PARTID space     | Secure physical PARTID space     | Non-secure physical PARTID space                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Realm state      | \-                                                                                         | Realm physical PARTID space      | Realm physical PARTID space      | Non-secure physical PARTID space                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Root state       | Root physical PARTID space                                                                 | \-                               | \-                               | Selectable Secure or Non-secure physical PARTID space<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-1-PARTID-spaces-in-MPAMv1?lang=en#fn_tbl_mpam_partid_spaces_by_pe_with_feat_rme_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-1-PARTID-spaces-in-MPAMv1?lang=en#fn_tbl_mpam_partid_spaces_by_pe_with_feat_rme_b"><sup>a</sup></a> |

Table D21-7 PARTID space sent by an MPAMv1 PE with FEAT_RME

<div>

<span id="fn_tbl_mpam_partid_spaces_by_pe_with_feat_rme_a">a.</span> The alternative PARTID space controls do not affect Non-secure state execution.

<span id="fn_tbl_mpam_partid_spaces_by_pe_with_feat_rme_b">b.</span> For detail of how Secure or Non-secure is selected, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3">In an MPAMv1 PE with FEAT_RME, selection of primary or alternative PARTID space</a>.

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FFRDD</sub>  
<div id="ffrdd">

The Secure physical PARTID space is not used in systems, or system components, that do not implement Secure state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VNRRQ</sub>  
<div id="vnrrq">

See also:

- For detail on how an MPAMv1 PE Requester sends a PARTID space, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-5-Encoding-PARTID-spaces-onto-PARTID-space-signals--for-MPAMv1?lang=en#mpam_encoding_partid_spaces_onto_partid_space_signals" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-5-Encoding-PARTID-spaces-onto-PARTID-space-signals--for-MPAMv1?lang=en#mpam_encoding_partid_spaces_onto_partid_space_signals">Encoding PARTID spaces onto PARTID space signals, for MPAMv1</a>.

- For detail on the alternate PARTID space controls, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3">In an MPAMv1 PE with FEAT_RME, selection of primary or alternative PARTID space</a>.

</div>

</div>
