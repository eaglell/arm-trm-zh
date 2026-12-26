#### ​A1.4 Supported data types

#### A1.4 支持的数据类型

Arm 架构支持以下整数数据类型：

字节（Byte）  
8 位。

半字（Halfword）  
16 位。

字（Word）  
32 位。

双字（Doubleword）  
64 位。

四字（Quadword）  
128 位。

该架构还支持以下浮点数据类型：

- 半精度（Half-precision）。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-3-Half-precision-floating-point-formats?lang=en#bhbcbhfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-3-Half-precision-floating-point-formats?lang=en#bhbcbhfd">半精度浮点格式</a>。

- 单精度（Single-precision）。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-4-Single-precision-floating-point-format?lang=en#bgbebhjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-4-Single-precision-floating-point-format?lang=en#bgbebhjf">单精度浮点格式</a>。

- 双精度（Double-precision）。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-5-Double-precision-floating-point-format?lang=en#bgbcbhif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-5-Double-precision-floating-point-format?lang=en#bgbcbhif">双精度浮点格式</a>。

- BFloat16。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-6-BFloat16-floating-point-format?lang=en#babidcii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-6-BFloat16-floating-point-format?lang=en#babidcii">BFloat16 浮点格式</a>。

- 8 位浮点。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-7-FP8-floating-point-formats?lang=en#fp8_floatingpoint_formats" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-7-FP8-floating-point-formats?lang=en#fp8_floatingpoint_formats">FP8 浮点格式</a>。

<!-- -->

该架构还支持向量（vector），即一个寄存器保存由多个元素组成的向量，每个元素大小和数据类型都相同。参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#babbbecb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#babbbecb">高级 SIMD 向量格式</a>和<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#babffcdbj1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#babffcdbj1">SVE 向量格式</a>。

该架构提供以下寄存器堆：

- 通用寄存器堆。

- SIMD&FP 寄存器堆。

- 若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> 或 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a>，则提供 SVE 可伸缩向量寄存器堆和 SVE 可伸缩断言（predicate）寄存器堆。

- 若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a>，则提供可伸缩的 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1">ZA 存储</a>。

- 若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a>，则提供 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-13-SME2-ZT0-register?lang=en#beicdfdef8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-13-SME2-ZT0-register?lang=en#beicdfdef8">SME2 ZT0 寄存器</a>。

<!-- -->

在上述每种寄存器堆中，可能的寄存器宽度取决于执行状态。

在 AArch64 状态中：

- 通用寄存器堆包含 64 位寄存器：

  - 许多指令既可以按 64 位寄存器访问这些寄存器，也可以仅使用低 32 位按 32 位寄存器访问。

- SIMD&FP 寄存器堆包含 128 位寄存器：

  - 虽然 AArch64 向量寄存器支持 128 位向量，但有效向量长度可以是 64 位或 128 位，取决于所使用的 A64 指令编码，参见<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-2-Structure-of-the-A64-assembler-language/-C1-2-3-Instruction-Mnemonics?lang=en#chdiadbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-2-Structure-of-the-A64-assembler-language/-C1-2-3-Instruction-Mnemonics?lang=en#chdiadbc">指令助记符</a>。

- SVE 可伸缩向量寄存器堆包含 <span class="small">IMPLEMENTATION DEFINED</span> 宽度的寄存器：

  - SVE 可伸缩向量寄存器的宽度为 <span class="small">IMPLEMENTATION DEFINED</span>，且是 2 的幂，最小 128 位，最大 2048 位。

  - 一个实现中的所有 SVE 可伸缩向量寄存器都具有相同的宽度。

- SVE 可伸缩断言寄存器堆包含 <span class="small">IMPLEMENTATION DEFINED</span> 宽度的寄存器：

  - SVE 断言寄存器的宽度为 <span class="small">IMPLEMENTATION DEFINED</span>，且是 2 的幂，最小 16 位，最大 256 位。

- SME 可伸缩 ZA 存储是一个按字节组织的二维数组。参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1">ZA 存储</a>。

- SME2 ZT0 寄存器为 512 位。参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-13-SME2-ZT0-register?lang=en#beicdfdef8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-13-SME2-ZT0-register?lang=en#beicdfdef8">SME2 ZT0 寄存器</a>。

<!-- -->

关于 AArch64 状态中各寄存器堆的更多信息，参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beidccbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beidccbc">AArch64 执行状态中的寄存器</a>。

在 AArch32 状态中：

- 通用寄存器堆包含 32 位寄存器：

  - 两个 32 位寄存器可以支持一个双字（doubleword）。

  - 支持向量格式化（vector formatting），参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbejcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbejcf">图 A1-4</a>。

- SIMD&FP 寄存器堆包含 64 位寄存器：

  - AArch32 状态不支持四字（quadword）整数或浮点数据类型。

> #### 注
>
> 两个连续的 64 位寄存器可以用作一个 128 位寄存器。

关于 AArch32 状态中各寄存器堆的更多信息，参见<a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beidfbdj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beidfbdj">AArch32 状态中的通用寄存器和 PC</a>。
