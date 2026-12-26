##### ​D21.1.6
The MPAM enable control

##### D21.1.6 The MPAM enable control

<div class="documents-inline-definition-list">

R <sub>XBYGC</sub>  
<div id="xbygc">

The writable *MPAM enable control* is the MPAMEN field at the highest Exception level:

- MPAMn_ELx.MPAMEN in MPAMv1.

- MPAMCTL_ELx.MPAMEN in MPAMv2.

At all lower Exception levels, all other instances of MPAMEN are read-only copies. For example in MPAMv2:

- If EL3 is the highest implemented Exception level, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-14-MPAMCTL-EL3--MPAM-Control-Register--EL3-?lang=en#reg_aarch64_mpamctl_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-14-MPAMCTL-EL3--MPAM-Control-Register--EL3-?lang=en#reg_aarch64_mpamctl_el3">MPAMCTL_EL3</a>.MPAMEN is the writable MPAM enable control, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-13-MPAMCTL-EL2--MPAM-Control-Register--EL2-?lang=en#reg_aarch64_mpamctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-13-MPAMCTL-EL2--MPAM-Control-Register--EL2-?lang=en#reg_aarch64_mpamctl_el2">MPAMCTL_EL2</a>.MPAMEN and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-12-MPAMCTL-EL1--MPAM-Control-Register--EL1-?lang=en#reg_aarch64_mpamctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-12-MPAMCTL-EL1--MPAM-Control-Register--EL1-?lang=en#reg_aarch64_mpamctl_el1">MPAMCTL_EL1</a>.MPAMEN are read-only copies.

There is no MPAMEN field at EL0.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KRBMV</sub>  
<div id="krbmv">

See the following for the behavior when MPAM is disabled:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid">The Default PARTID</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg">The Default PMG</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-5-Effect-of-the-MPAM3-EL3--SDEFLT--FORCE-NS--controls-on-PE-Secure-state-execution/-D21-5-1-Interaction-of-MPAM3-EL3-SDEFLT-and-the-MPAM-enable-control?lang=en#mpam_interaction_of_mpam3_el3_sdeflt_and_mpam_enable_control" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-5-Effect-of-the-MPAM3-EL3--SDEFLT--FORCE-NS--controls-on-PE-Secure-state-execution/-D21-5-1-Interaction-of-MPAM3-EL3-SDEFLT-and-the-MPAM-enable-control?lang=en#mpam_interaction_of_mpam3_el3_sdeflt_and_mpam_enable_control">Interaction of MPAM3_EL3.SDEFLT and the MPAM enable control</a>.

</div>

</div>
