##### ​D7.1.2 Memory attributes

##### D7.1.2 Memory attributes

<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes?lang=en#chddaiha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes?lang=en#chddaiha">Memory types and attributes</a> describes the memory attributes, including how different memory types have different attributes. Each location in memory has a set of memory attributes, and the translation tables define the virtual memory locations, and the attributes for each location.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-1-About-the-memory-system-architecture/-D7-1-2-Memory-attributes?lang=en#tbl_chddbfhh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-1-About-the-memory-system-architecture/-D7-1-2-Memory-attributes?lang=en#tbl_chddbfhh">Table D7-1</a> shows the memory attributes that are visible at the system level.

<div>

<table id="tbl_chddbfhh">
<caption>Table D7-1 Memory attribute summary</caption>
<thead>
<tr class="header">
<th>Memory type</th>
<th>Shareability</th>
<th>Cacheability</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Device<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-1-About-the-memory-system-architecture/-D7-1-2-Memory-attributes?lang=en#fn_tbl_chddbfhh_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-1-About-the-memory-system-architecture/-D7-1-2-Memory-attributes?lang=en#fn_tbl_chddbfhh_a"><sup>a</sup></a></td>
<td>Outer Shareable</td>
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
<td><p>One of<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-1-About-the-memory-system-architecture/-D7-1-2-Memory-attributes?lang=en#fn_tbl_chddbfhh_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-1-About-the-memory-system-architecture/-D7-1-2-Memory-attributes?lang=en#fn_tbl_chddbfhh_b"><sup>b</sup></a>:</p>
<ul>
<li><p>Non-cacheable.</p></li>
<li><p>Write-Through Cacheable.</p></li>
<li><p>Write-Back Cacheable.</p></li>
</ul></td>
</tr>
</tbody>
</table>

Table D7-1 Memory attribute summary

<div>

<span id="fn_tbl_chddbfhh_a">a.</span> Takes additional attributes, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdjgcgc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-2-Device-memory?lang=en#chdjgcgc">Device memory</a>.

<span id="fn_tbl_chddbfhh_b">b.</span> See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-3-Cacheability--cache-allocation-hints--and-cache-transient-hints?lang=en#chddcdie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-3-Cacheability--cache-allocation-hints--and-cache-transient-hints?lang=en#chddcdie">Cacheability, cache allocation hints, and cache transient hints</a>.

</div>

</div>

For more information on cacheability and shareability see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdbaeji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdbaeji">Shareable Normal memory</a>, <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdbfefd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes/-B2-10-1-Normal-memory?lang=en#chdbfefd">Non-shareable Normal memory</a>, and <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy?lang=en#chddgjhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy?lang=en#chddgjhd">Caches and memory hierarchy</a>.
