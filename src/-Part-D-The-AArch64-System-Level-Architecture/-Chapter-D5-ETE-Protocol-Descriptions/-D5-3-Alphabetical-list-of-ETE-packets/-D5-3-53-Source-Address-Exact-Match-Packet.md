##### ​D5.3.53 Source Address Exact Match
Packet

##### D5.3.53 Source Address Exact Match Packet

Purpose  
Indicates the source address of a *P0 instruction*, and that the instruction was taken.

Configurations  
All.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-68 Source Address Exact Match Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b372?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b372" alt="Source Address Exact Match Packet" />

</div>

###### Field descriptions

QE  
Instruction virtual address.

The encoding for this field is POD.

<div>

| QE     | Description                                                |
|--------|------------------------------------------------------------|
| `0b00` | The address is the same as address history buffer entry 0. |
| `0b01` | The address is the same as address history buffer entry 1. |
| `0b10` | The address is the same as address history buffer entry 2. |

</div>

###### Element sequence

This packet encodes the following sequence:

1.  *Source Address element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_sourceaddresspacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_sourceaddresspacket">Parse_SourceAddressPacket()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression">Address compression</a>.
