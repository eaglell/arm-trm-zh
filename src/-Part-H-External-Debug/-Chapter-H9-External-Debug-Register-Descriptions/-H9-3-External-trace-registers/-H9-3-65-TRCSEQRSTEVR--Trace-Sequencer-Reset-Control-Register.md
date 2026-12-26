##### ​H9.3.65
TRCSEQRSTEVR, Trace Sequencer Reset Control Register

##### H9.3.65 TRCSEQRSTEVR, Trace Sequencer Reset Control Register

The TRCSEQRSTEVR characteristics are:

Purpose  
Moves the Sequencer to state 0 when a programmed resource event occurs.

<!-- -->

Configuration  
External register TRCSEQRSTEVR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-56-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_aarch64_trcseqrstevr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-56-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_aarch64_trcseqrstevr">TRCSEQRSTEVR[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and TRCIDR5.NUMSEQSTATE != `'000'`. Otherwise, direct accesses to TRCSEQRSTEVR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCSEQRSTEVR is a 32-bit register.

###### Field descriptions

<div id="ext_trcseqrstevr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b43?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b43" />

</div>

<span id="field_ext_trcseqrstevr_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcseqrstevr_fieldset_0_rst_type">RST_TYPE, bit \[7\]</span>  
Reset field. Selects an event that causes the Sequencer to move to state 0.

Chooses the type of Resource Selector.

<table>
<thead>
<tr class="header">
<th><strong>RST_TYPE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>A single Resource Selector.</p>
<p>TRCSEQRSTEVR.RST_SEL[4:0] selects the single Resource Selector, from 0-31, used to activate the resource event.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>A Boolean-combined pair of Resource Selectors.</p>
<p>TRCSEQRSTEVR.RST_SEL[3:0] selects the Resource Selector pair, from 0-15, that has a Boolean function that is applied to it whose output is used to activate the resource event. TRCSEQRSTEVR.RST_SEL[4] is <span class="small">RES0</span>.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_TRCSEQRSTEVR_fieldset_0_Reserved">Bits \[6:5\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcseqrstevr_fieldset_0_rst_sel">RST_SEL, bits \[4:0\]</span>  
Reset field. Selects an event that causes the Sequencer to move to state 0.

Defines the selected Resource Selector or pair of Resource Selectors. TRCSEQRSTEVR.RST_TYPE controls whether TRCSEQRSTEVR.RST_SEL is the index of a single Resource Selector, or the index of a pair of Resource Selectors.

If an unimplemented Resource Selector is selected using this field, the behavior of the resource event is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

If an unimplemented Resource Selector is selected using this field, the value returned on a direct read of this field is <span class="small">UNKNOWN</span>.

Selecting Resource Selector pair 0 using this field is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCSEQRSTEVR

Must be programmed if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0010'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.SEQUENCER != `'0000'`.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCSEQRSTEVR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x118`    | TRCSEQRSTEVR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
