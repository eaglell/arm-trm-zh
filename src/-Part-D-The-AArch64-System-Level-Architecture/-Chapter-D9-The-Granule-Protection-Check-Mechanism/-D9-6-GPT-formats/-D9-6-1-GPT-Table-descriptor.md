##### ​D9.6.1
GPT Table descriptor

##### D9.6.1 GPT Table descriptor

<div class="documents-inline-definition-list">

R <sub>RCTBJ</sub>  
<div id="rctbj">

A GPT Table descriptor contains a pointer to the base address of a next-level table, and fields describing properties relating to the remaining levels of walk.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HKPQF</sub>  
<div id="hkpqf">

The following figure shows the level 0 GPT Table descriptor format:

<div id="fig_mdfig_gpttabledescriptor" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D9-2 Level 0 GPT Table descriptor format</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bdc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bdc" alt="Level 0 GPT Table descriptor format" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KCDQS</sub>  
<div id="kcdqs">

GPT Table descriptor bits\[63:56\] are <span class="small">RES0</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LHVFM</sub>  
<div id="lhvfm">

GPT Table descriptor bits\[55:52\] are bits \[55:52\] of the next-level table address, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3">FEAT_RME_GPC3</a> is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PPS is configured to 56 bits, and are otherwise <span class="small">RES0</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NWCYC</sub>  
<div id="nwcyc">

GPT Table descriptor bits\[51:12\] are bits \[51:12\] of the next-level table address.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SFPYD</sub>  
<div id="sfpyd">

GPT Table descriptor bits\[11:4\] are <span class="small">RES0</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GPPXX</sub>  
<div id="gppxx">

GPT level 0 entry bits\[3:0\] are `0b0011`, indicating the entry is a GPT Table descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DBTFW</sub>  
<div id="dbtfw">

The alignment of the next-level table address depends on the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PGS as follows:

Descriptor bits \[s-p-2:12\] are <span class="small">RES0</span>, where:

- *s* is derived from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.L0GPTSZ as follows:

  <div>

  | GPCCR_EL3.L0GPTSZ | Size indicated | *s* |
  |-------------------|----------------|-----|
  | `0b0000`          | 1GB            | 30  |
  | `0b0100`          | 16GB           | 34  |
  | `0b0110`          | 64GB           | 36  |
  | `0b1001`          | 512GB          | 39  |

  </div>

- *p* is derived from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PGS as follows:

  <div>

  | GPCCR_EL3.PGS | Size indicated | *p* |
  |---------------|----------------|-----|
  | `0b00`        | 4KB            | 12  |
  | `0b10`        | 16KB           | 14  |
  | `0b01`        | 64KB           | 16  |

  </div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BFKHR</sub>  
<div id="bfkhr">

Level 1 tables are aligned to their size in memory. The size of level 1 tables is determined by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PGS and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.L0GPTSZ.

</div>

</div>
