##### ​D21.6.1 Translation table accesses

##### D21.6.1 Translation table accesses

<div class="documents-inline-definition-list">

R <sub>FYLGZ</sub>  
<div id="fylgz">

If MPAMv1 is implemented, translation table walk accesses, including hardware updates of translation tables, for:

- Instruction fetches, use the same PARTID_I field as their instruction fetch.

- Data accesses, use the same PARTID_D field as their data access.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SZHTY</sub>  
<div id="szhty">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mpamv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mpamv2">FEAT_MPAMv2</a> is implemented, then translation table walk accesses, including hardware updates of translation tables, use the PARTID of the access that generated the translation table walk. The PARTID field is common to both instruction fetches and data accesses.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MZHND</sub>  
<div id="mzhnd">

For an instruction fetch when altPARTIDs are enabled by the relevant <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamctl_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamctl_elx">MPAMCTL_ELx</a>.EN_ALT_IPARTID\* control, this is MPAMn_ELx.altPARTID; otherwise, this is MPAMn_ELx.PARTID. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-3-Alternative-PARTIDs--for-MPAMv2?lang=en#mpam_alternative_partids" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-3-Alternative-PARTIDs--for-MPAMv2?lang=en#mpam_alternative_partids">Alternative PARTIDs</a>.

</div>

</div>
