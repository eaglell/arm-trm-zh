##### ​D21.1.1
Introduction

##### D21.1.1 Introduction

<div class="documents-inline-definition-list">

I <sub>YYSRL</sub>  
<div id="yysrl">

In many systems, multiple software execution environments such as applications and virtual machines (VMs) run concurrently, sharing memory system resources such as memory controllers, caches, and interconnects. With no controls on the sharing of resources, software execution environments might cause interference for each other as they try to access resources. This might result in increased latency or reduced bandwidth, or both, for memory accesses for workloads that are performance sensitive.

*Memory system resource Partitioning and Monitoring (MPAM)* provides software with control mechanisms to apportion the memory system resources between software execution environments. This is done by:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-3-Memory-system-resource-partitioning?lang=en#mpam_memory_system_resource_partitioning" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-3-Memory-system-resource-partitioning?lang=en#mpam_memory_system_resource_partitioning">Memory system resource partitioning</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-4-Memory-system-resource-usage-monitoring?lang=en#mpam_memory_system_resource_usage_monitoring" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-4-Memory-system-resource-usage-monitoring?lang=en#mpam_memory_system_resource_usage_monitoring">Memory system resource usage monitoring</a>, one of the uses of which is to inform adjustment of the partitioning.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RKDKZ</sub>  
<div id="rkdkz">

MPAM provides all of:

- An extension to the A-profile PE architecture:

  - A mechanism for privileged software executing in a PE to attach a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers">Partition Identifier (PARTID)</a> label, and a monitoring property called a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-?lang=en#mpam_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-?lang=en#mpam_pmg">Performance Monitoring Group (PMG)</a>, to a software execution environment in that PE.

  - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_mpam_pe_bw_ctrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_mpam_pe_bw_ctrl">FEAT_MPAM_PE_BW_CTRL</a> is implemented, then the PE implements a mechanism for software to impose a maximum limit on the bandwidth that requests from the PE itself can use. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-8-PE-side-Maximum-bandwidth-limit-injection-control?lang=en#mpam_pe_injection_control" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-8-PE-side-Maximum-bandwidth-limit-injection-control?lang=en#mpam_pe_injection_control">MPAM PE-side Maximum bandwidth limit injection control</a>.

- For the system:

  - A description of the propagation of MPAM information through the system:

    - In MPAMv1, this information includes PARTIDs, PMGs, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces">PARTID spaces</a> as encoded onto the MPAM_NS and MPAM_SP signals.

    - In MPAMv2, this information includes PARTIDs and PMGs.

  - A framework for implementing *MPAM resource controls* in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-1-Introduction?lang=en#mdterm_memory_system_components" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-1-Introduction?lang=en#mdterm_memory_system_components">Memory System Components (MSCs)</a>. These are the controls that partition the resources of MSCs.

  - An extension to that framework, for implementing *MPAM resource monitors* in MSCs.

  - An extension to that framework, for MPAM MSCs to have performance monitoring that is sensitive to a combination of PARTID and PMG.

  - Some implementation-independent, memory-mapped interfaces to memory system component controls for performance resource controls most likely to be deployed in systems.

  - Some implementation-independent, memory-mapped interfaces to memory system component resource monitoring that might be required to monitor the partitioning of memory system resources.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PKXWQ</sub>  
<div id="pkxwq">

When designing an SoC, the designer makes some or all components *MPAM-compliant*, meaning that they implement one of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#mpam_feat_mpam_versions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-1-About-MPAM/-D21-1-8-FEAT-MPAM-versions?lang=en#mpam_feat_mpam_versions">FEAT_MPAM versions</a>:

- Requester component types, for example PEs, DSPs, and DMA controllers.

- Components that provide shared memory system resources that it is possible to partition, for example shared caches, shared interconnects and buffers, Memory Management Units (MMUs), and memory channel controllers.

There is no requirement to make all components in an SoC MPAM-compliant.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NJBFK</sub>  
<div id="njbfk">

In this chapter:

- An *MPAM Requester* is any type of MPAM-compliant Requester component. This chapter categorizes MPAM Requesters into:

  - *MPAM PE Requesters*, also called *MPAM PEs*.

    - An *MPAMv1 PE* implements one of MPAM v1p0, v1p1, or v0p1.

    - An *MPAMv2 PE* implements MPAMv2.

  - *MPAM Non-PE Requesters*.

- An <span id="mdterm_memory_system_components">*MPAM Memory System Component* (MPAM MSC)</span> is an MPAM-compliant component that provides shared memory system resources.

  - An *MPAMv1 MSC* implements one of MPAM v1p0, v1p1, or v0p1.

  - An *MPAMv2 MSC* implements MPAMv2.

This chapter describes MPAM PE Requesters, and *Arm<sup>®</sup> Memory System Resource Partitioning and Monitoring (MPAM) System Component Specification* (ARM IHI 0099) describes MPAM MSCs. The architecture does not describe MPAM Non-PE Requesters.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HRMSG</sub>  
<div id="hrmsg">

The architecture permits an MPAM MSC to be implemented as part of another system component. For example, an MPAM PE can contain caches that are MPAM MSCs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SMNGB</sub>  
<div id="smngb">

If an MPAM PE contains MPAM MSCs, it must have memory-mapped registers to identify and configure those MPAM MSCs.

</div>

</div>
