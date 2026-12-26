##### ​D21.1.4 Memory system resource usage
monitoring

##### D21.1.4 Memory system resource usage monitoring

<div class="documents-inline-definition-list">

R <sub>RBCMK</sub>  
<div id="rbcmk">

Each MPAM MSC implements zero or more *MPAM resource monitors*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LDRSM</sub>  
<div id="ldrsm">

An MPAM resource monitor is associated with a shared partitionable resource in an MPAM MSC, and is able to measure how much a software execution environment is using that resource, by either:

- For a *memory-bandwidth usage* monitor, counting payload bytes that are passing where the monitor is placed.

- For a *cache-storage usage* monitor, counting bytes of the cache storage used.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HQBLT</sub>  
<div id="hqblt">

An MPAM resource monitor must be configured and enabled before it can be queried for usage of the MPAM MSC resource. Each monitor has a configurable filter register that the monitor uses to filter which bytes are counted. Fields in the filter register are writes, reads, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers">PARTID</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-?lang=en#mpam_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-?lang=en#mpam_pmg">PMG</a>, and other criteria. For example, a monitor can be configured to be sensitive to a PARTID, a PMG, or both.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FNZTV</sub>  
<div id="fnztv">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mpamv2_msc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mpamv2_msc">FEAT_MPAMv2_MSC</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> are implemented, the MPAMv2 MSC feature FEAT_MPAMv2_MSC_MON_SEC enables monitor instance assignment to physical address space. If MPAMF\_\<CSA,CSU,MBWU\>MON_IDR.HAS_MON_SEC is 1, monitor instance assignment to physical address space is implemented for the monitor type.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LWKZR</sub>  
<div id="lwkzr">

The architecture permits a resource monitor to be implemented as part of an MPAM PE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BGTCC</sub>  
<div id="bgtcc">

If an MPAM PE contains MPAM resource monitors, it must have memory-mapped registers to identify and configure those monitors.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BGGWJ</sub>  
<div id="bggwj">

See also:

- For more detail, *Arm<sup>®</sup> Memory System Resource Partitioning and Monitoring (MPAM) System Component Specification*.

</div>

</div>
