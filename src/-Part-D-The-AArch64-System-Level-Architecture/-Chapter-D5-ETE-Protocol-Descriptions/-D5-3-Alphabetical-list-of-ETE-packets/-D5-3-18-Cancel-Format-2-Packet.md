##### ​D5.3.18 Cancel Format 2 Packet

##### D5.3.18 Cancel Format 2 Packet

Purpose  
Indicates zero or more E or N *Atom elements* followed by a *Cancel element* and a *Mispredict element*.

Configurations  
TRCIDR8.MAXSPEC \> 0.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-21 Cancel Format 2 Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898b3?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898b3" alt="Cancel Format 2 Packet" />

</div>

###### Field descriptions

A  
Indicates the number of *Atom elements* that occurred before the *Cancel element*.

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
<td><code>0b00</code></td>
<td><ol type="1">
<li><p><em>Cancel element</em>.</p></li>
<li><p><em>Mispredict element</em>.</p></li>
</ol></td>
</tr>
<tr class="even">
<td><code>0b01</code></td>
<td><ol type="1">
<li><p>E <em>Atom element</em>.</p></li>
<li><p><em>Cancel element</em>.</p></li>
<li><p><em>Mispredict element</em>.</p></li>
</ol></td>
</tr>
<tr class="odd">
<td><code>0b10</code></td>
<td><ol type="1">
<li><p>E <em>Atom element</em>.</p></li>
<li><p>E <em>Atom element</em>.</p></li>
<li><p><em>Cancel element</em>.</p></li>
<li><p><em>Mispredict element</em>.</p></li>
</ol></td>
</tr>
<tr class="even">
<td><code>0b11</code></td>
<td><ol type="1">
<li><p>N <em>Atom element</em>.</p></li>
<li><p><em>Cancel element</em>.</p></li>
<li><p><em>Mispredict element</em>.</p></li>
</ol></td>
</tr>
</tbody>
</table>

</div>

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_cancelformat2packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_cancelformat2packet">CancelFormat2Packet()</a>.
