##### ​D8.1.6 Implemented physical address
size

##### D8.1.6 Implemented physical address size

<div class="documents-inline-definition-list">

I <sub>TRRHX</sub>  
<div id="trrhx">

The implemented PA size is indicated by the value of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.PARange field, as shown in the following table. All other values of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.PARange field are reserved.

<div>

| ID_AA64MMFR0_EL1.PARange | PA memory size | PA address size     |
|--------------------------|----------------|---------------------|
| `0b0000`                 | 4GB            | 32 bits, PA\[31:0\] |
| `0b0001`                 | 64GB           | 36 bits, PA\[35:0\] |
| `0b0010`                 | 1TB            | 40 bits, PA\[39:0\] |
| `0b0011`                 | 4TB            | 42 bits, PA\[41:0\] |
| `0b0100`                 | 16TB           | 44 bits, PA\[43:0\] |
| `0b0101`                 | 256TB          | 48 bits, PA\[47:0\] |
| `0b0110`                 | 4PB            | 52 bits, PA\[51:0\] |
| `0b0111`                 | 64PB           | 56 bits, PA\[55:0\] |

Table D8-5 Implemented physical address size

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HGNFW</sub>  
<div id="hgnfw">

If the implemented PA size is greater than 48 bits, then <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is required.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NRJPM</sub>  
<div id="nrjpm">

A PA size greater than 52 bits can only be expressed by the VMSAv9-128 translation system.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZHZNT</sub>  
<div id="zhznt">

If the VMSAv8-64 translation system is used in an implementation that supports the VMSAv9-128 translation system, then PA bits \[55:52\] are set to `0b0000`.

</div>

</div>
