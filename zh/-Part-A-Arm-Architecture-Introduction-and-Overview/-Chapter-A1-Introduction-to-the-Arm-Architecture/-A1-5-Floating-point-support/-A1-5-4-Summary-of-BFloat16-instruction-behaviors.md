##### ​A1.5.4 BFloat16 指令
行为汇总

##### A1.5.4 BFloat16 指令行为汇总

BFloat16 指令遵循 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#tbl_babcbhidb1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#tbl_babcbhidb1">表 A1-6</a> 和 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#tbl_babggbdfh3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#tbl_babggbdfh3">表 A1-7</a> 所示的浮点行为：

<div>

<table id="tbl_babcbhidb1">
<caption>表 A1-6 Advanced SIMD 与浮点以及 SVE 的 BFloat16 指令行为</caption>
<thead>
<tr class="header">
<th></th>
<th></th>
<th>处理单元（PE）处于流式 SVE 模式（Streaming SVE mode）时的行为</th>
<th>PE 不处于流式 SVE 模式时的行为</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="5">Advanced SIMD &amp; FP</td>
<td rowspan="2"><code>BFCVT</code></td>
<td>行为如同 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">流式 SVE 模式下的浮点行为</a>。</td>
<td>遵循单精度行为。</td>
</tr>
<tr class="even">
<td colspan="2">该指令还支持 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6">备选 BFloat16 行为（Alternate BFloat16 behaviors）</a>。</td>
</tr>
<tr class="odd">
<td rowspan="2"><p><code>BFCVTN</code>, <code>BFCVTN2</code></p>
<p><code>BFMLALB</code>, <code>BFMLALT</code></p></td>
<td>若在流式 SVE 模式下执行时合法<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a"><sup>a</sup></a>，则行为如同 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">流式 SVE 模式下的浮点行为</a>。</td>
<td>遵循单精度行为。</td>
</tr>
<tr class="even">
<td colspan="2">这些指令还支持 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6">备选 BFloat16 行为</a>。</td>
</tr>
<tr class="odd">
<td><code>BFDOT</code>, <code>BFMMLA</code></td>
<td>若在流式 SVE 模式下执行时合法<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a"><sup>a</sup></a>，则行为如同 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">计算乘积和的指令的 BFloat16 行为</a>。</td>
<td>行为如同 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">计算乘积和的指令的 BFloat16 行为</a>。</td>
</tr>
<tr class="even">
<td rowspan="6">SVE</td>
<td><p><code>BFADD</code>, <code>BFSUB</code></p>
<p><code>BFMLA</code>, <code>BFMLS</code>, <code>BFMUL</code></p></td>
<td>行为如同 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">流式 SVE 模式下的浮点行为</a>。</td>
<td>遵循单精度行为。</td>
</tr>
<tr class="odd">
<td><p><code>BFCLAMP</code></p>
<p><code>BFMAX</code>, <code>BFMAXNM</code></p>
<p><code>BFMIN</code>, <code>BFMINNM</code></p></td>
<td><p>行为同时如同以下两者：</p>
<ul>
<li><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">流式 SVE 模式下的浮点行为</a>。</p></li>
<li><p>各指令描述中所述的附加行为。</p></li>
</ul></td>
<td><p>同时遵循以下两者：</p>
<ul>
<li><p>单精度行为。</p></li>
<li><p>各指令描述中所述的附加行为。</p></li>
</ul></td>
</tr>
<tr class="even">
<td rowspan="2"><p><code>BFCVT</code>, <code>BFCVTNT</code></p>
<p><code>BFMLALB</code>, <code>BFMLALT</code></p>
<p><code>BFMLSLB</code>, <code>BFMLSLT</code></p></td>
<td>行为如同 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">流式 SVE 模式下的浮点行为</a>。</td>
<td>遵循单精度行为。</td>
</tr>
<tr class="odd">
<td colspan="2">这些指令还支持 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6">备选 BFloat16 行为</a>。</td>
</tr>
<tr class="even">
<td><code>BFDOT</code></td>
<td colspan="2">行为如同 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">计算乘积和的指令的 BFloat16 行为</a>。</td>
</tr>
<tr class="odd">
<td><code>BFMMLA</code></td>
<td>若在流式 SVE 模式下执行时合法<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babcbhidb1_a"><sup>a</sup></a>，则行为如同 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">计算乘积和的指令的 BFloat16 行为</a>。</td>
<td>行为如同 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">计算乘积和的指令的 BFloat16 行为</a>。</td>
</tr>
</tbody>
</table>

表 A1-6 Advanced SIMD 与浮点以及 SVE 的 BFloat16 指令行为

<div>

<span id="fn_tbl_babcbhidb1_a">a.</span> 若未实现 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64">FEAT_SME_FA64</a>，或该特性未在当前异常级别启用，则这些指令在*流式 SVE 模式*下会产生 *SME 非法指令异常（SME illegal instruction exception）*。参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">流式 SVE 模式</a>和 R<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#zfgjp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#zfgjp"><sub>ZFGJP</sub></a>。

</div>

</div>

<div>

<table id="tbl_babggbdfh3">
<caption>表 A1-7 SME BFloat16 指令行为</caption>
<thead>
<tr class="header">
<th>SME</th>
<th colspan="2">流式 SVE 模式下的行为</th>
<th>PE 不处于流式 SVE 模式时的行为</th>
</tr>
<tr class="odd">
<th></th>
<th>ZA 存储启用</th>
<th>ZA 存储禁用</th>
<th></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>BFADD</code>, <code>BFMLA</code>, <code>BFMLS</code>, <code>BFSUB</code></p>
<p><code>BFMOPA</code>（非加宽）</p>
<p><code>BFMOPS</code>（非加宽）</p></td>
<td>行为如同 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-6-Floating-point-behaviors-for-instructions-that-target-the-SME-ZA-array?lang=en#babhfidcg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-6-Floating-point-behaviors-for-instructions-that-target-the-SME-ZA-array?lang=en#babhfidcg3">以 SME ZA 阵列为目标的指令的浮点行为</a>。</td>
<td>非法<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
<td>非法<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
</tr>
<tr class="even">
<td><p><code>BFCLAMP</code></p>
<p><code>BFMAX</code>, <code>BFMAXNM</code></p>
<p><code>BFMIN</code>, <code>BFMINNM</code></p></td>
<td colspan="2"><p>行为同时如同以下两者：</p>
<ul>
<li><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">流式 SVE 模式下的浮点行为</a>。</p></li>
<li><p>指令描述中所述的附加行为。</p></li>
</ul></td>
<td>非法<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
</tr>
<tr class="odd">
<td><p><code>BFCVT</code>（单精度到 BFloat16），</p>
<p><code>BFCVTN</code></p></td>
<td colspan="2"><p>行为如同 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">流式 SVE 模式下的浮点行为</a>。</p>
<p>这些指令还支持 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-10-Alternate-BFloat16-behaviors?lang=en#babffgghg6">备选 BFloat16 行为</a>。</p></td>
<td>非法<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
</tr>
<tr class="even">
<td><p><code>BFDOT</code>, <code>BFVDOT</code></p>
<p><code>BFMOPA</code>（加宽）</p>
<p><code>BFMOPS</code>（加宽）</p></td>
<td>行为如同 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-11-BFloat16-behaviors-for-instructions-that-calculate-sum-of-products?lang=en#babjjeica4">计算乘积和的指令的 BFloat16 行为</a>。</td>
<td>非法<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
<td>非法<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
</tr>
<tr class="odd">
<td><p><code>BFMLAL</code></p>
<p><code>BFMLSL</code></p></td>
<td>行为如同 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-6-Floating-point-behaviors-for-instructions-that-target-the-SME-ZA-array?lang=en#babhfidcg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-6-Floating-point-behaviors-for-instructions-that-target-the-SME-ZA-array?lang=en#babhfidcg3">以 SME ZA 阵列为目标的指令的浮点行为</a>。</td>
<td>非法<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
<td>非法<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-4-Summary-of-BFloat16-instruction-behaviors?lang=en#fn_tbl_babggbdfh3_a"><sup>a</sup></a></td>
</tr>
</tbody>
</table>

表 A1-7 SME BFloat16 指令行为

<div>

<span id="fn_tbl_babggbdfh3_a">a.</span> 这些指令会产生 *SME 非法指令异常*。参见 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">流式 SVE 模式</a>和 R<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#zfgjp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#zfgjp"><sub>ZFGJP</sub></a>。

</div>

</div>

除非另有规定，BFloat16 指令遵循以下所有各节中定义的行为：

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">将非规格化数清零</a>。

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-8-Rounding?lang=en#babdgead" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-8-Rounding?lang=en#babdgead">舍入</a>。

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">浮点异常和异常陷入</a>

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">流式 SVE 模式</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1">ZA 存储（ZA storage）</a>。
