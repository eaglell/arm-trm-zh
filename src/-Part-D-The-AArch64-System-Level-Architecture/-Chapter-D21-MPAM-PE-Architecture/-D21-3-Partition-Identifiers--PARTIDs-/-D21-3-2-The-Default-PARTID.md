##### ​D21.3.2
The Default PARTID

##### D21.3.2 The Default PARTID

<div class="documents-inline-definition-list">

R <sub>QKQCF</sub>  
<div id="qkqcf">

The *Default PARTID* number, in each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces">PARTID space</a>, is 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CQXMC</sub>  
<div id="cqxmc">

In the following scenario, the MPAM PE attempts to map the *Default virtual PARTID*:

- When no valid mapping exists for a PARTID that is *treated as virtual*.

  See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-1-PARTID-virtualization-for-MPAMv1?lang=en#mpam_partid_virtualization" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-1-PARTID-virtualization-for-MPAMv1?lang=en#mpam_partid_virtualization">PARTID virtualization</a>.

In each of the following scenarios, the MPAM PE Requester sends the *Default physical PARTID* as part of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles">MPAM information bundle</a>:

- When the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-6-The-MPAM-enable-control?lang=en#mpam_mpam_enabled_control" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-6-The-MPAM-enable-control?lang=en#mpam_mpam_enabled_control">MPAM enable control</a> is 0, meaning MPAM is disabled.

- When either <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_mpamv0p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_mpamv0p1">FEAT_MPAMv0p1</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_mpamv1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_mpamv1p1">FEAT_MPAMv1p1</a> is implemented, the request is from Secure state, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.SDEFLT is implemented and is set to 1. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-5-Effect-of-the-MPAM3-EL3--SDEFLT--FORCE-NS--controls-on-PE-Secure-state-execution?lang=en#mpam_effect_mpam_el3_sdeflt_force_ns_on_pe_secure_state_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-5-Effect-of-the-MPAM3-EL3--SDEFLT--FORCE-NS--controls-on-PE-Secure-state-execution?lang=en#mpam_effect_mpam_el3_sdeflt_force_ns_on_pe_secure_state_execution">Effect of the MPAM3_EL3.{SDEFLT, FORCE_NS} controls on MPAM PE Secure state execution</a>.

- When a PARTID is an *out-of-range virtual PARTID* and the choice of <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior is to replace it with the Default physical PARTID. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-9-MPAM-errors/-D21-9-1-Behavior-when-a-PARTID-is-out-of-range?lang=en#mpam_behavior_when_a_partid_is_out_of_range" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-9-MPAM-errors/-D21-9-1-Behavior-when-a-PARTID-is-out-of-range?lang=en#mpam_behavior_when_a_partid_is_out_of_range">Behavior when a PARTID is out-of-range</a>.

- When no valid mapping exists for the Default virtual PARTID. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-9-MPAM-errors/-D21-9-2-Behavior-when-a-valid-mapping-does-not-exist-for-a-PARTID-that-is-treated-as-virtual-in-MPAMv1?lang=en#mpam_behavior_when_a_valid_mapping_does_not_exist_for_a_partid_that_is_treated_as_virtual" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-9-MPAM-errors/-D21-9-2-Behavior-when-a-valid-mapping-does-not-exist-for-a-PARTID-that-is-treated-as-virtual-in-MPAMv1?lang=en#mpam_behavior_when_a_valid_mapping_does_not_exist_for_a_partid_that_is_treated_as_virtual">Behavior when a valid mapping does not exist for a PARTID that is treated as virtual</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XCZMJ</sub>  
<div id="xczmj">

The MPAM architecture permits SoC designers to make non-MPAM Requesters label every request to the memory system with the Default physical PARTID.

</div>

</div>
