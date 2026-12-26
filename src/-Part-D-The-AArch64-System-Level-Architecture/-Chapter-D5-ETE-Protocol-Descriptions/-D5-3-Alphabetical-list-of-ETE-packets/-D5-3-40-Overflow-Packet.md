##### ​D5.3.40
Overflow Packet

##### D5.3.40 Overflow Packet

Purpose  
Indicates that a trace unit buffer overflow has occurred.

Configurations  
All.

Indicates that a trace unit buffer overflow has occurred and data might have been lost.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-55 Overflow Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b22e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b22e" alt="Overflow Packet" />

</div>

###### Element sequence

This packet encodes the following sequence:

1.  *Overflow element*.

2.  *Discard element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_overflowpacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_overflowpacket">OverflowPacket()</a>.
