##### ​D5.3.41
PE Reset Packet

##### D5.3.41 PE Reset Packet

Purpose  
Indicates that a PE Reset has occurred.

Configurations  
All.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-56 PE Reset Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2aa?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2aa" alt="PE Reset Packet" />

</div>

###### Field descriptions

E  
Identifies the elements that are indicated by this packet.

The encoding for this field is POD.

<div>

<table>
<thead>
<tr class="header">
<th>E</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b01</code></td>
<td><ol type="1">
<li><em>Exception element</em> (PE_Reset, <span class="small">UNKNOWN</span>).</li>
</ol></td>
</tr>
<tr class="even">
<td><code>0b10</code></td>
<td><ol type="1">
<li><p><em>Target Address element</em> (UNKNOWN).</p></li>
<li><p><em>Exception element</em> (PE_Reset, <span class="small">UNKNOWN</span>).</p></li>
</ol></td>
</tr>
</tbody>
</table>

</div>

All other values are reserved. Reserved values might be defined in a future version of the architecture.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_exceptionpacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_parse_exceptionpacket">Parse_ExceptionPacket()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_address_compression">Address compression</a>.
