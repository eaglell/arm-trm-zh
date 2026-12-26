##### ​H9.2.50
EDVIDSR, External Debug Virtual Context Sample Register

##### H9.2.50 EDVIDSR, External Debug Virtual Context Sample Register

The EDVIDSR characteristics are:

Purpose  
Contains sampled values captured on reading <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a>\[31:0\].

<!-- -->

Configuration  
EDVIDSR is in the Core power domain.

This register is present only when FEAT_PCSRv8 is implemented and FEAT_PCSRv8p2 is not implemented. Otherwise, direct accesses to EDVIDSR are <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1">FEAT_Debugv8p1</a> is implemented, the format of this register differs depending on the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.SC2.

Implemented only if the <span class="small">OPTIONAL</span> PC Sample-based Profiling Extension is implemented in the external debug registers space.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pcsrv8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pcsrv8">FEAT_PCSRv8</a> is implemented in the external debug registers space, if EL2 is not implemented and EL3 is not implemented, it is <span class="small">IMPLEMENTATION DEFINED</span> whether EDVIDSR is implemented.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pcsrv8p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pcsrv8p2">FEAT_PCSRv8p2</a> implements the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pcsrv8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pcsrv8">FEAT_PCSRv8</a> in the Performance Monitors registers space.

<!-- -->

Attributes  
EDVIDSR is a 32-bit register.

###### Field descriptions

<span id="fieldset_ext_edvidsr_fieldset_0">When FEAT_Debugv8p1 is not implemented or EDSCR.SC2 == `'0'`:</span>  
<div id="ext_edvidsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a752?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a752" />

</div>

This format applies in all Armv8.0 implementations.

<span id="field_ext_edvidsr_fieldset_0_ns">NS, bit \[31\]</span>  
Non-secure state sample. Indicates the Security state associated with the most recent <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a> sample.

If EL3 is not implemented, this bit indicates the Effective value of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegceecb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegceecb">SCR</a>.NS.

| **NS** | **Meaning**                      |
|--------|----------------------------------|
| `'0'`  | Sample is from Secure state.     |
| `'1'`  | Sample is from Non-secure state. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_ext_edvidsr_fieldset_0_e2">E2, bit \[30\]</span>  
<span id="field_ext_edvidsr_fieldset_0_e2_e2">When EL2 is implemented:</span>  
Exception level 2 status sample. Indicates whether the most recent <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a> sample was associated with EL2.

| **E2** | **Meaning**             |
|--------|-------------------------|
| `'0'`  | Sample is not from EL2. |
| `'1'`  | Sample is from EL2.     |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edvidsr_fieldset_0_e2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_ext_edvidsr_fieldset_0_e3">E3, bit \[29\]</span>  
<span id="field_ext_edvidsr_fieldset_0_e3_e3">When EL3 is implemented and FEAT_AA64 is implemented:</span>  
Exception level 3 status sample. Indicates whether the most recent <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a> sample was associated with EL3 using AArch64.

| **E3** | **Meaning**                           |
|--------|---------------------------------------|
| `'0'`  | Sample is not from EL3 using AArch64. |
| `'1'`  | Sample is from EL3 using AArch64.     |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edvidsr_fieldset_0_e3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_edvidsr_fieldset_0_hv">HV, bit \[28\]</span>  
EDPCSRhi (<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a>\[63:32\]) valid. Indicates whether bits \[63:32\] of the most recent <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a> sample might be nonzero:

| **HV** | **Meaning**                                                      |
|--------|------------------------------------------------------------------|
| `'0'`  | Bits\[63:32\] of the most recent EDPCSR sample are zero.         |
| `'1'`  | Bits\[63:32\] of the most recent EDPCSR sample might be nonzero. |

An EDVIDSR.HV value of 1 does not mean that the value of EDPCSRhi is nonzero. An EDVIDSR.HV value of 0 is a hint that EDPCSRhi (<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a>\[63:32\]) does not need to be read.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edvidsr_fieldset_0_reserved">Bits \[27:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_ext_edvidsr_fieldset_0_vmid15_8">VMID\[15:8\], bits \[15:8\]</span>  
<span id="field_ext_edvidsr_fieldset_0_vmid15_8_vmid15_8">When FEAT_VMID16 is implemented and EL2 is implemented:</span>  
Extension to VMID\[7:0\]. For more information, see VMID\[7:0\].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edvidsr_fieldset_0_vmid15_8_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_ext_edvidsr_fieldset_0_vmid">VMID, bits \[7:0\]</span>  
<span id="field_ext_edvidsr_fieldset_0_vmid_vmid">When EL2 is implemented:</span>  
VMID sample. The VMID associated with the most recent EDPCSRlo (<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a>\[31:0\]) sample. When the most recent <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a> sample was generated:

- If any of the following apply, then this field is set to `0x00`:
  - The PE is executing in Secure state.
  - The PE is executing at EL2.
- Otherwise:
  - If EL2 is using AArch64 and either <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16">FEAT_VMID16</a> is not implemented or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.VS is 1, this field is set to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a>.VMID.
  - If EL2 is using AArch64, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_vmid16">FEAT_VMID16</a> is implemented, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.VS is 0, PMVIDSR.VMID\[7:0\] is set to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a>.VMID\[7:0\] and PMVIDSR.VMID\[15:8\] is <span class="small">RES0</span>.
  - If EL2 is using AArch32, this field is set to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr">VTTBR</a>.VMID.

Software must not rely on this field reading as zero when <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr">EDVIDSR</a>.{NS, E2} is not {`'1'`, `'0'`}.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edvidsr_fieldset_0_vmid_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edvidsr_fieldset_1">When EL2 is implemented, FEAT_Debugv8p1 is implemented, and EDSCR.SC2 == `'1'`:</span>  
<div id="ext_edvidsr_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1fb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1fb" />

</div>

<span id="field_ext_edvidsr_fieldset_1_contextidr_el2">CONTEXTIDR_EL2, bits \[31:0\]</span>  
Context ID. The value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a> that is associated with the most recent <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a> sample. When the most recent <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a> sample is generated:

- If the PE is not executing at EL3, EL2 is using AArch64, and EL2 is enabled in the current Security state, then this field is set to the Context ID sampled from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>.
- Otherwise, this field is set to an <span class="small">UNKNOWN</span> value.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing EDVIDSR

<span class="small">IMPLEMENTATION DEFINED</span> extensions to external debug might make the value of this register <span class="small">UNKNOWN</span>, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension/-H7-1-3-Permitted-behavior-that-might-make-the-PC-Sample-based-profiling-registers-UNKNOWN?lang=en#babcbgef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension/-H7-1-3-Permitted-behavior-that-might-make-the-PC-Sample-based-profiling-registers-UNKNOWN?lang=en#babcbgef">‘Permitted behavior that might make the PC Sample-based profiling registers <span class="small">UNKNOWN</span>’</a>.

EDVIDSR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0x0A8`    | EDVIDSR      |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
