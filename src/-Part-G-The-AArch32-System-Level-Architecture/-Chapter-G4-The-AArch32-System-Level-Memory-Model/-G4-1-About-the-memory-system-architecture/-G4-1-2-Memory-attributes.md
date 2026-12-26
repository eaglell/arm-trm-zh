##### ​G4.1.2
Memory attributes

##### G4.1.2 Memory attributes

<a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes?lang=en#aa32chddaiha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes?lang=en#aa32chddaiha">Memory types and attributes</a> describes the memory attributes, including how different memory types have different attributes. Each location in memory has a set of memory attributes, and the translation tables define the virtual memory locations, and the attributes for each location.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-1-About-the-memory-system-architecture/-G4-1-2-Memory-attributes?lang=en#tbl_beijghgf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-1-About-the-memory-system-architecture/-G4-1-2-Memory-attributes?lang=en#tbl_beijghgf">Table G4-1</a> shows the memory attributes that are visible at the system level.

<div>

<table id="tbl_beijghgf">
<caption>Table G4-1 Memory attribute summary</caption>
<thead>
<tr class="header">
<th>Memory type</th>
<th>Shareability</th>
<th>Cacheability</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Device<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-1-About-the-memory-system-architecture/-G4-1-2-Memory-attributes?lang=en#fn_tbl_beijghgf_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-1-About-the-memory-system-architecture/-G4-1-2-Memory-attributes?lang=en#fn_tbl_beijghgf_a"><sup>a</sup></a></td>
<td>Outer Shareable.</td>
<td>Non-cacheable.</td>
</tr>
<tr class="even">
<td>Normal</td>
<td><p>One of:</p>
<ul>
<li><p>Non-shareable.</p></li>
<li><p>Inner Shareable.</p></li>
<li><p>Outer Shareable.</p></li>
</ul></td>
<td><p>One of<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-1-About-the-memory-system-architecture/-G4-1-2-Memory-attributes?lang=en#fn_tbl_beijghgf_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-1-About-the-memory-system-architecture/-G4-1-2-Memory-attributes?lang=en#fn_tbl_beijghgf_b"><sup>b</sup></a>:</p>
<ul>
<li><p>Non-cacheable.</p></li>
<li><p>Write-Through Cacheable.</p></li>
<li><p>Write-Back Cacheable.</p></li>
</ul></td>
</tr>
</tbody>
</table>

Table G4-1 Memory attribute summary

<div>

<span id="fn_tbl_beijghgf_a">a.</span> Takes additional attributes, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-2-Device-memory?lang=en#aa32chdjgcgc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-2-Device-memory?lang=en#aa32chdjgcgc">Device memory</a>.

<span id="fn_tbl_beijghgf_b">b.</span> See also <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-3-Cacheability--cache-allocation-hints--and-cache-transient-hints?lang=en#beidcfgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-3-Cacheability--cache-allocation-hints--and-cache-transient-hints?lang=en#beidcfgi">Cacheability, cache allocation hints, and cache transient hints</a>.

</div>

</div>

For more information on Cacheability and Shareability, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-5-Caches-and-memory-hierarchy/-E2-5-2-Memory-hierarchy?lang=en#aa32chdehadc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-5-Caches-and-memory-hierarchy/-E2-5-2-Memory-hierarchy?lang=en#aa32chdehadc">The Cacheability and Shareability memory attributes</a>, <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-1-Normal-memory?lang=en#aa32chdbfefd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-1-Normal-memory?lang=en#aa32chdbfefd">Non-shareable Normal memory</a>, and <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-5-Caches-and-memory-hierarchy?lang=en#cegecbbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-5-Caches-and-memory-hierarchy?lang=en#cegecbbc">Caches and memory hierarchy</a>.
