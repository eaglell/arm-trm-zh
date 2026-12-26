##### ​G5.7.2 Short-descriptor format memory
region attributes, without TEX remap

##### G5.7.2 Short-descriptor format memory region attributes, without TEX remap

When using the Short-descriptor translation table formats, TEX remap is disabled when the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.TRE is 0.

> #### Note
>
> - The Short-descriptor format scheme without TEX remap is the scheme used in VMSAv6.
>
> - The B (Bufferable), C (Cacheable), and TEX (Type extension) bit names are inherited from earlier versions of the architecture. These names no longer adequately describe the function of the B, C, and TEX bits.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#tbl_cfbhbcgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#tbl_cfbhbcgh">Table G5-12</a> shows the C, B, and TEX\[2:0\] encodings when TEX remap is disabled. In the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#chdfbidi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#chdfbidi">Page Shareability</a> column, an entry of *S bit* indicates that the S bit in the Translation Table descriptor determines the Shareability, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#beihhgag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#beihhgag">Shareability and the S bit, without TEX remap</a>.

<div>

<table id="tbl_cfbhbcgh">
<caption>Table G5-12 TEX, C, and B encodings when TRE == 0</caption>
<thead>
<tr class="header">
<th>TEX[2:0]</th>
<th>C</th>
<th>B</th>
<th>Description</th>
<th></th>
<th><span id="chdjddbc">Memory type</span></th>
<th><span id="chdfbidi">Page Shareability</span></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="4">000</td>
<td rowspan="2">0</td>
<td>0</td>
<td colspan="2">Device-nGnRnE</td>
<td>Device-nGnRnE</td>
<td>Outer Shareable</td>
</tr>
<tr class="even">
<td>1</td>
<td colspan="2">Device-nGnRE<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_a"><sup>a</sup></a></td>
<td>Device-nGnRE</td>
<td>Outer Shareable<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_a"><sup>a</sup></a></td>
</tr>
<tr class="odd">
<td rowspan="2">1</td>
<td>0</td>
<td colspan="2">Outer and Inner Write-Through, Read-Allocate No Write-Allocate</td>
<td>Normal</td>
<td>S bit</td>
</tr>
<tr class="even">
<td>1</td>
<td colspan="2">Outer and Inner Write-Back, Read-Allocate No Write-Allocate</td>
<td>Normal</td>
<td>S bit</td>
</tr>
<tr class="odd">
<td rowspan="4">001</td>
<td rowspan="2">0</td>
<td>0</td>
<td colspan="2">Outer and Inner Non-cacheable</td>
<td>Normal</td>
<td>Outer Shareable<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_b"><sup>b</sup></a></td>
</tr>
<tr class="even">
<td>1</td>
<td colspan="2">Reserved</td>
<td>-</td>
<td>-</td>
</tr>
<tr class="odd">
<td rowspan="2">1</td>
<td>0</td>
<td colspan="2"><span class="small">IMPLEMENTATION DEFINED</span></td>
<td><span class="small">IMPLEMENTATION DEFINED</span></td>
<td><span class="small">IMPLEMENTATION DEFINED</span></td>
</tr>
<tr class="even">
<td>1</td>
<td colspan="2">Outer and Inner Write-Back, Read-Allocate Write-Allocate</td>
<td>Normal</td>
<td>S bit</td>
</tr>
<tr class="odd">
<td rowspan="3">010</td>
<td rowspan="2">0</td>
<td>0</td>
<td colspan="2">Device-nGnRE<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_a"><sup>a</sup></a></td>
<td>Device-nGnRE</td>
<td>Outer Shareable<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_a"><sup>a</sup></a></td>
</tr>
<tr class="even">
<td>1</td>
<td colspan="2">Reserved</td>
<td>-</td>
<td>-</td>
</tr>
<tr class="odd">
<td>1</td>
<td>x</td>
<td colspan="2">Reserved</td>
<td>-</td>
<td>-</td>
</tr>
<tr class="even">
<td>011</td>
<td>x</td>
<td>x</td>
<td colspan="2">Reserved</td>
<td>-</td>
<td>-</td>
</tr>
<tr class="odd">
<td>1BB</td>
<td>A</td>
<td>A</td>
<td>Cacheable memory:</td>
<td><p>AA = Inner attribute<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_c" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#fn_tbl_cfbhbcgh_c"><sup>c</sup></a></p>
<p>BB = Outer attribute</p></td>
<td>Normal</td>
<td>S bit</td>
</tr>
</tbody>
</table>

Table G5-12 TEX, C, and B encodings when TRE == 0

<div>

<span id="fn_tbl_cfbhbcgh_a">a.</span> In Armv8, all Device memory types are Outer Shareable. For the Device-nGnRE memory type this is a change from previous versions of the architecture. This is why Device-nGnRE memory has two entries in this table. For compatibility with Armv7 software should use the {TEX, C, B} values {000, 0, 1}.

<span id="fn_tbl_cfbhbcgh_b">b.</span> In Armv8, Normal Inner Non-cacheable, Outer Non-cacheable memory is always Outer Shareable. This is a change from previous versions of the architecture, where the S bit determined the Shareability. For compatibility with Armv7 software should set S to 1.

<span id="fn_tbl_cfbhbcgh_c">c.</span> For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#beieagea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#beieagea">Cacheability attributes, without TEX remap</a>.

</div>

</div>

See <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes?lang=en#aa32chddaiha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes?lang=en#aa32chddaiha">Memory types and attributes</a> for an explanation of Normal memory, and the types of Device memory, and of the Shareability attribute.

###### G5.7.2.1 Cacheability attributes, without TEX remap

When the value of TEX\[2\] is 0, the same Cacheability attribute applies to Inner Cacheable and Outer Cacheable memory regions, and the {TEX\[1:0\], C, B} values identify this attribute, as <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#tbl_cfbhbcgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#tbl_cfbhbcgh">Table G5-12</a> shows.

When the value of TEX\[2\] is 1, the memory described by the translation table entry is cacheable, and the rest of the encoding defines the Inner Cacheability and Outer Cacheability attributes:

TEX\[1:0\]  
Define the Outer Cacheability attribute.

C, B  
Define the Inner Cacheability attribute.

The translation table entries use the same encoding for the Outer and Inner Cacheability attributes, as <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#tbl_cfbbfcab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-2-Short-descriptor-format-memory-region-attributes--without-TEX-remap?lang=en#tbl_cfbbfcab">Table G5-13</a> shows.

<div>

| Encoding | Cacheability attribute                         |
|----------|------------------------------------------------|
| 00       | Non-cacheable                                  |
| 01       | Write-Back, Read-Allocate Write-Allocate       |
| 10       | Write-Through, Read Allocate No Write-Allocate |
| 11       | Write-Back, Read Allocate No Write-Allocate    |

Table G5-13 Inner and Outer Cacheability attribute encoding

</div>

###### G5.7.2.2 Shareability and the S bit, without TEX remap

The Short-descriptor format translation table entries include an S bit. This bit:

- Is ignored if the entry refers to any type of Device memory, or to Normal memory that is Inner Non-cacheable, Outer Non-cacheable.

- For Normal memory that is not Inner Non-cacheable, Outer Non-cacheable, determines whether the memory region is Outer Shareable or Non-shareable:

  S == 0  
  Normal memory region is Non-shareable.

  S == 1  
  Normal memory region is Outer Shareable.

Without TEX remapping there is no distinction between Inner Shareable and Outer Shareable memory, meaning the S bit determines whether the region is Non-shareable or Outer Shareable.
