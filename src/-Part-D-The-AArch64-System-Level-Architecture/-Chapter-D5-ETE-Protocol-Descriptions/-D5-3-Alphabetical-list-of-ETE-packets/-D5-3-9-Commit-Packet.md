##### ​D5.3.9
Commit Packet

##### D5.3.9 Commit Packet

Purpose  
Indicates a *Commit element*.

Configurations  
TRCIDR8.MAXSPEC \> 0.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-9 Commit Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89de0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89de0" alt="Commit Packet" />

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

COMMIT  
The number of *P0 elements* to be resolved.

The encoding for this field is unsigned LE128n.

###### Element sequence

This packet encodes the following sequence:

1.  *Commit element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_commitpacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_commitpacket">CommitPacket()</a>.
