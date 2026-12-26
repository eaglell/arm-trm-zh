##### ​B2.4.4 Limited ordering regions

##### B2.4.4 Limited ordering regions

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lor" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lor">FEAT_LOR</a> introduces *limited ordering regions* (LORegions), which allow large systems to perform special load-acquire and store-release instructions that provide order between the memory accesses to a region of the PA space as observed by a set of observers.

LORegions are defined in the Non-secure PA space. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl">FEAT_LORRL</a> is implemented, LORegions can also be defined in the Realm PA space. LORegions cannot be defined in the Secure or Root PA spaces.

This feature is supported in AArch64 state only.

###### B2.4.4.1 Specification of the LORegions

<div class="documents-inline-definition-list">

I <sub>FXFSH</sub>  
<div id="fxfsh">

The LORegions are defined in the Non-secure PA space, and if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl">FEAT_LORRL</a> is implemented, the Realm PA space, using a set of LORegion descriptors. The number of LORegion descriptors is <span class="small">IMPLEMENTATION DEFINED</span>, and can be discovered by reading the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-122-LORID-EL1--LORegionID--EL1-?lang=en#reg_aarch64_lorid_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-122-LORID-EL1--LORegionID--EL1-?lang=en#reg_aarch64_lorid_el1">LORID_EL1</a> register.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KPZDS</sub>  
<div id="kpzds">

Each LORegion descriptor consists of:

- A tuple of the following values:

  - A Start Address.

  - An End Address.

  - An LORegion Number.

  - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl">FEAT_LORRL</a> is implemented, a bit selecting whether the descriptor can match addresses in Non-secure PA space, or addresses from both Realm and Non-Secure PA spaces.

- Valid bit which indicates whether that LORegion descriptor is valid.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BJCHX</sub>  
<div id="bjchx">

A memory location lies within the LORegion identified by the LORegion Number if the PA lies between the Start Address and the End Address, inclusive. The Start Address must be defined to be aligned to 64KB and the End Address must be defined as the top byte of a 64KB block of memory.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WSFZP</sub>  
<div id="wsfzp">

It is permitted for multiple LORegion descriptors with non-overlapping address ranges to be configured with the same LORegion Number.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HTDSR</sub>  
<div id="htdsr">

The LORegion descriptors are programmed using the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1">LORSA_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-121-LOREA-EL1--LORegion-End-Address--EL1-?lang=en#reg_aarch64_lorea_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-121-LOREA-EL1--LORegion-End-Address--EL1-?lang=en#reg_aarch64_lorea_el1">LOREA_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-123-LORN-EL1--LORegion-Number--EL1-?lang=en#reg_aarch64_lorn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-123-LORN-EL1--LORegion-Number--EL1-?lang=en#reg_aarch64_lorn_el1">LORN_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a> registers in the System register space. These registers describe memory addresses in the Non-secure PA space. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl">FEAT_LORRL</a> is implemented, they can be configured to describe memory addresses in both the Realm and Non-secure PA space. These registers are <span class="small">UNDEFINED</span> if accessed when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.NS == 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SRSLK</sub>  
<div id="srslk">

If a LoadLOAcquire or a StoreLORelease does not match with any LORegion, then:

- The LoadLOAcquire will behave as a Load-Acquire, and will be ordered in the same way with respect to all accesses, independent of their LORegions.

- The StoreLORelease will behave as a Store-Release, and will be ordered in the same way with respect to all accesses, independent of their LORegions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RGLVD</sub>  
<div id="rglvd">

If no LORegions are implemented, then the LoadLOAcquire and StoreLORelease will therefore behave as a Load-Acquire and Store-Release.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KHRWB</sub>  
<div id="khrwb">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl">FEAT_LORRL</a> is implemented, if an address is described by more than one LORegion descriptor mapped to the same LORegion, and the LORegion descriptors are not configured with the same value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1">LORSA_EL1</a>.RL, then for a memory access with LO semantics accessing this address, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> which one of the following applies regardless of whether the PA space accessed is Realm or Non-secure:

- The address matches the LORegion.

- The address does not match the LORegion.

</div>

</div>
