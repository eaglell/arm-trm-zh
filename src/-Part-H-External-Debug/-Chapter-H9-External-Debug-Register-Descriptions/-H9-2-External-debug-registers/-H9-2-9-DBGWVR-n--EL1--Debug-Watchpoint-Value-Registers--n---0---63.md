##### ​H9.2.9
DBGWVR<n>_EL1, Debug Watchpoint Value Registers, n = 0 -
63

##### H9.2.9 DBGWVR\<n\>\_EL1, Debug Watchpoint Value Registers, n = 0 - 63

The DBGWVR\<n\>\_EL1 characteristics are:

Purpose  
Holds a data address value for use in watchpoint matching. Forms watchpoint n together with control register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-8-DBGWCR-n--EL1--Debug-Watchpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgwcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-8-DBGWCR-n--EL1--Debug-Watchpoint-Control-Registers--n---0---63?lang=en#reg_ext_dbgwcrn_el1">DBGWCR&lt;n&gt;_EL1</a>.

<!-- -->

Configuration  
External register DBGWVR\<n\>\_EL1 bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-12-DBGWVR-n--EL1--Debug-Watchpoint-Value-Registers--n---0---63?lang=en#reg_aarch64_dbgwvrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-12-DBGWVR-n--EL1--Debug-Watchpoint-Value-Registers--n---0---63?lang=en#reg_aarch64_dbgwvrn_el1">DBGWVR&lt;n&gt;_EL1[63:0]</a>.

External register DBGWVR\<n\>\_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-28-DBGWVR-n---Debug-Watchpoint-Value-Registers--n---0---15?lang=en#reg_aarch32_dbgwvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-28-DBGWVR-n---Debug-Watchpoint-Value-Registers--n---0---15?lang=en#reg_aarch32_dbgwvrn">DBGWVR&lt;n&gt;[31:0]</a>.

DBGWVR\<n\>\_EL1 is in the Core power domain.

If watchpoint n is not implemented, then accesses to this register are:

- When `IsCorePowered()` && !`DoubleLockStatus()` && !`OSLockStatus()` && `AllowExternalDebugAccess()`, <span class="small">RES0</span>.
- Otherwise, a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of <span class="small">RES0</span> or ERROR.

<!-- -->

Attributes  
DBGWVR\<n\>\_EL1 is a 64-bit register.

###### Field descriptions

<div id="ext_dbgwvr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a99d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a99d" />

</div>

<span id="field_ext_dbgwvr_el1_fieldset_0_ress14_8">RESS\[14:8\], bits \[63:57\]</span>  
Reserved, Sign extended. Hardware and software must treat this field as <span class="small">RES0</span> if the most significant bit of VA is 0 or <span class="small">RES0</span>, and as <span class="small">RES1</span> if the most significant bit of VA is 1.

Hardware always ignores the value of these bits and it is <span class="small">IMPLEMENTATION DEFINED</span> whether:

- The bits are hardwired to a copy of the most significant bit of VA, meaning writes to these bits are ignored, and reads to the bits always return the hardwired value.
- The value in those bits can be written, and reads will return the last value written. The value held in those bits is ignored by hardware.

<!-- -->

<span id="fieldset_ext_dbgwvr_el1_fieldset_0_conditional">Bits \[56:53\]</span>  
When FEAT_LVA3 is implemented:  
<span id="field_ext_dbgwvr_el1_fieldset_0_conditional_56_53_when_feat_lva3_is_implemented__va56_53">VA\[56:53\], bits \[56:53\]</span>  
Extension to VA\[48:2\]. For more information, see VA\[48:2\].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Otherwise:  
<span id="field_ext_dbgwvr_el1_fieldset_0_conditional_56_53_otherwise__ress7_4">RESS\[7:4\], bits \[56:53\]</span>  
Extension to RESS\[14:8\]. For more information, see RESS\[14:8\].

<!-- -->

<span id="fieldset_ext_DBGWVR_EL1_fieldset_0_conditional">Bits \[52:49\]</span>  
When FEAT_LVA is implemented:  
<span id="field_ext_dbgwvr_el1_fieldset_0_conditional_52_49_when_feat_lva_is_implemented__va52_49">VA\[52:49\], bits \[52:49\]</span>  
Extension to VA\[48:2\]. For more information, see VA\[48:2\].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Otherwise:  
<span id="field_ext_dbgwvr_el1_fieldset_0_conditional_52_49_otherwise__ress3_0">RESS\[3:0\], bits \[52:49\]</span>  
Extension to RESS\[14:8\]. For more information, see RESS\[14:8\].

<!-- -->

<span id="field_ext_dbgwvr_el1_fieldset_0_va48_2">VA\[48:2\], bits \[48:2\]</span>  
Bits\[48:2\] of the address value for comparison.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3">FEAT_LVA3</a> is implemented, (VA\[56:53\]:VA\[52:49\]) forms the upper part of the address value. If FEAT_LVA3 is not implemented, bits VA\[56:53\] are part of the RESS field.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a> is implemented, VA\[52:49\] forms the upper part of the address value. If FEAT_LVA is not implemented, bits \[52:49\] are part of the RESS field.

Arm deprecates setting <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-9-DBGWVR-n--EL1--Debug-Watchpoint-Value-Registers--n---0---63?lang=en#reg_ext_dbgwvrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-9-DBGWVR-n--EL1--Debug-Watchpoint-Value-Registers--n---0---63?lang=en#reg_ext_dbgwvrn_el1">DBGWVR&lt;n&gt;_EL1</a>\[2\] == 1.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_dbgwvr_el1_fieldset_0_reserved">Bits \[1:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing DBGWVR\<n\>\_EL1

DBGWVR\<n\>\_EL1 can be accessed through the external debug interface:

| **Component** | **Offset**          | **Instance**     | **Range** |
|---------------|---------------------|------------------|-----------|
| Debug         | `0x800` + (16 \* n) | DBGWVR\<n\>\_EL1 | 63:0      |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalDebugAccess(addrdesc), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
