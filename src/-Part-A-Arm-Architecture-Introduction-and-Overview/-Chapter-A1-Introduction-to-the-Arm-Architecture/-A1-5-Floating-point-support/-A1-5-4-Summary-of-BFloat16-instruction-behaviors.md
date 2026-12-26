##### ​A1.5.4 Summary of BFloat16 instruction
behaviors

##### A1.5.4 Summary of BFloat16 instruction behaviors

BFloat16 instructions follow the floating-point behaviors shown in <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#tbl_babcbhidb1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#tbl_babcbhidb1">Table A1-6</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#tbl_babggbdfh3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#tbl_babggbdfh3">Table A1-7</a>:

<div>

<table id="tbl_babcbhidb1">
<caption>Table A1-6 Advanced SIMD and floating-point, and SVE, BFloat16 instruction behaviors</caption>
<thead>
<tr class="header">
<th></th>
<th></th>
<th>Behaviors when the PE is in Streaming SVE mode</th>
<th>Behaviors when the PE is not in Streaming SVE mode</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="5">Advanced SIMD &amp; FP</td>
<td rowspan="2"><code>BFCVT</code></td>
<td>Behaves as: <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">Floating-point behaviors in Streaming SVE mode</a>.</td>
<td>Follows single-precision behaviors.</td>
</tr>
<tr class="even">
<td colspan="2">This instruction also supports the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6">Alternate BFloat16 behaviors</a>.</td>
</tr>
<tr class="odd">
<td rowspan="2"><p><code>BFCVTN</code>, <code>BFCVTN2</code></p>
<p><code>BFMLALB</code>, <code>BFMLALT</code></p></td>
<td>If <em>legal</em> when executed in Streaming SVE mode<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a"><sup>a</sup></a>, behave as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">Floating-point behaviors in Streaming SVE mode</a>.</td>
<td>Follows single-precision behaviors.</td>
</tr>
<tr class="even">
<td colspan="2">These instructions also support the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6">Alternate BFloat16 behaviors</a>.</td>
</tr>
<tr class="odd">
<td><code>BFDOT</code>, <code>BFMMLA</code></td>
<td>If legal when executed in Streaming SVE mode<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a"><sup>a</sup></a>, behave as <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">BFloat16 behaviors for instructions that calculate sum-of-products</a>.</td>
<td>Behave as <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">BFloat16 behaviors for instructions that calculate sum-of-products</a>.</td>
</tr>
<tr class="even">
<td rowspan="6">SVE</td>
<td><p><code>BFADD</code>, <code>BFSUB</code></p>
<p><code>BFMLA</code>, <code>BFMLS</code>, <code>BFMUL</code></p></td>
<td>Behave as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">Floating-point behaviors in Streaming SVE mode</a>.</td>
<td>Follows single-precision behaviors.</td>
</tr>
<tr class="odd">
<td><p><code>BFCLAMP</code></p>
<p><code>BFMAX</code>, <code>BFMAXNM</code></p>
<p><code>BFMIN</code>, <code>BFMINNM</code></p></td>
<td><p>Behave as both:</p>
<ul>
<li><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">Floating-point behaviors in Streaming SVE mode</a>.</p></li>
<li><p>Additional behaviors described in the individual instruction descriptions.</p></li>
</ul></td>
<td><p>Follows both:</p>
<ul>
<li><p>Single-precision behaviors.</p></li>
<li><p>Additional behaviors described in the individual instruction descriptions.</p></li>
</ul></td>
</tr>
<tr class="even">
<td rowspan="2"><p><code>BFCVT</code>, <code>BFCVTNT</code></p>
<p><code>BFMLALB</code>, <code>BFMLALT</code></p>
<p><code>BFMLSLB</code>, <code>BFMLSLT</code></p></td>
<td>Behave as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">Floating-point behaviors in Streaming SVE mode</a>.</td>
<td>Follows single-precision behaviors.</td>
</tr>
<tr class="odd">
<td colspan="2">These instructions also support the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6">Alternate BFloat16 behaviors</a>.</td>
</tr>
<tr class="even">
<td><code>BFDOT</code></td>
<td colspan="2">Behave as <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">BFloat16 behaviors for instructions that calculate sum-of-products</a>.</td>
</tr>
<tr class="odd">
<td><code>BFMMLA</code></td>
<td>If legal when executed in Streaming SVE mode<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a"><sup>a</sup></a>, behaves as <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">BFloat16 behaviors for instructions that calculate sum-of-products</a>.</td>
<td>Behaves as <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">BFloat16 behaviors for instructions that calculate sum-of-products</a>.</td>
</tr>
</tbody>
</table>

Table A1-6 Advanced SIMD and floating-point, and SVE, BFloat16 instruction behaviors

<div>

<span id="fn_tbl_babcbhidb1_a">a.</span> These instructions generate an *SME illegal instruction exception* in *Streaming SVE mode* if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64">FEAT_SME_FA64</a> is not implemented or not enabled at the current Exception level. See <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">Streaming SVE mode</a> and R<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#zfgjp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#zfgjp"><sub>ZFGJP</sub></a>.

</div>

</div>

<div>

<table id="tbl_babggbdfh3">
<caption>Table A1-7 SME BFloat16 instruction behaviors</caption>
<thead>
<tr class="header">
<th>SME</th>
<th colspan="2">Behaviors in Streaming SVE mode</th>
<th>Behaviors when the PE is not in Streaming SVE mode</th>
</tr>
<tr class="odd">
<th></th>
<th>ZA storage enabled</th>
<th>ZA storage disabled</th>
<th></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>BFADD</code>, <code>BFMLA</code>, <code>BFMLS</code>, <code>BFSUB</code></p>
<p><code>BFMOPA</code> (non-widening)</p>
<p><code>BFMOPS</code> (non-widening)</p></td>
<td>Behave as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-6-Floating-point-behaviors-for-instructions-that-target-the-SME-ZA-array?lang=en#babhfidcg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-6-Floating-point-behaviors-for-instructions-that-target-the-SME-ZA-array?lang=en#babhfidcg3">Floating-point behaviors for instructions that target the SME ZA array</a>.</td>
<td>Illegal<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
<td>Illegal<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
</tr>
<tr class="even">
<td><p><code>BFCLAMP</code></p>
<p><code>BFMAX</code>, <code>BFMAXNM</code></p>
<p><code>BFMIN</code>, <code>BFMINNM</code></p></td>
<td colspan="2"><p>Behave as both:</p>
<ul>
<li><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">Floating-point behaviors in Streaming SVE mode</a>.</p></li>
<li><p>Additional behaviors described in the instruction descriptions.</p></li>
</ul></td>
<td>Illegal<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
</tr>
<tr class="odd">
<td><p><code>BFCVT</code> (single-precision to BFloat16),</p>
<p><code>BFCVTN</code></p></td>
<td colspan="2"><p>Behave as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">Floating-point behaviors in Streaming SVE mode</a>.</p>
<p>These instructions also support the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6">Alternate BFloat16 behaviors</a>.</p></td>
<td>Illegal<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
</tr>
<tr class="even">
<td><p><code>BFDOT</code>, <code>BFVDOT</code></p>
<p><code>BFMOPA</code> (widening)</p>
<p><code>BFMOPS</code> (widening)</p></td>
<td>Behave as <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">BFloat16 behaviors for instructions that calculate sum-of-products</a>.</td>
<td>Illegal<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
<td>Illegal<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
</tr>
<tr class="odd">
<td><p><code>BFMLAL</code></p>
<p><code>BFMLSL</code></p></td>
<td>Behave as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-6-Floating-point-behaviors-for-instructions-that-target-the-SME-ZA-array?lang=en#babhfidcg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-6-Floating-point-behaviors-for-instructions-that-target-the-SME-ZA-array?lang=en#babhfidcg3">Floating-point behaviors for instructions that target the SME ZA array</a>.</td>
<td>Illegal<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
<td>Illegal<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
</tr>
</tbody>
</table>

Table A1-7 SME BFloat16 instruction behaviors

<div>

<span id="fn_tbl_babggbdfh3_a">a.</span> The instructions generate an *SME illegal instruction exception*. See <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">Streaming SVE mode</a> and R<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#zfgjp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#zfgjp"><sub>ZFGJP</sub></a>.

</div>

</div>

Unless otherwise specified, BFloat16 instructions follow the behaviors defined in all of:

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">Flushing denormalized numbers to zero</a>.

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-8-Rounding?lang=en#babdgead" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-8-Rounding?lang=en#babdgead">Rounding</a>.

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>

See also:

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">Streaming SVE mode</a>.

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1">ZA storage</a>.
