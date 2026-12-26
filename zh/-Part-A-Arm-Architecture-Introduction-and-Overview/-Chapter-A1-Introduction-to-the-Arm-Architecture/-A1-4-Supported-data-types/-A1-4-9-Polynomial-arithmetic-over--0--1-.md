##### ​A1.4.9 Polynomial arithmetic over {0,
1}

##### A1.4.9 {0, 1} 上的多项式算术

某些对 SIMD&FP 寄存器进行操作的 SIMD 指令可以对 {0, 1} 上的多项式进行操作，参见<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types?lang=en#babhibee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types?lang=en#babhibee">支持的数据类型</a>。多项式数据类型表示关于 x 的多项式，形式为 b<sub>n-1</sub>x<sup>n-1</sup> + … + b<sub>1</sub>x + b<sub>0</sub>，其中 b<sub>k</sub> 是该值的 bit\[k\]。

系数 0 和 1 按布尔算术的规则进行运算：

- 0 + 0 = 1 + 1 = 0。

- 0 + 1 = 1 + 0 = 1。

- 0 × 0 = 0 × 1 = 1 × 0 = 0。

- 1 × 1 = 1。

也就是说：

- 两个 {0, 1} 上的多项式相加等同于按位异或（exclusive-OR）。

- 两个 {0, 1} 上的多项式相乘等同于整数乘法，只是部分积之间做异或而不是相加。

A64、A32 和 T32 提供对 8 位值执行多项式乘法的指令。

- AArch32 参见 <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-147-VMUL--integer-and-polynomial-?lang=en#isa_vmul_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-147-VMUL--integer-and-polynomial-?lang=en#isa_vmul_i">VMUL (integer and polynomial)</a> 和 <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-149-VMULL--integer-and-polynomial-?lang=en#isa_vmull_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-149-VMULL--integer-and-polynomial-?lang=en#isa_vmull_i">VMULL (integer and polynomial)</a>。

- AArch64 参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-261-PMUL?lang=en#isa_pmul_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-261-PMUL?lang=en#isa_pmul_advsimd">PMUL</a> 和 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-262-PMULL--PMULL2?lang=en#isa_pmull_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-262-PMULL--PMULL2?lang=en#isa_pmull_advsimd">PMULL, PMULL2</a>。

密码扩展（Cryptographic Extension）增加了对 64 位值执行长多项式乘法的能力。参见 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-262-PMULL--PMULL2?lang=en#isa_pmull_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-262-PMULL--PMULL2?lang=en#isa_pmull_advsimd">PMULL, PMULL2</a>。

###### A1.4.9.1 多项式乘法的伪代码描述

在伪代码中，多项式加法由位串上的 EOR 操作来描述。

多项式乘法由<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-717-PolynomialMult?lang=en#asl_func_polynomialmult_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-717-PolynomialMult?lang=en#asl_func_polynomialmult_4"><code>PolynomialMult</code></a>`()` 函数描述，该函数在<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode">A-profile 架构伪代码</a>中定义。
