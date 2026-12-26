##### ​D5.3.45 Q short address IS0 Packet

##### D5.3.45 Q short address IS0 Packet

Purpose  
Indicates that some instructions have executed with an address of the next instruction.

Configurations  
All.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-60 Q short address IS0 Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89dc1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89dc1" alt="Q short address IS0 Packet" />

</div>

###### Field descriptions

A  
Instruction virtual address.

Instruction virtual address bits\[1:0\] always have the value `0b00`.

The address is compressed relative to address history buffer entry 0.

The encoding for this field is Bit replacement.

C0  
Continuation Bit.

The encoding for this field is Unary code.

<div>

| C0    | Description                                     |
|-------|-------------------------------------------------|
| `0b0` | Last byte in this section.                      |
| `0b1` | At least one more byte follows in this section. |

</div>

C1  
Continuation Bit.

The encoding for this field is Unary code.

<div>

| C1    | Description                                     |
|-------|-------------------------------------------------|
| `0b0` | Last byte in this section.                      |
| `0b1` | At least one more byte follows in this section. |

</div>

COUNT  
The number of instructions executed.

The encoding for this field is unsigned LE128n.

###### Element sequence

This packet encodes the following sequence:

1.  *Q element*.

2.  *Target Address element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_qpacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_qpacket">Parse_QPacket()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression">Address compression</a>.

For more information about the encoding of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-1-About-the-ETE-protocol/-D5-1-1-Encoding-schemes?lang=en#ete_instruction_set_encoding" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-1-About-the-ETE-protocol/-D5-1-1-Encoding-schemes?lang=en#ete_instruction_set_encoding">Instruction set encoding</a>.
