##### ​B1.4.13 SME2 ZT0 寄存器

##### B1.4.13 SME2 ZT0 寄存器

<div class="documents-inline-definition-list">

R <sub>KHZMV</sub>  
<div id="khzmv">

实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> 的 PE 具有一个 512 位的寄存器 *ZT0*，用于保存查找表（lookup table）。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WDJBC</sub>  
<div id="wdjbc">

ZT0 寄存器保存 8 位、16 位或 32 位的查找表元素，这些元素存储在 32 位表项（table entry）的最低有效位中。寄存器中编号最低的 32 位保存表项 0。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JQXLS</sub>  
<div id="jqxls">

可以使用来自某个源 Z*n* SVE 可伸缩向量寄存器的指定部分中完全打包（fully packed）的 2 位或 4 位索引来访问 ZT0 寄存器查找表。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BRRGG</sub>  
<div id="brrgg">

当 ZT0 寄存器查找表由 2 位索引寻址时，可以访问给定元素大小的 4 个（0-3）不同表元素。当查找表由 4 位索引寻址时，可以访问给定元素大小的 16 个（0-15）不同表元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JKYRB</sub>  
<div id="jkyrb">

被索引的 8 位、16 位或 32 位表元素从 ZT0 寄存器中读出，并打包到 SVE Z 向量或 Z 多向量操作数的连续或跨步元素中。

</div>

</div>

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9">关于 PSTATE.ZA</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">流式 SVE 模式</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE/-B1-3-1-Accessing-PSTATE-fields-at-EL0?lang=en#beibigdgb2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE/-B1-3-1-Accessing-PSTATE-fields-at-EL0?lang=en#beibigdgb2">在 EL0 访问 PSTATE 字段</a>。
