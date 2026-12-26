##### ​D5.3.24
Discard Packet

##### D5.3.24 Discard Packet

Purpose  
Indicates a *Discard element*.

Configurations  
All.

Indicates a *Discard element*.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-27 Discard Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8f9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8f9" alt="Discard Packet" />

</div>

###### Element sequence

This packet encodes the following sequence:

1.  *Discard element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_discardpacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_discardpacket">DiscardPacket()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-2-Trace-protocol-synchronization?lang=en#mdsec_elementsynchronization" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-2-Trace-protocol-synchronization?lang=en#mdsec_elementsynchronization">Trace protocol synchronization</a>.

<div class="documents-inline-definition-list">

I <sub>RTFPP</sub>  
<div id="rtfpp">

This packet is used to discard any speculative trace that the trace analyzer might still be holding onto.

</div>

</div>
