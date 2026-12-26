##### ​B1.4.2 可配置的 SVE 向量长度

##### B1.4.2 可配置的 SVE 向量长度

<div class="documents-inline-definition-list">

R <sub>KFTHG</sub>  
<div id="kfthg">

对于 SVE 可伸缩向量寄存器 Z0-Z31，存在以下可配置的向量长度：

- 有效流式 SVE 向量长度（Effective Streaming SVE vector length，SVL）。

- 有效非流式 SVE 向量长度（Effective Non-streaming SVE vector length，NSVL）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QQRNR</sub>  
<div id="qqrnr">

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx">SMCR_ELx</a>.LEN 请求一个 SVL。架构定义的 SVL 集合是 128 位到 2048 位（含）的所有 2 的幂。允许实现其中的任意子集，上限为已实现的最大流式 SVE 向量长度（Maximum implemented Streaming SVE vector length）。该子集不要求是连续的，也不要求从 128 位开始。允许只实现单一的 SVL。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NWYBP</sub>  
<div id="nwybp">

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx">ZCR_ELx</a>.LEN 请求一个 NSVL。架构定义的 NSVL 集合是 128 位到 2048 位（含）的所有 2 的幂。实现必须实现不超过且包含已实现的最大非流式 SVE 向量长度（Maximum implemented Non-streaming SVE vector length）在内的所有架构定义值。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WDKGR</sub>  
<div id="wdkgr">

允许实现一个与已实现的 NSVL 集合不重叠的 SVL 集合。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GWVHP</sub>  
<div id="gwvhp">

当 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx">SMCR_ELx</a>.LEN 请求一个 SVL 时，PE 按照 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx">SMCR_ELx</a>.LEN 字段描述中所述的步骤选择一个 SVL。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MMCTJ</sub>  
<div id="mmctj">

当 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx">ZCR_ELx</a>.LEN 请求一个 NSVL 时，PE 按照 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx">ZCR_ELx</a>.LEN 字段描述中所述的步骤选择一个 NSVL。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VCQBB</sub>  
<div id="vcqbb">

在本架构规范使用术语有效 SVE 向量长度（Effective SVE vector length，VL）时，其含义为：

- 当 PE 处于流式 SVE 模式（Streaming SVE mode）时，指 SVL。

- 否则，指 NSVL。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PXZTM</sub>  
<div id="pxztm">

当在 VL 小于已实现的最大 SVE 向量长度（Maximum implemented SVE vector length）的异常级别执行时，SVE 可伸缩向量寄存器中第 VL 位及更高的位，以及 SVE 谓词寄存器和 FFR 中第 VL ÷ 8 位及更高的位，均不可访问。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YRPDH</sub>  
<div id="yrpdh">

当 VL 增大时，此前不可访问而变为可访问的位具有什么值属于 <span class="small">CONSTRAINED UNPREDICTABLE</span>：

- 值为零。

- 保持其在以更受限制的长度执行之前的值。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HGYPV</sub>  
<div id="hgypv">

VL 可能因显式动作而增大，例如写入 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx">SMCR_ELx</a>.LEN 或 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#zcr_elx">ZCR_ELx</a>.LEN；也可能因隐式动作而增大，例如取一个异常到 VL 受限制较少的异常级别。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PDLWX</sub>  
<div id="pdlwx">

改变 VL 时，始终保持可访问的那些位中的内容保持不变。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KXKNK</sub>  
<div id="kxknk">

若以下条件全部为真，则异常级别 ELx 处的 VL 为 128 位：

- 在 ELx 处 SVE 指令被禁用或陷入（trap），或因 ELx 使用 AArch32 而不可用。

- 在 ELx 处浮点指令未被陷入。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DMBPN</sub>  
<div id="dmbpn">

当取异常到某个目标异常级别时，如果对于当前安全状态（Security state），在低于目标异常级别的所有异常级别处，SVE、SME 和浮点指令均被禁用、陷入或不可用，则目标异常级别处的 SVE 寄存器状态得到保留。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FMWZZ</sub>  
<div id="fmwzz">

当 VL 增大时，必须采取措施确保新变为可访问的区域不会暴露与处于不同信任或安全作用域的另一软件体无关的值。这可以通过如下方式实现，例如，确保 SVE Z、P 和 FFR 寄存器中此前不可访问的位，以及 SME ZA 存储和 ZT0 寄存器，在下一次使用之前被复位为零。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BRMMV</sub>  
<div id="brmmv">

系统软件向较低特权软件提供一个最大 VL，后者可以进一步限制 VL。然而，系统软件必须按照其提供的最大 VL 进行初始化和上下文切换，并且不应对较低特权软件正在使用的任何较小长度做任何假设。例如，如果 Hypervisor 向某个 VM 暴露的 VL 为 512，该 VM 可以选择将 VL 限制为 256。该 Hypervisor 仍必须保存和恢复 512 位的向量，以防止值在 VM 之间泄漏，因为该 VM 之后可能将其 SVL 提升到 512，并且必须不能观察到由其他软件在寄存器新可见的高位部分中创建的值。

</div>

</div>

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-1-Maximum-implemented-SVE-vector-lengths?lang=en#beiceffjj1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-1-Maximum-implemented-SVE-vector-lengths?lang=en#beiceffjj1">已实现的最大 SVE 向量长度</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">流式 SVE 模式</a>。
