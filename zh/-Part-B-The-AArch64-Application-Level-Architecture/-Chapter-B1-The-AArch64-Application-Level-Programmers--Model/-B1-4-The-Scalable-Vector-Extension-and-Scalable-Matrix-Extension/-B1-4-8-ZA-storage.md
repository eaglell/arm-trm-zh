##### ​B1.4.8 ZA 存储

##### B1.4.8 ZA 存储

<div class="documents-inline-definition-list">

R <sub>FFWLL</sub>  
<div id="ffwll">

实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> 的 PE 具有 ZA 存储（ZA storage）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>JBVYJ</sub>  
<div id="jbvyj">

关于 SVL 位的向量中元素个数，有以下术语：

SVL <sub>B</sub>  
字节元素的个数，SVL ÷ 8。

SVL <sub>H</sub>  
半字元素的个数，SVL ÷ 16。

SVL <sub>S</sub>  
字元素的个数，SVL ÷ 32。

SVL <sub>D</sub>  
双字元素的个数，SVL ÷ 64。

SVL <sub>Q</sub>  
四字（quadword）元素的个数，SVL ÷ 128。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SSXPL</sub>  
<div id="ssxpl">

ZA 存储是一种架构寄存器状态，由 \[SVL<sub>B</sub> × SVL<sub>B</sub>\] 字节的二维 ZA 数组（ZA array）组成。

</div>

</div>

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9">关于 PSTATE.ZA</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE/-B1-3-1-Accessing-PSTATE-fields-at-EL0?lang=en#beibigdgb2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE/-B1-3-1-Accessing-PSTATE-fields-at-EL0?lang=en#beibigdgb2">在 EL0 访问 PSTATE 字段</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">流式 SVE 模式</a>。
