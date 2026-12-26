##### ​B2.4.7 Streaming SVE 模式内存排序
松弛

##### B2.4.7 Streaming SVE 模式内存排序松弛

<div class="documents-inline-definition-list">

R <sub>HBBTV</sub>  
<div id="hbbtv">

若一对内存读取访问同一位置，且其中至少一个读取由 Advanced SIMD&FP 加载指令产生，则当 PE 处于 *Streaming SVE 模式*且未实现 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64">FEAT_SME_FA64</a> 或未在当前异常级别启用该特性时，对于给定的观察者，hazard-ordered-before 关系不适用于这一对读取。

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">Streaming SVE 模式</a>。

</div>

</div>
