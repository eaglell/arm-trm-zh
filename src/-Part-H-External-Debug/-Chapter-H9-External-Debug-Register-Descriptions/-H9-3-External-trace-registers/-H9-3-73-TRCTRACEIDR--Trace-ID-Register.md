##### ​H9.3.73
TRCTRACEIDR, Trace ID Register

##### H9.3.73 TRCTRACEIDR, Trace ID Register

The TRCTRACEIDR characteristics are:

Purpose  
Sets the trace ID for instruction trace.

<!-- -->

Configuration  
External register TRCTRACEIDR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-64-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_aarch64_trctraceidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-64-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_aarch64_trctraceidr">TRCTRACEIDR[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCTRACEIDR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCTRACEIDR is a 32-bit register.

###### Field descriptions

<div id="ext_trctraceidr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3fb?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3fb" />

</div>

<span id="field_ext_trctraceidr_fieldset_0_reserved">Bits \[31:7\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trctraceidr_fieldset_0_traceid">TRACEID, bits \[6:0\]</span>  
Trace ID field. Sets the trace ID value for instruction trace. The width of the field is indicated by the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-38-TRCIDR5--Trace-ID-Register-5?lang=en#reg_ext_trcidr5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-38-TRCIDR5--Trace-ID-Register-5?lang=en#reg_ext_trcidr5">TRCIDR5</a>.TRACEIDSIZE. Unimplemented bits are <span class="small">RES0</span>.

If an implementation supports AMBA ATB, then:

- The width of the field is 7 bits.
- Writing a reserved trace ID value does not affect behavior of the trace unit but it might cause <span class="small">UNPREDICTABLE</span> behavior of the trace capture infrastructure.

See the AMBA ATB Protocol Specification for information about which ATID values are reserved.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCTRACEIDR

Must be programmed if implemented.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCTRACEIDR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x040`    | TRCTRACEIDR  |

Accessible as follows:

- When OSLockStatus(), or !IsTraceCorePowered(), or !AllowExternalTraceAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
