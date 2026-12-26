##### ​H9.2.3
DBGBVR<n>_EL1, Debug Breakpoint Value Registers, n = 0 -
63

##### H9.2.3 DBGBVR\<n\>\_EL1, Debug Breakpoint Value Registers, n = 0 - 63

The DBGBVR\<n\>\_EL1 characteristics are:

Purpose  
Holds a virtual address, or a VMID and/or a context ID, for use in breakpoint matching. Forms breakpoint n together with control register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1">DBGBCR&lt;n&gt;_EL1</a>.

<!-- -->

Configuration  
External register DBGBVR\<n\>\_EL1 bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-3-DBGBVR-n--EL1--Debug-Breakpoint-Value-Registers--n---0---63?lang=en#reg_aarch64_dbgbvrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-3-DBGBVR-n--EL1--Debug-Breakpoint-Value-Registers--n---0---63?lang=en#reg_aarch64_dbgbvrn_el1">DBGBVR&lt;n&gt;_EL1[63:0]</a>.

External register DBGBVR\<n\>\_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-3-DBGBVR-n---Debug-Breakpoint-Value-Registers--n---0---15?lang=en#reg_aarch32_dbgbvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-3-DBGBVR-n---Debug-Breakpoint-Value-Registers--n---0---15?lang=en#reg_aarch32_dbgbvrn">DBGBVR&lt;n&gt;[31:0]</a>.

External register DBGBVR\<n\>\_EL1 bits \[63:32\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-4-DBGBXVR-n---Debug-Breakpoint-Extended-Value-Registers--n---0---15?lang=en#reg_aarch32_dbgbxvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-4-DBGBXVR-n---Debug-Breakpoint-Extended-Value-Registers--n---0---15?lang=en#reg_aarch32_dbgbxvrn">DBGBXVR&lt;n&gt;[31:0]</a>.

DBGBVR\<n\>\_EL1 is in the Core power domain.

How this register is interpreted depends on the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1">DBGBCR&lt;n&gt;_EL1</a>.BT.

- When <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1">DBGBCR&lt;n&gt;_EL1</a>.BT is `'000x'` or `'010x'`, this register holds a virtual address.
- When <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1">DBGBCR&lt;n&gt;_EL1</a>.BT is `'001x'`, `'011x'`, or `'110x'`, this register holds a Context ID.
- When <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1">DBGBCR&lt;n&gt;_EL1</a>.BT is `'100x'`, this register holds a VMID.
- When <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1">DBGBCR&lt;n&gt;_EL1</a>.BT is `'101x'`, this register holds a VMID and a Context ID.
- When <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1">DBGBCR&lt;n&gt;_EL1</a>.BT is `'111x'`, this register holds two Context ID values.

For other values of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgbcrn_el1">DBGBCR&lt;n&gt;_EL1</a>.BT, this register is <span class="small">RES0</span>.

If breakpoint n is not implemented, then accesses to this register are:

- <span class="small">RES0</span> when `IsCorePowered()` && !`DoubleLockStatus()` && !`OSLockStatus()` && `AllowExternalDebugAccess()`.
- A <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of <span class="small">RES0</span> or ERROR otherwise.

<!-- -->

Attributes  
DBGBVR\<n\>\_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_ext_dbgbvr_el1_fieldset_0">When DBGBCR\<n\>\_EL1.BT IN {`'000x'`} or ((FEAT_BWE is implemented or EL1 is using AArch32) and DBGBCR\<n\>\_EL1.BT IN {`'010x'`}):</span>  
<div id="ext_dbgbvr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d5f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d5f" />

</div>

<span id="field_ext_dbgbvr_el1_fieldset_0_ress14_8">RESS\[14:8\], bits \[63:57\]</span>  
Reserved, Sign extended. Software must treat this field as <span class="small">RES0</span> if the most significant bit of VA is 0 or <span class="small">RES0</span>, and as <span class="small">RES1</span> if the most significant bit of VA is 1.

Hardware always ignores the value of these bits and it is <span class="small">IMPLEMENTATION DEFINED</span> whether:

- The bits are hardwired to a copy of the most significant bit of VA, meaning writes to these bits are ignored, and reads to the bits always return the hardwired value.
- The value in those bits can be written, and reads will return the last value written. The value held in those bits is ignored by hardware.

<span id="fieldset_ext_dbgbvr_el1_fieldset_0_conditional">Bits \[56:53\]</span>  
When FEAT_LVA3 is implemented:  
<span id="field_ext_dbgbvr_el1_fieldset_0_conditional_56_53_when_feat_lva3_is_implemented__va56_53">VA\[56:53\], bits \[56:53\]</span>  
Extension to VA\[48:2\]. For more information, see VA\[48:2\].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Otherwise:  
<span id="field_ext_dbgbvr_el1_fieldset_0_conditional_56_53_otherwise__ress7_4">RESS\[7:4\], bits \[56:53\]</span>  
Extension to RESS\[14:8\]. For more information, see RESS\[14:8\].

<span id="fieldset_ext_DBGBVR_EL1_fieldset_0_conditional">Bits \[52:49\]</span>  
When FEAT_LVA is implemented:  
<span id="field_ext_dbgbvr_el1_fieldset_0_conditional_52_49_when_feat_lva_is_implemented__va52_49">VA\[52:49\], bits \[52:49\]</span>  
Extension to VA\[48:2\]. For more information, see VA\[48:2\].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Otherwise:  
<span id="field_ext_dbgbvr_el1_fieldset_0_conditional_52_49_otherwise__ress3_0">RESS\[3:0\], bits \[52:49\]</span>  
Extension to RESS\[14:8\]. For more information, see RESS\[14:8\].

<span id="field_ext_dbgbvr_el1_fieldset_0_va48_2">VA\[48:2\], bits \[48:2\]</span>  
If the address is being matched in an AArch64 stage 1 translation regime:

- This field contains bits\[48:2\] of the address for comparison.
- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3">FEAT_LVA3</a> is implemented, (VA\[56:53\]:VA\[52:49\]) forms the upper part of the address value. If FEAT_LVA3 is not implemented, bits VA\[56:53\] are part of the RESS field.
- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a> is implemented, VA\[52:49\] forms the upper part of the address value. If FEAT_LVA is not implemented, bits \[52:49\] are part of the RESS field.

If the address is being matched in an AArch32 stage 1 translation regime, the first 20 bits of this field are <span class="small">RES0</span>, and the rest of the field contains bits\[31:2\] of the address for comparison.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_dbgbvr_el1_fieldset_0_reserved">Bits \[1:0\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_dbgbvr_el1_fieldset_1">When DBGBCR\<n\>\_EL1.BT IN {`'001x'`}:</span>  
<div id="ext_dbgbvr_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a717?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a717" />

</div>

<span id="field_ext_dbgbvr_el1_fieldset_1_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_dbgbvr_el1_fieldset_1_contextid">ContextID, bits \[31:0\]</span>  
Context ID value for comparison.

The value is compared against <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a> when the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, and either:

- The PE is executing at EL2.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, the PE is executing at EL0, and EL2 is enabled in the current Security state.

Otherwise, the value is compared against the following:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr">CONTEXTIDR</a> when the PE is executing at AArch32.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1">CONTEXTIDR_EL1</a> when the PE is executing at AArch64.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_ext_dbgbvr_el1_fieldset_2">When EL2 is implemented, FEAT_Debugv8p1 is implemented, and DBGBCR\<n\>\_EL1.BT IN {`'011x'`}:</span>  
<div id="ext_dbgbvr_el1_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bed?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bed" />

</div>

<span id="field_ext_dbgbvr_el1_fieldset_2_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_dbgbvr_el1_fieldset_2_contextid">ContextID, bits \[31:0\]</span>  
Context ID value for comparison against <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1">CONTEXTIDR_EL1</a>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_ext_dbgbvr_el1_fieldset_3">When EL2 is implemented and DBGBCR\<n\>\_EL1.BT IN {`'100x'`}:</span>  
<div id="ext_dbgbvr_el1_fieldset_3_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a155?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a155" />

</div>

<span id="field_ext_dbgbvr_el1_fieldset_3_reserved">Bits \[63:48\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_ext_dbgbvr_el1_fieldset_3_vmid15_8">VMID\[15:8\], bits \[47:40\]</span>  
<span id="field_ext_dbgbvr_el1_fieldset_3_vmid15_8_vmid15_8">When FEAT_VMID16 is implemented and VTCR_EL2.VS == `'1'`:</span>  
Extension to VMID\[7:0\]. For more information, see DBGBVR\<n\>\_EL1.VMID\[7:0\].

If EL2 is using AArch32, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_dbgbvr_el1_fieldset_3_vmid15_8_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_dbgbvr_el1_fieldset_3_vmid7_0">VMID\[7:0\], bits \[39:32\]</span>  
VMID value for comparison.

The VMID is 8 bits when any of the following are true:

- EL2 is using AArch32.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.VS is 0.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16">FEAT_VMID16</a> is not implemented.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_DBGBVR_EL1_fieldset_3_Reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_dbgbvr_el1_fieldset_4">When EL2 is implemented and DBGBCR\<n\>\_EL1.BT IN {`'101x'`}:</span>  
<div id="ext_dbgbvr_el1_fieldset_4_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a187?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a187" />

</div>

<span id="field_ext_dbgbvr_el1_fieldset_4_reserved">Bits \[63:48\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_ext_dbgbvr_el1_fieldset_4_vmid15_8">VMID\[15:8\], bits \[47:40\]</span>  
<span id="field_ext_dbgbvr_el1_fieldset_4_vmid15_8_vmid15_8">When FEAT_VMID16 is implemented and VTCR_EL2.VS == `'1'`:</span>  
Extension to VMID\[7:0\]. For more information, see DBGBVR\<n\>\_EL1.VMID\[7:0\].

If EL2 is using AArch32, or if the implementation has an 8-bit VMID, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_dbgbvr_el1_fieldset_4_vmid15_8_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_dbgbvr_el1_fieldset_4_vmid7_0">VMID\[7:0\], bits \[39:32\]</span>  
VMID value for comparison.

The VMID is 8 bits when any of the following are true:

- EL2 is using AArch32.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.VS is 0.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16">FEAT_VMID16</a> is not implemented.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_dbgbvr_el1_fieldset_4_contextid">ContextID, bits \[31:0\]</span>  
Context ID value for comparison against <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1">CONTEXTIDR_EL1</a>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_ext_dbgbvr_el1_fieldset_5">When EL2 is implemented, FEAT_Debugv8p1 is implemented, and DBGBCR\<n\>\_EL1.BT IN {`'110x'`}:</span>  
<div id="ext_dbgbvr_el1_fieldset_5_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a46e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a46e" />

</div>

<span id="field_ext_dbgbvr_el1_fieldset_5_contextid2">ContextID2, bits \[63:32\]</span>  
Context ID value for comparison against <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_dbgbvr_el1_fieldset_5_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_dbgbvr_el1_fieldset_6">When EL2 is implemented, FEAT_Debugv8p1 is implemented, and DBGBCR\<n\>\_EL1.BT IN {`'111x'`}:</span>  
<div id="ext_dbgbvr_el1_fieldset_6_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a18d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a18d" />

</div>

<span id="field_ext_dbgbvr_el1_fieldset_6_contextid2">ContextID2, bits \[63:32\]</span>  
Context ID value for comparison against <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_dbgbvr_el1_fieldset_6_contextid">ContextID, bits \[31:0\]</span>  
Context ID value for comparison against <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1">CONTEXTIDR_EL1</a>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing DBGBVR\<n\>\_EL1

DBGBVR\<n\>\_EL1 can be accessed through the external debug interface:

| **Component** | **Offset**          | **Instance**     | **Range** |
|---------------|---------------------|------------------|-----------|
| Debug         | `0x400` + (16 \* n) | DBGBVR\<n\>\_EL1 | 63:0      |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalDebugAccess(addrdesc), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
