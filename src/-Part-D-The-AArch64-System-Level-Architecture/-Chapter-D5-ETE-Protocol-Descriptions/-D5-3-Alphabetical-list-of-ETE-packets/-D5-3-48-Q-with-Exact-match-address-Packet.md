##### ​D5.3.48 Q with Exact match address
Packet

##### D5.3.48 Q with Exact match address Packet

Purpose  
Indicates that some instructions have executed with an address of the next instruction.

Configurations  
All.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-63 Q with Exact match address Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ada2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ada2" alt="Q with Exact match address Packet" />

</div>

###### Field descriptions

C0  
Continuation Bit.

The encoding for this field is Unary code.

<div>

| C0    | Description                                     |
|-------|-------------------------------------------------|
| `0b0` | Last byte in this section.                      |
| `0b1` | At least one more byte follows in this section. |

</div>

COUNT  
The number of instructions executed.

The encoding for this field is unsigned LE128n.

TYPE  
The TYPE field indicates what form the rest of the Packet takes.

The encoding for this field is POD.

<div>

| TYPE   | Description                                                                                                                       |
|--------|-----------------------------------------------------------------------------------------------------------------------------------|
| `0b00` | A packet with this TYPE value also indicates a Target Address element with an address the same as address history buffer entry 0. |
| `0b01` | A packet with this TYPE value also indicates a Target Address element with an address the same as address history buffer entry 1. |
| `0b10` | A packet with this TYPE value also indicates a Target Address element with an address the same as address history buffer entry 2. |
| `0b11` | RESERVED.                                                                                                                         |

</div>

###### Element sequence

This packet encodes the following sequence:

1.  *Q element*.

2.  *Target Address element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_qpacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_qpacket">Parse_QPacket()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression">Address compression</a>.
