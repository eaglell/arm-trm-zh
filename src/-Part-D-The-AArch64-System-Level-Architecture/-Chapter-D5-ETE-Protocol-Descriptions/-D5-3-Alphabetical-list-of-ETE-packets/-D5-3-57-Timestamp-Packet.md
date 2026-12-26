##### ​D5.3.57
Timestamp Packet

##### D5.3.57 Timestamp Packet

Purpose  
Indicates a *Timestamp element*.

Configurations  
TRCIDR0.TSSIZE != `0b00000`.

###### Packet Layout - Variant 1

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-72 Timestamp Packet (1)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af4e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af4e" alt="Timestamp Packet (1)" />

</div>

###### Packet Layout - Variant 2

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-73 Timestamp Packet (2)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8accd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8accd" alt="Timestamp Packet (2)" />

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
The number of PE clock cycles between the most recent *Cycle Count element* and the element related to the Timestamp. When the COUNT field is not present, the cycle count value is <span class="small">UNKNOWN</span>.

The encoding for this field is unsigned LE128n.

TS  
Timestamp Value.

The encoding for this field is Bit replacement.

###### Element sequence

This packet encodes the following sequence:

1.  *Timestamp element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_timestamppacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_timestamppacket">TimestampPacket()</a>.
