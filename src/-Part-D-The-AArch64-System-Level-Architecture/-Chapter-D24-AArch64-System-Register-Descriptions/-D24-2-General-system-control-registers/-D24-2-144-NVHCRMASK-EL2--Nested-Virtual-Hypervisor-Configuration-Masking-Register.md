##### ​D24.2.144
NVHCRMASK_EL2, Nested Virtual Hypervisor Configuration Masking
Register

##### D24.2.144 NVHCRMASK_EL2, Nested Virtual Hypervisor Configuration Masking Register

The NVHCRMASK_EL2 characteristics are:

Purpose  
Mask register to prevent updates of fields in NVHCR_EL2 on direct writes to NVHCR_EL2.

<!-- -->

Configuration  
This register is present only when FEAT_NV3 is implemented, FEAT_SRMASK2 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to NVHCRMASK_EL2 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
NVHCRMASK_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_nvhcrmask_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899a5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899a5" />

</div>

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_reserved">Bits \[63:61\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_twedel">TWEDEL, bit \[60\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_twedel_twedel">When FEAT_TWED is implemented:</span>  
Mask bit for TWEDEL.

| **TWEDEL** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TWEDEL is writable.     |
| `'1'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TWEDEL is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_twedel_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_tweden">TWEDEn, bit \[59\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tweden_tweden">When FEAT_TWED is implemented:</span>  
Mask bit for TWEDEn.

| **TWEDEn** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TWEDEn is writable.     |
| `'1'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TWEDEn is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tweden_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_tid5">TID5, bit \[58\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tid5_tid5">When FEAT_MTE2 is implemented:</span>  
Mask bit for TID5.

| **TID5** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID5 is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID5 is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tid5_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_dct">DCT, bit \[57\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_dct_dct">When FEAT_MTE2 is implemented:</span>  
Mask bit for DCT.

| **DCT** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.DCT is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.DCT is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_dct_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_ata">ATA, bit \[56\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_ata_ata">When FEAT_MTE2 is implemented:</span>  
Mask bit for ATA.

| **ATA** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.ATA is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.ATA is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_ata_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_ttlbos">TTLBOS, bit \[55\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_ttlbos_ttlbos">When FEAT_EVT2 is implemented:</span>  
Mask bit for TTLBOS.

| **TTLBOS** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TTLBOS is writable.     |
| `'1'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TTLBOS is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_ttlbos_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_ttlbis">TTLBIS, bit \[54\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_ttlbis_ttlbis">When FEAT_EVT2 is implemented:</span>  
Mask bit for TTLBIS.

| **TTLBIS** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TTLBIS is writable.     |
| `'1'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TTLBIS is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_ttlbis_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_enscxt">EnSCXT, bit \[53\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_enscxt_enscxt">When FEAT_CSV2_2 is implemented or FEAT_CSV2_1p2 is implemented:</span>  
Mask bit for EnSCXT.

| **EnSCXT** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.EnSCXT is writable.     |
| `'1'`      | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.EnSCXT is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_enscxt_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_tocu">TOCU, bit \[52\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tocu_tocu">When FEAT_EVT is implemented:</span>  
Mask bit for TOCU.

| **TOCU** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TOCU is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TOCU is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tocu_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_amvoffen">AMVOFFEN, bit \[51\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_amvoffen_amvoffen">When FEAT_AMUv1p1 is implemented:</span>  
Mask bit for AMVOFFEN.

| **AMVOFFEN** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`        | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.AMVOFFEN is writable.     |
| `'1'`        | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.AMVOFFEN is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_amvoffen_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_ticab">TICAB, bit \[50\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_ticab_ticab">When FEAT_EVT is implemented:</span>  
Mask bit for TICAB.

| **TICAB** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TICAB is writable.     |
| `'1'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TICAB is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_ticab_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_tid4">TID4, bit \[49\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tid4_tid4">When FEAT_EVT is implemented:</span>  
Mask bit for TID4.

| **TID4** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID4 is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID4 is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tid4_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_gpf">GPF, bit \[48\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_gpf_gpf">When FEAT_RME is implemented:</span>  
Mask bit for GPF.

| **GPF** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.GPF is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.GPF is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_gpf_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_fien">FIEN, bit \[47\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_fien_fien">When FEAT_RASv1p1 is implemented:</span>  
Mask bit for FIEN.

| **FIEN** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.FIEN is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.FIEN is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_fien_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_fwb">FWB, bit \[46\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_fwb_fwb">When FEAT_S2FWB is implemented:</span>  
Mask bit for FWB.

| **FWB** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.FWB is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.FWB is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_fwb_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_nv2">NV2, bit \[45\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_nv2_nv2">When FEAT_NV2 is implemented:</span>  
Mask bit for NV2.

| **NV2** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.NV2 is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.NV2 is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_nv2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_at">AT, bit \[44\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_at_at">When FEAT_NV is implemented:</span>  
Mask bit for AT.

| **AT** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.AT is writable.     |
| `'1'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.AT is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_at_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_nv1">NV1, bit \[43\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_nv1_nv1">When FEAT_NV is implemented:</span>  
Mask bit for NV1.

| **NV1** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.NV1 is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.NV1 is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_nv1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_nv">NV, bit \[42\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_nv_nv">When FEAT_NV is implemented:</span>  
Mask bit for NV.

| **NV** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.NV is writable.     |
| `'1'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.NV is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_nv_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_api">API, bit \[41\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_api_api">When FEAT_PAuth is implemented:</span>  
Mask bit for API.

| **API** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.API is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.API is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_api_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_apk">APK, bit \[40\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_apk_apk">When FEAT_PAuth is implemented:</span>  
Mask bit for APK.

| **APK** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.APK is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.APK is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_apk_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_NVHCRMASK_EL2_fieldset_0_Reserved">Bits \[39:38\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_tea">TEA, bit \[37\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tea_tea">When FEAT_RAS is implemented:</span>  
Mask bit for TEA.

| **TEA** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TEA is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TEA is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tea_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_terr">TERR, bit \[36\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_terr_terr">When FEAT_RAS is implemented:</span>  
Mask bit for TERR.

| **TERR** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TERR is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TERR is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_terr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_tlor">TLOR, bit \[35\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tlor_tlor">When FEAT_LOR is implemented:</span>  
Mask bit for TLOR.

| **TLOR** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TLOR is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TLOR is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tlor_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_e2h">E2H, bit \[34\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_e2h_e2h">When FEAT_VHE is implemented and FEAT_E2H0 is implemented:</span>  
Mask bit for E2H.

| **E2H** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.E2H is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.E2H is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_e2h_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_id">ID, bit \[33\]</span>  
Mask bit for ID.

| **ID** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.ID is writable.     |
| `'1'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.ID is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_cd">CD, bit \[32\]</span>  
Mask bit for CD.

| **CD** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.CD is writable.     |
| `'1'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.CD is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_rw">RW, bit \[31\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_rw_rw">When FEAT_AA32EL1 is implemented:</span>  
Mask bit for RW.

| **RW** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.RW is writable.     |
| `'1'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.RW is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_rw_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_trvm">TRVM, bit \[30\]</span>  
Mask bit for TRVM.

| **TRVM** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TRVM is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TRVM is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_hcd">HCD, bit \[29\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_hcd_hcd">When EL3 is not implemented:</span>  
Mask bit for HCD.

| **HCD** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.HCD is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.HCD is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_hcd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tdz">TDZ, bit \[28\]</span>  
Mask bit for TDZ.

| **TDZ** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TDZ is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TDZ is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tge">TGE, bit \[27\]</span>  
Mask bit for TGE.

| **TGE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TGE is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TGE is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tvm">TVM, bit \[26\]</span>  
Mask bit for TVM.

| **TVM** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TVM is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TVM is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_ttlb">TTLB, bit \[25\]</span>  
Mask bit for TTLB.

| **TTLB** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TTLB is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TTLB is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tpu">TPU, bit \[24\]</span>  
Mask bit for TPU.

| **TPU** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TPU is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TPU is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tpcp">TPCP, bit \[23\]</span>  
Mask bit for TPCP.

| **TPCP** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TPCP is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TPCP is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tsw">TSW, bit \[22\]</span>  
Mask bit for TSW.

| **TSW** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TSW is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TSW is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tacr">TACR, bit \[21\]</span>  
Mask bit for TACR.

| **TACR** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TACR is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TACR is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tidcp">TIDCP, bit \[20\]</span>  
Mask bit for TIDCP.

| **TIDCP** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TIDCP is writable.     |
| `'1'`     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TIDCP is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tsc">TSC, bit \[19\]</span>  
Mask bit for TSC.

| **TSC** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TSC is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TSC is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tid3">TID3, bit \[18\]</span>  
Mask bit for TID3.

| **TID3** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID3 is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID3 is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tid2">TID2, bit \[17\]</span>  
Mask bit for TID2.

| **TID2** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID2 is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID2 is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tid1">TID1, bit \[16\]</span>  
Mask bit for TID1.

| **TID1** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID1 is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID1 is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_nvhcrmask_el2_fieldset_0_tid0">TID0, bit \[15\]</span>  
<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tid0_tid0">When FEAT_AA32 is implemented:</span>  
Mask bit for TID0.

| **TID0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID0 is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TID0 is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_tid0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_twe">TWE, bit \[14\]</span>  
Mask bit for TWE.

| **TWE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TWE is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TWE is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_twi">TWI, bit \[13\]</span>  
Mask bit for TWI.

| **TWI** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TWI is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.TWI is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_dc">DC, bit \[12\]</span>  
Mask bit for DC.

| **DC** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.DC is writable.     |
| `'1'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.DC is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bit \[11\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_bsu">BSU, bit \[10\]</span>  
Mask bit for BSU.

| **BSU** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.BSU is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.BSU is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_fb">FB, bit \[9\]</span>  
Mask bit for FB.

| **FB** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.FB is writable.     |
| `'1'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.FB is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_vse">VSE, bit \[8\]</span>  
Mask bit for VSE.

| **VSE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.VSE is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.VSE is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_vi">VI, bit \[7\]</span>  
Mask bit for VI.

| **VI** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.VI is writable.     |
| `'1'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.VI is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_vf">VF, bit \[6\]</span>  
Mask bit for VF.

| **VF** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.VF is writable.     |
| `'1'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.VF is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_amo">AMO, bit \[5\]</span>  
Mask bit for AMO.

| **AMO** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.AMO is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.AMO is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_imo">IMO, bit \[4\]</span>  
Mask bit for IMO.

| **IMO** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.IMO is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.IMO is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_fmo">FMO, bit \[3\]</span>  
Mask bit for FMO.

| **FMO** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.FMO is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.FMO is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_ptw">PTW, bit \[2\]</span>  
Mask bit for PTW.

| **PTW** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.PTW is writable.     |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.PTW is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_swio">SWIO, bit \[1\]</span>  
Mask bit for SWIO.

| **SWIO** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.SWIO is writable.     |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.SWIO is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_nvhcrmask_el2_fieldset_0_vm">VM, bit \[0\]</span>  
Mask bit for VM.

| **VM** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.VM is writable.     |
| `'1'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a>.VM is not writable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing NVHCRMASK_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, NVHCRMASK_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0001'` | `'0101'` | `'100'` |

    if !(IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_SRMASK2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().SRMASK2En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_SRMASK2) && EffectiveHCRX_EL2_NVTGE() == '1' then
            X{64}(t) = NVMem(0x0F0);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().SRMASK2En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadNVHCRMASK_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadNVHCRMASK_EL2();
    end;

###### `MSR NVHCRMASK_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0001'` | `'0101'` | `'100'` |

    if !(IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_SRMASK2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().SRMASK2En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_SRMASK2) && EffectiveHCRX_EL2_NVTGE() == '1' then
            NVMem(0x0F0) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().SRMASK2En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteNVHCRMASK_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteNVHCRMASK_EL2(X{64}(t));
    end;
