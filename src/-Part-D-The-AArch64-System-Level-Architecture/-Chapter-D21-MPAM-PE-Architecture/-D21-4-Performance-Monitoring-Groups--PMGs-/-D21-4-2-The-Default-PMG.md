##### ​D21.4.2 The
Default PMG

##### D21.4.2 The Default PMG

<div class="documents-inline-definition-list">

R <sub>CZSZX</sub>  
<div id="czszx">

The *Default PMG* number is 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PQSLB</sub>  
<div id="pqslb">

In each of the following scenarios, the MPAM PE Requester sends the Default PMG as part of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles">MPAM information bundle</a>:

- When the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-6-The-MPAM-enable-control?lang=en#mpam_mpam_enabled_control" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-6-The-MPAM-enable-control?lang=en#mpam_mpam_enabled_control">MPAM enable control</a> is 0, meaning that MPAM is disabled.
- When a PMG is an *out-of-range* PMG and the choice of <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior is to replace it with the Default PMG. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-9-MPAM-errors/-D21-9-3-Behavior-when-a-PMG-is-out-of-range?lang=en#mpam_behavior_when_pmg_out_of_range" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-9-MPAM-errors/-D21-9-3-Behavior-when-a-PMG-is-out-of-range?lang=en#mpam_behavior_when_pmg_out_of_range">Behavior when a PMG is out-of-range</a>.
- When a Default PARTID is generated due to a PARTID generation error, and the choice of <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior is to send the Default PMG. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-9-MPAM-errors/-D21-9-4-PMG-value-when-a-Default-PARTID-is-generated-due-to-an-MPAM-error?lang=en#mpam_pmg_value_when_default_partid_is_generated_due_to_an_mpam_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-9-MPAM-errors/-D21-9-4-PMG-value-when-a-Default-PARTID-is-generated-due-to-an-MPAM-error?lang=en#mpam_pmg_value_when_default_partid_is_generated_due_to_an_mpam_error">PMG value when a Default PARTID is generated due to an MPAM error</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TJBXP</sub>  
<div id="tjbxp">

The MPAM architecture permits SoC designers to make non-MPAM Requesters label every request to the memory system with the Default PMG.

</div>

</div>
