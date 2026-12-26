##### ​H9.3.17
TRCCNTRLDVR<n>, Trace Counter Reload Value Register
<n>, n = 0 - 3

##### H9.3.17 TRCCNTRLDVR\<n\>, Trace Counter Reload Value Register \<n\>, n = 0 - 3

The TRCCNTRLDVR\<n\> characteristics are:

Purpose  
This sets or returns the reload count value for Counter \<n\>.

<!-- -->

Configuration  
External register TRCCNTRLDVR\<n\> bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-23-TRCCNTRLDVR-n---Trace-Counter-Reload-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntrldvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-23-TRCCNTRLDVR-n---Trace-Counter-Reload-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntrldvrn">TRCCNTRLDVR&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCNTRLDVR\<n\> are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCNTRLDVR\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_trccntrldvr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad55?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad55" />

</div>

<span id="field_ext_trccntrldvr_fieldset_0_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trccntrldvr_fieldset_0_value">VALUE, bits \[15:0\]</span>  
Contains the reload value for Counter \<n\>. When a reload event occurs for Counter \<n\> then the trace unit copies the VALUE\<n\> field into Counter \<n\>.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCCNTRLDVR\<n\>

Must be programmed if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0010'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.COUNTERS\[n\] == 1.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCCNTRLDVR\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance**     |
|---------------|--------------------|------------------|
| ETE           | `0x140` + (4 \* n) | TRCCNTRLDVR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n \>= NUM_TRACE_COUNTERS, accesses to this register are <span class="small">RES0</span>.
- Otherwise, accesses to this register are RW.
