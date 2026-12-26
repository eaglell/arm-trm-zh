##### ​D8.1.1
Translation granules

##### D8.1.1 Translation granules

<div class="documents-inline-definition-list">

I <sub>GZDPY</sub>  
<div id="gzdpy">

The translation granule size determines the number of bits resolved by each lookup level when mapping from an IA to OA, and the maximum size of a single translation table.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZVQXW</sub>  
<div id="zvqxw">

The VMSA defines all of the following translation granule sizes:

- 4KB.

- 16KB.

- 64KB.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JZCBC</sub>  
<div id="jzcbc">

For each translation granule size, and translation stage, support is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VKNXT</sub>  
<div id="vknxt">

Each address translation stage can be independently configured to use one of the supported translation granule sizes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QKCFY</sub>  
<div id="qkcfy">

A page is the smallest memory region in which an IA to OA mapping can be specified.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MGPLT</sub>  
<div id="mgplt">

The translation granule determines all of the following:

- The translation process used to resolve an IA to an OA.

- The page size of the address translation stage.

- The number of address bits required to address a page.

- The maximum translation table size of the address translation stage.

- The number of address bits that can be resolved in a single translation table lookup.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KZLYC</sub>  
<div id="kzlyc">

For all of the following reasons, a larger translation granule can reduce the number of translation lookup levels:

- The larger granule uses a larger translation table with more entries.

- A single lookup can resolve more IA bits.

- The larger page size means more of the least significant address bits are used to address within a page and do not require translation because those bits are flat-mapped from IA to OA.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QRLDB</sub>  
<div id="qrldb">

Arm recommends separating memory-mapped peripherals by an integer multiple of the largest granule size supported by the PEs in the system, to allow independent management of each peripheral.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XKKTX</sub>  
<div id="xkktx">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_gtg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_gtg">FEAT_GTG</a> is not implemented, then the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.{TGran4, TGran16, TGran64} fields specify the translation granules supported in both stage 1 and stage 2 translations.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FXFSZ</sub>  
<div id="fxfsz">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_gtg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_gtg">FEAT_GTG</a> is implemented, then support for translation granule sizes are determined by all of the following:

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.{TGran4, TGran16, TGran64} fields specify the translation granules supported in stage 1 translations.

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.{TGran4_2, TGran16_2, TGran64_2} fields specify the translation granules supported in stage 2 translations.

</div>

</div>
