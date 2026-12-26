##### ​D21.2.5 Encoding PARTID spaces onto PARTID
space signals, for MPAMv1

##### D21.2.5 Encoding PARTID spaces onto PARTID space signals, for MPAMv1

<div class="documents-inline-definition-list">

I <sub>RBXGV</sub>  
<div id="rbxgv">

The rules in this section apply when MPAMv1 is implemented.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VKVCD</sub>  
<div id="vkvcd">

The physical <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces">PARTID space</a> that an MPAMv1 PE Requester sends as part of an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles">MPAM information bundle</a> is sent by encoding it onto:

- An **MPAM_NS** signal if the MPAM PE does not implement <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a>.

- An **MPAM_SP** signal if the MPAM PE implements <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a>.

| PARTID space the MPAMv1 PE Requester is sending | Encoding on MPAM_NS signal |
|-------------------------------------------------|----------------------------|
| Secure physical PARTID space                    | `0b0`                      |
| Non-secure physical PARTID space                | `0b1`                      |

Table D21-11 Encoding of the physical PARTID space sent if the MPAMv1 PE does not implement FEAT_RME

| PARTID space the MPAMv1 PE Requester is sending | Encoding on MPAM_SP signal |
|-------------------------------------------------|----------------------------|
| Secure physical PARTID space                    | `0b00`                     |
| Non-secure physical PARTID space                | `0b01`                     |
| Root physical PARTID space                      | `0b10`                     |
| Realm physical PARTID space                     | `0b11`                     |

Table D21-12 Encoding of the physical PARTID space sent if the MPAMv1 PE implements FEAT_RME

In MPAMv1 PEs without Secure state, **MPAM_NS** encoding `0b0` or **MPAM_SP** encoding `0b00` is reserved.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MRBXT</sub>  
<div id="mrbxt">

SoCs can be constructed comprising Requester components that all support MPAM_NS, that all support MPAM_SP, or some that support MPAM_NS and some that support MPAM_SP.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TWGKV</sub>  
<div id="twgkv">

In MPAMv0p1, if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.FORCE_NS is implemented as:

- RAO/WI, Secure PARTIDs are not implemented, and the MPAMv1 PE Requester always sends MPAM_NS as 1 for both the Secure physical PARTID space and Non-secure physical PARTID space.

- RW, then setting <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.FORCE_NS to 1 causes the MPAMv1 PE Requester to always send MPAM_NS as 1 for both the Secure physical PARTID space and Non-secure physical PARTID space.

See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-5-Effect-of-the-MPAM3-EL3--SDEFLT--FORCE-NS--controls-on-PE-Secure-state-execution?lang=en#mpam_effect_mpam_el3_sdeflt_force_ns_on_pe_secure_state_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-5-Effect-of-the-MPAM3-EL3--SDEFLT--FORCE-NS--controls-on-PE-Secure-state-execution?lang=en#mpam_effect_mpam_el3_sdeflt_force_ns_on_pe_secure_state_execution">Effect of the MPAM3_EL3.{SDEFLT, FORCE_NS} controls on MPAMv1 PE Secure state execution</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NZPRL</sub>  
<div id="nzprl">

See also:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces">PARTID spaces</a>, for detail on how an MPAMv1 PE Requester determines which physical PARTID space to send.

</div>

</div>
