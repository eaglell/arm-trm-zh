##### ​D5.3.70
Trace On Packet

##### D5.3.70 Trace On Packet

Purpose  
Indicates that there has been a discontinuity in the trace element stream.

Configurations  
All.

A Trace On packet indicates to a trace analyzer that the trace unit has generated a *Trace On element*.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-105 Trace On Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cfe?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cfe" alt="Trace On Packet" />

</div>

###### Element sequence

This packet encodes the following sequence:

1.  *Trace On element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_traceonpacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_traceonpacket">TraceOnPacket()</a>.
