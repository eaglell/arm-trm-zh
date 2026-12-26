##### ​D5.3.69 Trace Info Packet

##### D5.3.69 Trace Info Packet

Purpose  
Resets trace compression to a known architectural state.

Configurations  
All.

The trace info packet resets the trace compression to a known state.

Any fields which are not output are treated as if the value is zero.

###### Packet Layout - Variant 1

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-97 Trace Info Packet (1)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8f6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8f6" alt="Trace Info Packet (1)" />

</div>

###### Packet Layout - Variant 2

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-98 Trace Info Packet (2)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a153?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a153" alt="Trace Info Packet (2)" />

</div>

###### Packet Layout - Variant 3

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-99 Trace Info Packet (3)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b295?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b295" alt="Trace Info Packet (3)" />

</div>

###### Packet Layout - Variant 4

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-100 Trace Info Packet (4)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e3c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e3c" alt="Trace Info Packet (4)" />

</div>

###### Packet Layout - Variant 5

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-101 Trace Info Packet (5)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bb4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bb4" alt="Trace Info Packet (5)" />

</div>

###### Packet Layout - Variant 6

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-102 Trace Info Packet (6)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a471?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a471" alt="Trace Info Packet (6)" />

</div>

###### Packet Layout - Variant 7

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-103 Trace Info Packet (7)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2a9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2a9" alt="Trace Info Packet (7)" />

</div>

###### Packet Layout - Variant 8

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-104 Trace Info Packet (8)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a91f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a91f" alt="Trace Info Packet (8)" />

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

CC  
Cycle count enable indicator.

When this field is not output, it is treated as if it is zero.

The encoding for this field is POD.

<div>

| CC    | Description                    |
|-------|--------------------------------|
| `0b0` | Cycle counting is not enabled. |
| `0b1` | Cycle counting is enabled.     |

</div>

CYCT  
The cycle count threshold.

When this field is not output, it is treated as if it is zero.

The encoding for this field is unsigned LE128n.

SPEC  
The number of uncommitted *P0 elements* in the trace.

When this field is not output, it is treated as if it is zero.

The encoding for this field is unsigned LE128n.

###### Element sequence

This packet encodes the following sequence:

1.  *Trace Info element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_traceinfopacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_traceinfopacket">TraceInfoPacket()</a>.
