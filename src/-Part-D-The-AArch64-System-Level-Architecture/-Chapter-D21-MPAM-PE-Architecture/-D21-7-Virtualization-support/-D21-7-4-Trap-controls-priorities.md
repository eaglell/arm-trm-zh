##### ​D21.7.4 Trap controls priorities

##### D21.7.4 Trap controls priorities

<div class="documents-inline-definition-list">

R <sub>CFZGR</sub>  
<div id="cfzgr">

The following traps have priority over all traps controlled by MPAM registers with names ending in \_EL2:

- When MPAMv1 is implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.TRAPLOWER and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3">MPAMBW3_EL3</a>.nTRAPLOWER.

- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mpamv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mpamv2">FEAT_MPAMv2</a> is implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-8-MPAMBW3-EL3--MPAM-PE-side-Maximum-Bandwidth-Control-Register--EL3-?lang=en#reg_aarch64_mpambw3_el3">MPAMBW3_EL3</a>.nTRAPLOWER, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-14-MPAMCTL-EL3--MPAM-Control-Register--EL3-?lang=en#reg_aarch64_mpamctl_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-14-MPAMCTL-EL3--MPAM-Control-Register--EL3-?lang=en#reg_aarch64_mpamctl_el3">MPAMCTL_EL3</a>.nTRAPLOWER.

</div>

</div>
