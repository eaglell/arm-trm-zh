##### ​H9.3.66
TRCSEQSTR, Trace Sequencer State Register

##### H9.3.66 TRCSEQSTR, Trace Sequencer State Register

The TRCSEQSTR characteristics are:

Purpose  
Use this to set, or read, the Sequencer state.

<!-- -->

Configuration  
External register TRCSEQSTR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-57-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_aarch64_trcseqstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-57-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_aarch64_trcseqstr">TRCSEQSTR[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and TRCIDR5.NUMSEQSTATE != `'000'`. Otherwise, direct accesses to TRCSEQSTR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCSEQSTR is a 32-bit register.

###### Field descriptions

<div id="ext_trcseqstr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a877?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a877" />

</div>

<span id="field_ext_trcseqstr_fieldset_0_reserved">Bits \[31:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcseqstr_fieldset_0_state">STATE, bits \[1:0\]</span>  
Set or returns the state of the Sequencer.

| **STATE** | **Meaning** |
|-----------|-------------|
| `'00'`    | State 0.    |
| `'01'`    | State 1.    |
| `'10'`    | State 2.    |
| `'11'`    | State 3.    |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCSEQSTR

Must be programmed if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0010'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.SEQUENCER != `'0000'`.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

Reads from this register might return an <span class="small">UNKNOWN</span> value if the trace unit is not in either of the Idle or Stable states.

TRCSEQSTR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x11C`    | TRCSEQSTR    |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
