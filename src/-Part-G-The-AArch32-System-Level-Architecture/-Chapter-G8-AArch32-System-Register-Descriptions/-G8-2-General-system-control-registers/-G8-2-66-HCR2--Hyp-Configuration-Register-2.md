##### ​G8.2.66
HCR2, Hyp Configuration Register 2

##### G8.2.66 HCR2, Hyp Configuration Register 2

The HCR2 characteristics are:

Purpose  
Provides additional configuration controls for virtualization.

<!-- -->

Configuration  
AArch32 System register HCR2 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2[63:32]</a>.

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to HCR2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
HCR2 is a 32-bit register.

###### Field descriptions

<div id="aarch32_hcr2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9ac?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9ac" />

</div>

<span id="field_aarch32_hcr2_fieldset_0_reserved">Bits \[31:23\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_hcr2_fieldset_0_ttlbis">TTLBIS, bit \[22\]</span>  
<span id="field_aarch32_hcr2_fieldset_0_ttlbis_ttlbis">When FEAT_EVT is implemented:</span>  
Trap TLB maintenance instructions that operate on the Inner Shareable domain. Traps execution of the following TLB maintenance instructions at EL1 to EL2:

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-140-TLBIALLIS--TLB-Invalidate-All--Inner-Shareable?lang=en#reg_aarch32_tlbiallis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-140-TLBIALLIS--TLB-Invalidate-All--Inner-Shareable?lang=en#reg_aarch32_tlbiallis">TLBIALLIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-144-TLBIASIDIS--TLB-Invalidate-by-ASID-match--Inner-Shareable?lang=en#reg_aarch32_tlbiasidis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-144-TLBIASIDIS--TLB-Invalidate-by-ASID-match--Inner-Shareable?lang=en#reg_aarch32_tlbiasidis">TLBIASIDIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-151-TLBIMVAAIS--TLB-Invalidate-by-VA--All-ASID--Inner-Shareable?lang=en#reg_aarch32_tlbimvaais" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-151-TLBIMVAAIS--TLB-Invalidate-by-VA--All-ASID--Inner-Shareable?lang=en#reg_aarch32_tlbimvaais">TLBIMVAAIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-153-TLBIMVAALIS--TLB-Invalidate-by-VA--All-ASID--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvaalis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-153-TLBIMVAALIS--TLB-Invalidate-by-VA--All-ASID--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvaalis">TLBIMVAALIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-156-TLBIMVAIS--TLB-Invalidate-by-VA--Inner-Shareable?lang=en#reg_aarch32_tlbimvais" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-156-TLBIMVAIS--TLB-Invalidate-by-VA--Inner-Shareable?lang=en#reg_aarch32_tlbimvais">TLBIMVAIS</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-160-TLBIMVALIS--TLB-Invalidate-by-VA--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvalis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-160-TLBIMVALIS--TLB-Invalidate-by-VA--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvalis">TLBIMVALIS</a>

| **TTLBIS** | **Meaning**                                                                               |
|------------|-------------------------------------------------------------------------------------------|
| `'0'`      | This control does not cause any instructions to be trapped.                               |
| `'1'`      | Non-secure EL1 execution of the specified TLB maintenance instructions is trapped to EL2. |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hcr2_fieldset_0_ttlbis_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch32_HCR2_fieldset_0_Reserved">Bit \[21\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_hcr2_fieldset_0_tocu">TOCU, bit \[20\]</span>  
<span id="field_aarch32_hcr2_fieldset_0_tocu_tocu">When FEAT_EVT is implemented:</span>  
Trap cache maintenance instructions that operate to the Point of Unification. Traps execution of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-42-DCCMVAU--Data-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch32_dccmvau" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-42-DCCMVAU--Data-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch32_dccmvau">DCCMVAU</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-80-ICIALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch32_iciallu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-80-ICIALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch32_iciallu">ICIALLU</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-82-ICIMVAU--Instruction-Cache-line-Invalidate-by-VA-to-PoU?lang=en#reg_aarch32_icimvau" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-82-ICIMVAU--Instruction-Cache-line-Invalidate-by-VA-to-PoU?lang=en#reg_aarch32_icimvau">ICIMVAU</a> at EL1 to EL2.

| **TOCU** | **Meaning**                                                                             |
|----------|-----------------------------------------------------------------------------------------|
| `'0'`    | This control does not cause any instructions to be trapped.                             |
| `'1'`    | Non-secure execution of the specified cache maintenance instructions is trapped to EL2. |

If the Point of Unification is before any level of data cache, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the execution of any data or unified cache clean by VA to the Point of Unification instruction can be trapped when the value of this control is 1.

If the Point of Unification is before any level of instruction cache, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the execution of any instruction cache invalidate to the Point of Unification instruction can be trapped when the value of this control is 1.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hcr2_fieldset_0_tocu_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[19\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_hcr2_fieldset_0_ticab">TICAB, bit \[18\]</span>  
<span id="field_aarch32_hcr2_fieldset_0_ticab_ticab">When FEAT_EVT is implemented:</span>  
Trap ICIALLUIS cache maintenance instructions. Traps execution of those cache maintenance instructions at EL1 to EL2.

This applies to the following instructions:

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-81-ICIALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch32_icialluis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-81-ICIALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch32_icialluis">ICIALLUIS</a>.

| **TICAB** | **Meaning**                                                                                 |
|-----------|---------------------------------------------------------------------------------------------|
| `'0'`     | This control does not cause any instructions to be trapped.                                 |
| `'1'`     | Non-secure EL1 execution of the specified cache maintenance instructions is trapped to EL2. |

If the Point of Unification is before any level of instruction cache, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the execution of any instruction cache invalidate to the Point of Unification instruction can be trapped when the value of this control is 1.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hcr2_fieldset_0_ticab_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_hcr2_fieldset_0_tid4">TID4, bit \[17\]</span>  
<span id="field_aarch32_hcr2_fieldset_0_tid4_tid4">When FEAT_EVT is implemented:</span>  
Trap ID group 4. Traps the following register accesses to EL2:

- EL1 reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-24-CCSIDR--Current-Cache-Size-ID-Register?lang=en#reg_aarch32_ccsidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-24-CCSIDR--Current-Cache-Size-ID-Register?lang=en#reg_aarch32_ccsidr">CCSIDR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-25-CCSIDR2--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch32_ccsidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-25-CCSIDR2--Current-Cache-Size-ID-Register-2?lang=en#reg_aarch32_ccsidr2">CCSIDR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr">CLIDR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr">CSSELR</a>.
- EL1 writes to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-36-CSSELR--Cache-Size-Selection-Register?lang=en#reg_aarch32_csselr">CSSELR</a>.

| **TID4** | **Meaning**                                                                               |
|----------|-------------------------------------------------------------------------------------------|
| `'0'`    | This control does not cause any instructions to be trapped.                               |
| `'1'`    | The specified Non-secure EL1 and EL0 accesses to ID group 4 registers are trapped to EL2. |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hcr2_fieldset_0_tid4_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[16:7\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[6\]  
> #### Note
>
> This bit was previously the MIOCNCE control.

Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_hcr2_fieldset_0_tea">TEA, bit \[5\]</span>  
<span id="field_aarch32_hcr2_fieldset_0_tea_tea">When FEAT_RAS is implemented:</span>  
Route synchronous External abort exceptions from EL0 and EL1 to EL2.

| **TEA** | **Meaning**                                                                                           |
|---------|-------------------------------------------------------------------------------------------------------|
| `'0'`   | Does not route synchronous External abort exceptions from Non-secure EL0 and EL1 to EL2.              |
| `'1'`   | Route synchronous External abort exceptions from Non-secure EL0 and EL1 to EL2, if not routed to EL3. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hcr2_fieldset_0_tea_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_hcr2_fieldset_0_terr">TERR, bit \[4\]</span>  
<span id="field_aarch32_hcr2_fieldset_0_terr_terr">When FEAT_RAS is implemented:</span>  
Trap Error record accesses from EL1 to EL2. Traps MRC or MCR accesses, reported using EC syndrome value `0x03`, and MRRC or MCRR accesses, reported using EC syndrome value `0x04`, to the following registers from EL1 to EL2:

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-2-ERRIDR--Error-Record-ID-Register?lang=en#reg_aarch32_erridr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-2-ERRIDR--Error-Record-ID-Register?lang=en#reg_aarch32_erridr">ERRIDR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-3-ERRSELR--Error-Record-Select-Register?lang=en#reg_aarch32_errselr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-3-ERRSELR--Error-Record-Select-Register?lang=en#reg_aarch32_errselr">ERRSELR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-4-ERXADDR--Selected-Error-Record-Address-Register?lang=en#reg_aarch32_erxaddr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-4-ERXADDR--Selected-Error-Record-Address-Register?lang=en#reg_aarch32_erxaddr">ERXADDR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-5-ERXADDR2--Selected-Error-Record-Address-Register-2?lang=en#reg_aarch32_erxaddr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-5-ERXADDR2--Selected-Error-Record-Address-Register-2?lang=en#reg_aarch32_erxaddr2">ERXADDR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-6-ERXCTLR--Selected-Error-Record-Control-Register?lang=en#reg_aarch32_erxctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-6-ERXCTLR--Selected-Error-Record-Control-Register?lang=en#reg_aarch32_erxctlr">ERXCTLR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-7-ERXCTLR2--Selected-Error-Record-Control-Register-2?lang=en#reg_aarch32_erxctlr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-7-ERXCTLR2--Selected-Error-Record-Control-Register-2?lang=en#reg_aarch32_erxctlr2">ERXCTLR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-8-ERXFR--Selected-Error-Record-Feature-Register?lang=en#reg_aarch32_erxfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-8-ERXFR--Selected-Error-Record-Feature-Register?lang=en#reg_aarch32_erxfr">ERXFR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-9-ERXFR2--Selected-Error-Record-Feature-Register-2?lang=en#reg_aarch32_erxfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-9-ERXFR2--Selected-Error-Record-Feature-Register-2?lang=en#reg_aarch32_erxfr2">ERXFR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-10-ERXMISC0--Selected-Error-Record-Miscellaneous-Register-0?lang=en#reg_aarch32_erxmisc0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-10-ERXMISC0--Selected-Error-Record-Miscellaneous-Register-0?lang=en#reg_aarch32_erxmisc0">ERXMISC0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-11-ERXMISC1--Selected-Error-Record-Miscellaneous-Register-1?lang=en#reg_aarch32_erxmisc1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-11-ERXMISC1--Selected-Error-Record-Miscellaneous-Register-1?lang=en#reg_aarch32_erxmisc1">ERXMISC1</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-12-ERXMISC2--Selected-Error-Record-Miscellaneous-Register-2?lang=en#reg_aarch32_erxmisc2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-12-ERXMISC2--Selected-Error-Record-Miscellaneous-Register-2?lang=en#reg_aarch32_erxmisc2">ERXMISC2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-13-ERXMISC3--Selected-Error-Record-Miscellaneous-Register-3?lang=en#reg_aarch32_erxmisc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-13-ERXMISC3--Selected-Error-Record-Miscellaneous-Register-3?lang=en#reg_aarch32_erxmisc3">ERXMISC3</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-18-ERXSTATUS--Selected-Error-Record-Primary-Status-Register?lang=en#reg_aarch32_erxstatus" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-18-ERXSTATUS--Selected-Error-Record-Primary-Status-Register?lang=en#reg_aarch32_erxstatus">ERXSTATUS</a>.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_rasv1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_rasv1p1">FEAT_RASv1p1</a> is implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-14-ERXMISC4--Selected-Error-Record-Miscellaneous-Register-4?lang=en#reg_aarch32_erxmisc4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-14-ERXMISC4--Selected-Error-Record-Miscellaneous-Register-4?lang=en#reg_aarch32_erxmisc4">ERXMISC4</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-15-ERXMISC5--Selected-Error-Record-Miscellaneous-Register-5?lang=en#reg_aarch32_erxmisc5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-15-ERXMISC5--Selected-Error-Record-Miscellaneous-Register-5?lang=en#reg_aarch32_erxmisc5">ERXMISC5</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-16-ERXMISC6--Selected-Error-Record-Miscellaneous-Register-6?lang=en#reg_aarch32_erxmisc6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-16-ERXMISC6--Selected-Error-Record-Miscellaneous-Register-6?lang=en#reg_aarch32_erxmisc6">ERXMISC6</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-17-ERXMISC7--Selected-Error-Record-Miscellaneous-Register-7?lang=en#reg_aarch32_erxmisc7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-17-ERXMISC7--Selected-Error-Record-Miscellaneous-Register-7?lang=en#reg_aarch32_erxmisc7">ERXMISC7</a>.

| **TERR** | **Meaning**                                                                    |
|----------|--------------------------------------------------------------------------------|
| `'0'`    | This control does not cause any instructions to be trapped.                    |
| `'1'`    | Accesses to the specified registers from EL1 generate a Trap exception to EL2. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hcr2_fieldset_0_terr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[3:2\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_hcr2_fieldset_0_id">ID, bit \[1\]</span>  
Stage 2 Instruction access cacheability disable. For the Non-secure PL1&0 translation regime, when <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.VM==1, this control forces all stage 2 translations for instruction accesses to Normal memory to be Non-cacheable.

| **ID** | **Meaning**                                                                                                                                 |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | This control has no effect on stage 2 of the Non-secure PL1&0 translation regime.                                                           |
| `'1'`  | For the Non-secure PL1&0 translation regime, forces all stage 2 translations for instruction accesses to Normal memory to be Non-cacheable. |

This bit has no effect on the EL2 translation regime.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_hcr2_fieldset_0_cd">CD, bit \[0\]</span>  
Stage 2 Data access cacheability disable. When <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.VM==1, this forces all stage 2 translations for data accesses and translation table walks to Normal memory to be Non-cacheable for the Non-secure PL1&0 translation regime.

| **CD** | **Meaning**                                                                                                                                                      |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | This control has no effect on stage 2 of the Non-secure PL1&0 translation regime for data accesses and translation table walks.                                  |
| `'1'`  | For the Non-secure PL1&0 translation regime, forces all stage 2 translations for data accesses and translation table walks to Normal memory to be Non-cacheable. |

This bit has no effect on the EL2 translation regime.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing HCR2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0001'` | `'0001'` | `'100'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadHCR2();
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            R(t) = DirectReadHCR2();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0001'` | `'0001'` | `'100'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteHCR2(R(t));
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            DirectWriteHCR2(R(t));
        end;
    end;
