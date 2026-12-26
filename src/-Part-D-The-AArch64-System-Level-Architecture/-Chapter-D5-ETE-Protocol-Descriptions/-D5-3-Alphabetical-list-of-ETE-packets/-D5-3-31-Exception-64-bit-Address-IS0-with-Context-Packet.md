##### ​D5.3.31 Exception 64-bit Address IS0 with
Context Packet

##### D5.3.31 Exception 64-bit Address IS0 with Context Packet

Purpose  
Indicates that an exception has occurred.

Configurations  
All.

###### Packet Layout - Variant 1

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-40 Exception 64-bit Address IS0 with Context Packet (1)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b11d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b11d" alt="Exception 64-bit Address IS0 with Context Packet (1)" />

</div>

###### Packet Layout - Variant 2

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-41 Exception 64-bit Address IS0 with Context Packet (2)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bbf?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bbf" alt="Exception 64-bit Address IS0 with Context Packet (2)" />

</div>

###### Packet Layout - Variant 3

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-42 Exception 64-bit Address IS0 with Context Packet (3)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89caf?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89caf" alt="Exception 64-bit Address IS0 with Context Packet (3)" />

</div>

###### Packet Layout - Variant 4

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-43 Exception 64-bit Address IS0 with Context Packet (4)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a189?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a189" alt="Exception 64-bit Address IS0 with Context Packet (4)" />

</div>

###### Field descriptions

A  
Preferred Exception Return address.

Preferred Exception Return address bits\[1:0\] always have the value `0b00`.

The address is compressed relative to address history buffer entry 0.

The encoding for this field is Bit replacement.

CONTEXTID  
Context identifier.

When this field is not output, the Context identifier is the same as the most recently output Context identifier.

If Context identifier tracing is disabled, then one of the following must occur:

- This field is not traced.

- This field contains a value of zero.

The encoding for this field is POD.

See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-11-Trace-unit-features?lang=en#ete_context_identifier_tracing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-11-Trace-unit-features?lang=en#ete_context_identifier_tracing">Context identifier tracing</a>.

E  
Identifies the elements that are indicated by this packet.

The encoding for this field is POD.

<div>

<table>
<thead>
<tr class="header">
<th>E</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b01</code></td>
<td><ol type="1">
<li><p><em>Context element</em>.</p></li>
<li><p><em>Exception element</em> (TYPE, ADDRESS).</p></li>
</ol></td>
</tr>
<tr class="even">
<td><code>0b10</code></td>
<td><ol type="1">
<li><p><em>Target Address element</em> (ADDRESS).</p></li>
<li><p><em>Context element</em>.</p></li>
<li><p><em>Exception element</em> (TYPE, ADDRESS).</p></li>
</ol></td>
</tr>
</tbody>
</table>

</div>

All other values are reserved. Reserved values might be defined in a future version of the architecture.

EL  
Exception level at the Preferred Exception Return address.

The encoding for this field is POD.

<div>

| EL     | Description |
|--------|-------------|
| `0b00` | EL0.        |
| `0b01` | EL1.        |
| `0b10` | EL2.        |
| `0b11` | EL3.        |

</div>

NS  
Security state.

With the NSE bit, indicates the Security state associated with the address.

The encoding for this field is POD.

<div>

| NSE   | NS    | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------|-------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0b0` | `0b0` | Secure state. This value is defined only if Secure state is implemented, and reserved otherwise.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `0b0` | `0b1` | Non-secure state.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `0b1` | `0b0` | Root state. This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, and reserved otherwise.  |
| `0b1` | `0b1` | Realm state. This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, and reserved otherwise. |

</div>

NSE  
Security state, for more information see the NS field.

The encoding for this field is POD.

SF  
AArch64 state.

The encoding for this field is POD.

<div>

| SF    | Description                 |
|-------|-----------------------------|
| `0b0` | The PE is in AArch32 state. |
| `0b1` | The PE is in AArch64 state. |

</div>

TYPE  
The exception type.

The encoding for this field is POD.

<div>

| TYPE      | Description                                          |
|-----------|------------------------------------------------------|
| `0b00000` | PE Reset, also see PE Reset Packet.                  |
| `0b00001` | Debug halt.                                          |
| `0b00010` | Call.                                                |
| `0b00011` | Trap.                                                |
| `0b00100` | System Error.                                        |
| `0b00110` | Inst debug.                                          |
| `0b00111` | Data debug.                                          |
| `0b01010` | Alignment.                                           |
| `0b01011` | Inst Fault.                                          |
| `0b01100` | Data Fault.                                          |
| `0b01110` | IRQ.                                                 |
| `0b01111` | FIQ.                                                 |
| `0b10000` | <span class="small">IMPLEMENTATION DEFINED</span> 0. |
| `0b10001` | <span class="small">IMPLEMENTATION DEFINED</span> 1. |
| `0b10010` | <span class="small">IMPLEMENTATION DEFINED</span> 2. |
| `0b10011` | <span class="small">IMPLEMENTATION DEFINED</span> 3. |
| `0b10100` | <span class="small">IMPLEMENTATION DEFINED</span> 4. |
| `0b10101` | <span class="small">IMPLEMENTATION DEFINED</span> 5. |
| `0b10110` | <span class="small">IMPLEMENTATION DEFINED</span> 6. |
| `0b10111` | <span class="small">IMPLEMENTATION DEFINED</span> 7. |
| `0b11000` | Reserved.                                            |

</div>

All other values are reserved. Reserved values might be defined in a future version of the architecture.

VMID  
Virtual context identifier.

When this field is not output, the Virtual context identifier is the same as the most recently output Virtual context identifier.

If Virtual context identifier tracing is disabled, then one of the following must occur:

- This field is not traced.

- This field contains a value of zero.

The encoding for this field is POD.

See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-11-Trace-unit-features?lang=en#ete_virtual_context_identifier_tracing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-11-Trace-unit-features?lang=en#ete_virtual_context_identifier_tracing">Virtual context identifier tracing</a>.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_exceptionpacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_exceptionpacket">Parse_ExceptionPacket()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression">Address compression</a>.

For more information about the encoding of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-1-About-the-ETE-protocol/-D5-1-1-Encoding-schemes?lang=en#ete_instruction_set_encoding" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-1-About-the-ETE-protocol/-D5-1-1-Encoding-schemes?lang=en#ete_instruction_set_encoding">Instruction set encoding</a>.
