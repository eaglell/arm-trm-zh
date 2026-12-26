#### ​D9.7
GPT lookup process

#### D9.7 GPT lookup process

<div class="documents-inline-definition-list">

R <sub>NGQRV</sub>  
<div id="ngqrv">

All accesses made by the MMU to the GPT are 64-bit single-copy atomic.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QNGFY</sub>  
<div id="qngfy">

Tables at each GPT level are indexed by the input PA bits, according to the values of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.{PPS, PGS, L0GPTSZ}.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GRXPD</sub>  
<div id="grxpd">

The following table describes how the index information from a PA input is decoded into the GPT lookup:

<div>

| PA bits           | Interpretation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PA\[51:*t*\]      | Only applies if *t* \< 52. Checked against <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PPS |
| PA\[*t*-1:*s*\]   | Index into level 0 table                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| PA\[*s*-1:*p*+4\] | Index into level 1 table                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| PA\[*p*+3:*p*\]   | Index of GPI within level 1 table entry                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

</div>

Where:

- The bit position *t* has the same value as the configured protected PA size, decoded from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PPS.

- The bit position *s* has the same value as the supported L0GPT entry size, decoded from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.L0GPTSZ.

- The bit position *p* has the same value as the address width of the physical granule size configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PGS:

  - `0b00`, 4KB, *p* = 12

  - `0b10`, 16KB, *p* = 14

  - `0b01`, 64KB, *p* = 16

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RDYKY</sub>  
<div id="rdyky">

The following table describes how the level 0 table is indexed by PA bits:

<div>

| GPCCR_EL3.PPS\[3:0\]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Level 0 index |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| `0b0000`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | PA\[31:*s*\]  |
| `0b0001`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | PA\[35:*s*\]  |
| `0b0010`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | PA\[39:*s*\]  |
| `0b0011`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | PA\[41:*s*\]  |
| `0b0100`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | PA\[43:*s*\]  |
| `0b1000`, supported when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3">FEAT_RME_GPC3</a> is implemented. | PA\[45:*s*\]  |
| `0b1001`, supported when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3">FEAT_RME_GPC3</a> is implemented. | PA\[46:*s*\]  |
| `0b0101`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | PA\[47:*s*\]  |
| `0b0110`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | PA\[51:*s*\]  |
| `0b0111`, supported when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3">FEAT_RME_GPC3</a> is implemented. | PA\[55:*s*\]  |

</div>

The bit position *s* has the same value as the supported L0GPT entry size, decoded from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.L0GPTSZ.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PPS is configured for a range smaller than or equal to the range advertised in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.L0GPTSZ, then the level 0 table contains only one entry, at offset zero from the configured table base.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RSHYW</sub>  
<div id="rshyw">

The following table describes how the level 1 table is indexed by PA bits:

<div>

| GPCCR_EL3.PGS | Size indicated | Level 1 index  |
|---------------|----------------|----------------|
| `0b00`        | 4KB            | PA\[*s*-1:16\] |
| `0b10`        | 16KB           | PA\[*s*-1:18\] |
| `0b01`        | 64KB           | PA\[*s*-1:20\] |

</div>

The bit position *s* has the same value as the supported L0GPT entry size, decoded from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.L0GPTSZ.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LJQCV</sub>  
<div id="ljqcv">

The following table shows how the amount of memory occupied by a level 1 table depends on <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.L0GPTSZ and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PGS:

<div>

| L0GPTSZ           | PGS=4KB | PGS=16KB | PGS=64KB |
|-------------------|---------|----------|----------|
| `0b0000`, 30 bits | 128KB   | 32KB     | 8KB      |
| `0b0100`, 34 bits | 2MB     | 512KB    | 128KB    |
| `0b0110`, 36 bits | 8MB     | 2MB      | 512KB    |
| `0b1001`, 39 bits | 64MB    | 16MB     | 4MB      |

</div>

</div>

</div>
