##### ​A1.3.2 The instruction sets

##### A1.3.2 指令集

可用的指令集取决于执行状态：

AArch64  
AArch64 状态支持单一指令集，称为 A64。这是一个使用 32 位指令编码的定长指令集。

关于 A64 指令集的信息，参见<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview?lang=en#cegchbda" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview?lang=en#cegchbda">A64 指令集概述</a>。

若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a>，则 A64 指令集支持可伸缩向量指令。参见<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-1-About-the-SVE-instructions?lang=en#cihfhbgig3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-1-About-the-SVE-instructions?lang=en#cihfhbgig3">关于 SVE 指令</a>。

若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a>，则 A64 指令集支持可伸缩矩阵指令。参见<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-1-About-the-SME-instructions?lang=en#about_sme_instructions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-1-About-the-SME-instructions?lang=en#about_sme_instructions">关于 SME 指令</a>。

<!-- -->

AArch32  
AArch32 状态支持以下指令集：

A32  
这是使用 32 位指令编码的定长指令集。

T32  
这是同时使用 16 位和 32 位指令编码的变长指令集。

在以往的文档中，这些指令集被称为 ARM 和 Thumb<sup>®</sup> 指令集。Armv8 和 Armv9 对这两个指令集都进行了扩展。在 AArch32 状态中，指令集状态（Instruction set state）决定 PE 执行的指令集。

关于 T32 和 A32 指令集的信息，参见<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview?lang=en#instover" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview?lang=en#instover">AArch32 指令集概述</a>。

这些指令集支持 SIMD 和标量浮点指令。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support?lang=en#cfifbffd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support?lang=en#cfifbffd">浮点支持</a>。
