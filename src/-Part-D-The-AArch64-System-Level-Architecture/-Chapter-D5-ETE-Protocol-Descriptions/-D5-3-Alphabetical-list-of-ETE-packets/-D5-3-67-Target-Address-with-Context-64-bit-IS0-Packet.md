##### ​D5.3.67 Target Address with Context 64-bit
IS0 Packet

##### D5.3.67 Target Address with Context 64-bit IS0 Packet

Purpose  
Indicates a *Target Address element* and a *Context element*.

Configurations  
All.

###### Packet Layout - Variant 1

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-89 Target Address with Context 64-bit IS0 Packet (1)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89913?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89913" alt="Target Address with Context 64-bit IS0 Packet (1)" />

</div>

###### Packet Layout - Variant 2

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-90 Target Address with Context 64-bit IS0 Packet (2)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a679?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a679" alt="Target Address with Context 64-bit IS0 Packet (2)" />

</div>

###### Packet Layout - Variant 3

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-91 Target Address with Context 64-bit IS0 Packet (3)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0f4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0f4" alt="Target Address with Context 64-bit IS0 Packet (3)" />

</div>

###### Packet Layout - Variant 4

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-92 Target Address with Context 64-bit IS0 Packet (4)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa44?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa44" alt="Target Address with Context 64-bit IS0 Packet (4)" />

</div>

###### Field descriptions

A  
Instruction virtual address.

Instruction virtual address bits\[1:0\] always have the value `0b00`.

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

EL  
Exception level at this address.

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

VMID  
Virtual context identifier.

When this field is not output, the Virtual context identifier is the same as the most recently output Virtual context identifier.

If Virtual context identifier tracing is disabled, then one of the following must occur:

- This field is not traced.

- This field contains a value of zero.

The encoding for this field is POD.

See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-11-Trace-unit-features?lang=en#ete_virtual_context_identifier_tracing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-11-Trace-unit-features?lang=en#ete_virtual_context_identifier_tracing">Virtual context identifier tracing</a>.

###### Element sequence

This packet encodes the following sequence:

1.  *Target Address element*.

2.  *Context element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_targetaddresspacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_targetaddresspacket">Parse_TargetAddressPacket()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression">Address compression</a>.

For more information about the encoding of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-1-About-the-ETE-protocol/-D5-1-1-Encoding-schemes?lang=en#ete_instruction_set_encoding" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-1-About-the-ETE-protocol/-D5-1-1-Encoding-schemes?lang=en#ete_instruction_set_encoding">Instruction set encoding</a>.
