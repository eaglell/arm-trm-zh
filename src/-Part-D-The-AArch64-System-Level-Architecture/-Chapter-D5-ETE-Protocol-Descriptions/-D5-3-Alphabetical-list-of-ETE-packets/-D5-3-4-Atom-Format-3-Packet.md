##### ​D5.3.4 Atom Format 3 Packet

##### D5.3.4 Atom Format 3 Packet

Purpose  
Indicates three *Atom elements*.

Configurations  
All.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-4 Atom Format 3 Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b382?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b382" alt="Atom Format 3 Packet" />

</div>

###### Field descriptions

A  
Indicates a specific sequence of *Atom elements*.

The encoding for this field is POD.

<div>

<table>
<thead>
<tr class="header">
<th>A</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b000</code></td>
<td><ol type="1">
<li><p>N <em>Atom element</em>.</p></li>
<li><p>N <em>Atom element</em>.</p></li>
<li><p>N <em>Atom element</em>.</p></li>
</ol></td>
</tr>
<tr class="even">
<td><code>0b001</code></td>
<td><ol type="1">
<li><p>E <em>Atom element</em>.</p></li>
<li><p>N <em>Atom element</em>.</p></li>
<li><p>N <em>Atom element</em>.</p></li>
</ol></td>
</tr>
<tr class="odd">
<td><code>0b010</code></td>
<td><ol type="1">
<li><p>N <em>Atom element</em>.</p></li>
<li><p>E <em>Atom element</em>.</p></li>
<li><p>N <em>Atom element</em>.</p></li>
</ol></td>
</tr>
<tr class="even">
<td><code>0b011</code></td>
<td><ol type="1">
<li><p>E <em>Atom element</em>.</p></li>
<li><p>E <em>Atom element</em>.</p></li>
<li><p>N <em>Atom element</em>.</p></li>
</ol></td>
</tr>
<tr class="odd">
<td><code>0b100</code></td>
<td><ol type="1">
<li><p>N <em>Atom element</em>.</p></li>
<li><p>N <em>Atom element</em>.</p></li>
<li><p>E <em>Atom element</em>.</p></li>
</ol></td>
</tr>
<tr class="even">
<td><code>0b101</code></td>
<td><ol type="1">
<li><p>E <em>Atom element</em>.</p></li>
<li><p>N <em>Atom element</em>.</p></li>
<li><p>E <em>Atom element</em>.</p></li>
</ol></td>
</tr>
<tr class="odd">
<td><code>0b110</code></td>
<td><ol type="1">
<li><p>N <em>Atom element</em>.</p></li>
<li><p>E <em>Atom element</em>.</p></li>
<li><p>E <em>Atom element</em>.</p></li>
</ol></td>
</tr>
<tr class="even">
<td><code>0b111</code></td>
<td><ol type="1">
<li><p>E <em>Atom element</em>.</p></li>
<li><p>E <em>Atom element</em>.</p></li>
<li><p>E <em>Atom element</em>.</p></li>
</ol></td>
</tr>
</tbody>
</table>

</div>

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_atomformat3packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_atomformat3packet">AtomFormat3Packet()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_atom_packing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_atom_packing">Atom packing</a>.
