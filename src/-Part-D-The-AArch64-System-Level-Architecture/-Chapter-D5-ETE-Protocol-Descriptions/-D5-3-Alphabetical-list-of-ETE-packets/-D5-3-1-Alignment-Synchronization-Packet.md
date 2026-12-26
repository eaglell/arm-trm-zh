##### ​D5.3.1 Alignment Synchronization
Packet

##### D5.3.1 Alignment Synchronization Packet

Purpose  
Identifies a packet boundary.

Configurations  
All.

This packet forms a unique bit and byte pattern. Searching for this pattern allows the trace analyzer to identify packet boundaries.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-1 Alignment Synchronization Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae5c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae5c" alt="Alignment Synchronization Packet" />

</div>

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_extensionpacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_extensionpacket">Parse_ExtensionPacket()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-2-Trace-protocol-synchronization?lang=en#mdsec_elementsynchronization" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-2-Trace-protocol-synchronization?lang=en#mdsec_elementsynchronization">Trace protocol synchronization</a>.

<div class="documents-inline-definition-list">

R <sub>BXZZJ</sub>  
<div id="bxzzj">

Any byte that follows this unique sequence of bits is the header byte of a new packet.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VRKLP</sub>  
<div id="vrklp">

This packet must be output before the first Trace Info packet.

</div>

</div>
