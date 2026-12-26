#### 对应的配套资料

##### 对应的配套资料

以下软件包提供了与本版本对齐的附加信息（包括机器可读数据）：

<div>

<table>
<thead>
<tr class="header">
<th>名称</th>
<th>架构版本</th>
<th>架构质量</th>
<th>软件包版本</th>
<th>软件包格式</th>
<th>描述与链接</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>特性、寄存器和指令的机器可读描述。</td>
<td>最高至 Armv9.7</td>
<td>EAC</td>
<td>2026-12</td>
<td>XML 与 HTML</td>
<td><p>以下软件包提供了 Armv8.9-A 与 Armv9.7-A 内容的机器可读描述：</p>
<ul>
<li><p><a href="https://developer.arm.com/-/cdn-downloads/permalink/Exploration-Tools-Arm-Architecture-Features/AARCHMRS/AARCHMRS_A_profile-2026-12_na.tar.gz">特性</a></p></li>
<li><p><a href="https://developer.arm.com/-/cdn-downloads/permalink/Exploration-Tools-Arm-Architecture-System-Registers/SysReg/SysReg_xml_A_profile-2026-12_na.tar.gz">寄存器</a></p></li>
<li><p><a href="https://developer.arm.com/-/cdn-downloads/permalink/Exploration-Tools-A64-ISA/ISA_A64/ISA_A64_xml_A_profile-2026-12_na.tar.gz">指令（A64）</a></p></li>
<li><p><a href="https://developer.arm.com/-/cdn-downloads/permalink/Exploration-Tools-AArch32-ISA/ISA_AArch32/ISA_AArch32_xml_A_profile-2026-12_na.tar.gz">指令（A32/T32）</a></p></li>
</ul></td>
</tr>
<tr class="even">
<td>架构规范语言（ASL）定义</td>
<td>N/A</td>
<td>N/A</td>
<td>00eac3</td>
<td>PDF</td>
<td><p><em>架构规范语言</em>（Architecture Specification Language, ASL）用于在 <em>Arm<sup>®</sup> Architecture Reference Manual for A-profile architecture</em>（Arm A-profile 架构参考手册）以及本表所列的其他配套资料中规定系统寄存器和指令描述。以下 PDF 提供有关 ASL 的信息：</p>
<ul>
<li><p>ASL Reference（DDI 0626）00eac3 版，ASL 的正式语言定义。</p></li>
<li><p>ASL Reader's Guide（111069）C.a 版，阅读 ASL 代码的非正式指南。</p></li>
</ul>
<p>参见 <a href="https://support.arm.com/Architectures/Architecture%20Specification%20Language">架构规范语言</a>。</p></td>
</tr>
<tr class="odd">
<td>架构规范语言（ASL）生态系统</td>
<td>N/A</td>
<td>N/A</td>
<td>00eac3</td>
<td>源文件与工具</td>
<td><p><em>ASLRef</em> 是 ASL 的参考定义生态系统，可在公开访问的仓库中获取，该仓库包含以下全部内容：</p>
<ul>
<li><p>Arm 的 ASL 参考实现的源代码。</p></li>
<li><p>展示 ASL 语言的测试，其中包括同样出现在 ASL Reference（DDI 0626）（ASL 的正式语言定义）中的测试。</p></li>
<li><p>用于生成 ASL Reference（DDI 0626）的源文件。</p></li>
</ul>
<p>与本版本对应的 ASLRef 版本为 <a href="https://github.com/herd/herdtools7/tree/ASLRefEAC3/asllib"><em>ASLRef EAC3 版本</em></a>。</p></td>
</tr>
<tr class="even">
<td>cat 语言定义</td>
<td>N/A</td>
<td>N/A</td>
<td>最新</td>
<td>PDF</td>
<td><p><em>cat</em> 是用于规定 Arm 内存模型的领域专用语言。以下 PDF 提供有关 cat 的信息：</p>
<ul>
<li><a href="http://www0.cs.ucl.ac.uk/staff/j.alglave/papers/syntax-and-semantics-of-cat.pdf">Syntax and semantics of the weak consistency model specification language cat</a>（弱一致性模型规范语言 cat 的语法与语义）。</li>
</ul></td>
</tr>
<tr class="odd">
<td>cat 文件（机器可读、可执行的形式并发模型描述）。</td>
<td>N/A</td>
<td>EAC</td>
<td>最新</td>
<td>源文件</td>
<td><p><em>cat 文件</em>（机器可读、可执行、形式化的并发模型描述）。</p>
<ul>
<li><a href="https://github.com/herd/herdtools7/blob/ArmARM-N.a-concurrency/herd/libdir/aarch64.cat">aarch64.cat</a> 包含与<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">由形式并发模型定义的顺序要求</a>一节对应的定义和顺序规则。</li>
</ul>
<p>与本版本对应的 herdtools7 版本为 <a href="https://github.com/herd/herdtools7/releases/tag/ArmARM-N.a-concurrency"><em>ArmARM-N.a-concurrency</em></a>。</p></td>
</tr>
<tr class="even">
<td>并发模型生态系统</td>
<td>N/A</td>
<td>EAC</td>
<td>最新</td>
<td>源文件与工具</td>
<td><p><em>herdtools7</em> 是用于开发、模拟和测试 Arm 并发模型等的工具套件。它可在公开访问的仓库中获取，该仓库包含以下全部内容：</p>
<ul>
<li><p>herd7（并发模型模拟工具）的源代码。</p></li>
<li><p>litmus7（从 litmus 测试生成可在硬件上执行的二进制文件的工具）的源代码。</p></li>
<li><p>diy7/diyone7（生成 litmus 测试的工具）的源代码。</p></li>
<li><p>一组 litmus 测试，展示<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">由形式并发模型定义的顺序要求</a>一节中定义的顺序要求。</p></li>
</ul>
<p>与本版本对应的 herdtools7 版本为 <a href="https://github.com/herd/herdtools7/releases/tag/ArmARM-N.a-concurrency"><em>ArmARM-N.a-concurrency</em></a>。</p>
<p>另见：</p>
<ul>
<li><a href="https://developer.arm.com/herd7">herd7 工具</a>。</li>
</ul></td>
</tr>
</tbody>
</table>

</div>
