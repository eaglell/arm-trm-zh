##### ​D21.1.3 Memory system resource
partitioning

##### D21.1.3 Memory system resource partitioning

<div class="documents-inline-definition-list">

R <sub>DDGSM</sub>  
<div id="ddgsm">

Each MPAM MSC implements zero or more *MPAM resource controls*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GPWRB</sub>  
<div id="gpwrb">

Each MPAM resource control has settings for each PARTID.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DTCTY</sub>  
<div id="dtcty">

When an MPAMv1 PE sends a request, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces">PARTID space</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers">PARTID</a> in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles">MPAM information bundle</a> are used as an index into a table in the MPAM MSC, to select the entry that holds the settings for that partition. Those settings configure how the shared partitionable resource is apportioned to that partition.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VKLVQ</sub>  
<div id="vklvq">

When an MPAMv2 PE sends a request, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers">PARTID</a> in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-2-MPAM-information-bundles?lang=en#mpam_mpam_information_bundles">MPAM information bundle</a> is used as an index into a table in the MPAM MSC, to select the entry that holds the settings for that partition.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MHDHR</sub>  
<div id="mhdhr">

See also:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-8-PE-side-Maximum-bandwidth-limit-injection-control?lang=en#mpam_pe_injection_control" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-8-PE-side-Maximum-bandwidth-limit-injection-control?lang=en#mpam_pe_injection_control">MPAM PE-side Maximum bandwidth limit injection control</a> for MPAM PE-side bandwidth regulation controls.

- For more detail, *Arm<sup>®</sup> Memory System Resource Partitioning and Monitoring (MPAM) System Component Specification*.

</div>

</div>
