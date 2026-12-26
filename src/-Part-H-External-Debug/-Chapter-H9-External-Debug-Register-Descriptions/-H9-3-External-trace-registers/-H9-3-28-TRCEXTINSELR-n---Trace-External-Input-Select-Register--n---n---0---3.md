##### ​H9.3.28
TRCEXTINSELR<n>, Trace External Input Select Register
<n>, n = 0 - 3

##### H9.3.28 TRCEXTINSELR\<n\>, Trace External Input Select Register \<n\>, n = 0 - 3

The TRCEXTINSELR\<n\> characteristics are:

Purpose  
Use this to set, or read, which External Inputs are resources to the trace unit.

The name TRCEXTINSELR is an alias of TRCEXTINSELR0.

<!-- -->

Configuration  
External register TRCEXTINSELR\<n\> bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-30-TRCEXTINSELR-n---Trace-External-Input-Select-Register--n---n---0---3?lang=en#reg_aarch64_trcextinselrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-30-TRCEXTINSELR-n---Trace-External-Input-Select-Register--n---n---0---3?lang=en#reg_aarch64_trcextinselrn">TRCEXTINSELR&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCEXTINSELR\<n\> are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCEXTINSELR\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_trcextinselr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a416?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a416" />

</div>

<span id="field_ext_trcextinselr_fieldset_0_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcextinselr_fieldset_0_evtcount">evtCount, bits \[15:0\]</span>  
PMU event to select.

Software must program this field with a PMU event that is supported by the PE being programmed.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3p8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3p8">FEAT_PMUv3p8</a> is implemented and this field is programmed to an event that is reserved or not supported by the PE, Arm recommends that the External Input Selector is not active and the value returned by a direct or external read of this field is the value written to the field.

Otherwise, if evtCount is programmed to a PMU event that is reserved or not supported by the PE, the behavior depends on the value written:

- For the range `0x0000` to `0x003F`, the External Input Selector is not active, and the value returned by a direct or external read of this field is the value written to the field.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pmuv3p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pmuv3p1">FEAT_PMUv3p1</a> is implemented, for the range `0x4000` to `0x403F`, Arm recommends that the External Input Selector is not active and the value returned by a direct or external read of this field is the value written to the field.
- For other values, it is <span class="small">UNPREDICTABLE</span> whether the External Input Selector is active and the value returned by a direct or external read of this field is <span class="small">UNKNOWN</span>.

<span class="small">UNPREDICTABLE</span> means the PMU event must not expose privileged information.

Arm recommends that the behavior across a family of implementations is defined such that if a given implementation does not include a PMU event from a set of common <span class="small">IMPLEMENTATION DEFINED</span> PMU events, then the External Input Selector is not active and the value read back on evtCount is the value written.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCEXTINSELR\<n\>

Must be programmed if any of the following is true: <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0000'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.EXTIN\[n\] == 1.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCEXTINSELR\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance**      |
|---------------|--------------------|-------------------|
| ETE           | `0x120` + (4 \* n) | TRCEXTINSELR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n \>= NUM_TRACE_EXTERNAL_INPUT_SELECTOR_RESOURCES, accesses to this register are <span class="small">RES0</span>.
- Otherwise, accesses to this register are RW.
