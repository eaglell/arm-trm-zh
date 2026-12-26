##### ​D21.3.3
Alternative PARTIDs, for MPAMv2

##### D21.3.3 Alternative PARTIDs, for MPAMv2

<div class="documents-inline-definition-list">

I <sub>MNCNW</sub>  
<div id="mncnw">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mpamv2_alt_id" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mpamv2_alt_id">FEAT_MPAMv2_ALT_ID</a> enables the configuration of alternative PARTIDs, *altPARTIDs*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YBZRT</sub>  
<div id="ybzrt">

An altPARTID can be configured using <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx">MPAMn_ELx</a>.altPARTID.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NMFYB</sub>  
<div id="nmfyb">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1">MPAMIDR_EL1</a>.HAS_INSTR_ALT_ID reports whether the PE supports altPARTIDs for instruction fetches.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BBMJH</sub>  
<div id="bbmjh">

The following fields enable the use of altPARTID values for instruction fetches:

- When the Effective value of HCR_EL2.{E2H, TGE} is not {1, 1}, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-12-MPAMCTL-EL1--MPAM-Control-Register--EL1-?lang=en#reg_aarch64_mpamctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-12-MPAMCTL-EL1--MPAM-Control-Register--EL1-?lang=en#reg_aarch64_mpamctl_el1">MPAMCTL_EL1</a>.EN_ALT_IPARTID_EL0.

- When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-13-MPAMCTL-EL2--MPAM-Control-Register--EL2-?lang=en#reg_aarch64_mpamctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-13-MPAMCTL-EL2--MPAM-Control-Register--EL2-?lang=en#reg_aarch64_mpamctl_el2">MPAMCTL_EL2</a>.EN_ALT_IPARTID_EL0.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamctl_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamctl_elx">MPAMCTL_ELx</a>.EN_ALT_IPARTID enables using altPARTID values for ELx instruction fetches.

The enabled altPARTIDs must be used for tagging memory accesses performed due to instruction fetches.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QTKBP</sub>  
<div id="qtkbp">

See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-3-Alternative-PMGs--for-MPAMv2?lang=en#mpam_alternative_pmgs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-3-Alternative-PMGs--for-MPAMv2?lang=en#mpam_alternative_pmgs">Alternative PMGs, for MPAMv2</a> for more information on <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mpamv2_alt_id" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mpamv2_alt_id">FEAT_MPAMv2_ALT_ID</a> and alternative PMGs.

</div>

</div>
