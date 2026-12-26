##### ​H9.3.16
TRCCNTCTLR<n>, Trace Counter Control Register <n>, n
= 0 - 3

##### H9.3.16 TRCCNTCTLR\<n\>, Trace Counter Control Register \<n\>, n = 0 - 3

The TRCCNTCTLR\<n\> characteristics are:

Purpose  
Controls the operation of Counter \<n\>.

<!-- -->

Configuration  
External register TRCCNTCTLR\<n\> bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-22-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_aarch64_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-22-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_aarch64_trccntctlrn">TRCCNTCTLR&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCNTCTLR\<n\> are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCNTCTLR\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_trccntctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89976?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89976" />

</div>

<span id="field_ext_trccntctlr_fieldset_0_reserved">Bits \[31:18\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trccntctlr_fieldset_0_cntchain">CNTCHAIN, bit \[17\]</span>  
<span id="field_ext_trccntctlr_fieldset_0_cntchain_cntchain">When n is odd:</span>  
For TRCCNTCTLR3 and TRCCNTCTLR1, this field controls whether the Counter decrements when a reload event occurs for Counter \<n-1\>.

| **CNTCHAIN** | **Meaning**                                                                                                                                                    |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`        | The Counter does not decrement when a reload event for Counter \<n-1\> occurs.                                                                                 |
| `'1'`        | Counter \<n\> decrements when a reload event for Counter \<n-1\> occurs. This concatenates Counter \<n\> and Counter \<n-1\>, to provide a larger count value. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trccntctlr_fieldset_0_cntchain_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trccntctlr_fieldset_0_rldself">RLDSELF, bit \[16\]</span>  
Controls whether a reload event occurs for the Counter, when the Counter reaches zero.

<table>
<thead>
<tr class="header">
<th><strong>RLDSELF</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Normal mode.</p>
<p>The Counter is in Normal mode.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Self-reload mode.</p>
<p>The Counter is in Self-reload mode.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_trccntctlr_fieldset_0_rldevent_type">RLDEVENT_TYPE, bit \[15\]</span>  
Selects an event, that when it occurs causes a reload event for Counter \<n\>

Chooses the type of Resource Selector.

<table>
<thead>
<tr class="header">
<th><strong>RLDEVENT_TYPE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>A single Resource Selector.</p>
<p>TRCCNTCTLR&lt;n&gt;.RLDEVENT_SEL[4:0] selects the single Resource Selector, from 0-31, used to activate the resource event.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>A Boolean-combined pair of Resource Selectors.</p>
<p>TRCCNTCTLR&lt;n&gt;.RLDEVENT_SEL[3:0] selects the Resource Selector pair, from 0-15, that has a Boolean function that is applied to it whose output is used to activate the resource event. TRCCNTCTLR&lt;n&gt;.RLDEVENT_SEL[4] is <span class="small">RES0</span>.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_TRCCNTCTLR_fieldset_0_Reserved">Bits \[14:13\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trccntctlr_fieldset_0_rldevent_sel">RLDEVENT_SEL, bits \[12:8\]</span>  
Selects an event, that when it occurs causes a reload event for Counter \<n\>

Defines the selected Resource Selector or pair of Resource Selectors. TRCCNTCTLR\<n\>.RLDEVENT_TYPE controls whether TRCCNTCTLR\<n\>.RLDEVENT_SEL is the index of a single Resource Selector, or the index of a pair of Resource Selectors.

If an unimplemented Resource Selector is selected using this field, the behavior of the resource event is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

If an unimplemented Resource Selector is selected using this field, the value returned on a direct read of this field is <span class="small">UNKNOWN</span>.

Selecting Resource Selector pair 0 using this field is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_trccntctlr_fieldset_0_cntevent_type">CNTEVENT_TYPE, bit \[7\]</span>  
Selects an event, that when it occurs causes Counter \<n\> to decrement.

Chooses the type of Resource Selector.

<table>
<thead>
<tr class="header">
<th><strong>CNTEVENT_TYPE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>A single Resource Selector.</p>
<p>TRCCNTCTLR&lt;n&gt;.CNTEVENT_SEL[4:0] selects the single Resource Selector, from 0-31, used to activate the resource event.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>A Boolean-combined pair of Resource Selectors.</p>
<p>TRCCNTCTLR&lt;n&gt;.CNTEVENT_SEL[3:0] selects the Resource Selector pair, from 0-15, that has a Boolean function that is applied to it whose output is used to activate the resource event. TRCCNTCTLR&lt;n&gt;.CNTEVENT_SEL[4] is <span class="small">RES0</span>.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[6:5\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trccntctlr_fieldset_0_cntevent_sel">CNTEVENT_SEL, bits \[4:0\]</span>  
Selects an event, that when it occurs causes Counter \<n\> to decrement.

Defines the selected Resource Selector or pair of Resource Selectors. TRCCNTCTLR\<n\>.CNTEVENT_TYPE controls whether TRCCNTCTLR\<n\>.CNTEVENT_SEL is the index of a single Resource Selector, or the index of a pair of Resource Selectors.

If an unimplemented Resource Selector is selected using this field, the behavior of the resource event is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

If an unimplemented Resource Selector is selected using this field, the value returned on a direct read of this field is <span class="small">UNKNOWN</span>.

Selecting Resource Selector pair 0 using this field is <span class="small">UNPREDICTABLE</span>, and the resource event might fire or might not fire when the resources are not in the Paused state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCCNTCTLR\<n\>

Must be programmed if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0010'` and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-62-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_ext_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.COUNTERS\[n\] == 1.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCCNTCTLR\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance**    |
|---------------|--------------------|-----------------|
| ETE           | `0x150` + (4 \* n) | TRCCNTCTLR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n \>= NUM_TRACE_COUNTERS, accesses to this register are <span class="small">RES0</span>.
- Otherwise, accesses to this register are RW.
