##### ​B2.9.3 数据字节序

##### B2.9.3 数据字节序

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>.E0E 可在 EL1 或更高异常级别配置，它决定了在 EL0 执行时的数据字节序。当 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值</a>（Effective value）为 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} 的值为 {1, 1} 时，该控制由 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>.E0E 提供。

用于字节序转换的数据大小：

- 对于 SIMD 和浮点寄存器以及通用寄存器的加载与存储，是被加载或存储的数据值的大小。

- 对于 SIMD 元素和数据结构的加载与存储，是被加载或存储的数据元素的大小。更多信息请参见<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#chdiiiag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#chdiiiag">SIMD 操作中的字节序</a>。

> #### 注
>
> 这意味着 Armv8 架构引入了对 128 位字节序转换的要求。

###### B2.9.3.1 在通用寄存器、SIMD 和浮点寄存器或 SVE 可伸缩向量寄存器中反转字节的指令

应用程序或设备驱动程序可能需要与内存映射的外设寄存器或共享内存结构交互，而这些寄存器或结构的字节序与其内部数据结构的字节序不同。类似地，操作系统的字节序也可能与外设寄存器或共享内存的字节序不匹配。在这些情况下，PE 需要一种高效的方法来显式地转换数据的字节序。

<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#tbl_chdcfhhe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#tbl_chdcfhhe">表 B2-1</a> 展示了提供该功能的指令：

<div>

| 功能                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 指令                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 说明                                            |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| 反转 32 位字或多个字中的字节<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#fn_tbl_chdcfhhe_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#fn_tbl_chdcfhhe_a"><sup>a</sup></a> | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-346-REV32?lang=en#isa_rev32_int" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-346-REV32?lang=en#isa_rev32_int">REV32</a>                                                                                                                         | 用于通用寄存器                                   |
| 反转整个寄存器中的字节                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-344-REV?lang=en#isa_rev" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-344-REV?lang=en#isa_rev">REV</a>                                                                                                                                           | 用于通用寄存器                                   |
| 反转 16 位半字中的字节                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-345-REV16?lang=en#isa_rev16_int" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-345-REV16?lang=en#isa_rev16_int">REV16</a>                                                                                                                         | 用于通用寄存器                                   |
| 反转向量双字中的元素                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-268-REV64?lang=en#isa_rev64_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-268-REV64?lang=en#isa_rev64_advsimd">REV64</a> | 用于 SIMD 和浮点寄存器                           |
| 反转向量字中的元素                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-346-REV32?lang=en#isa_rev32_int" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-346-REV32?lang=en#isa_rev32_int">REV32</a>                                                                                                                         | 用于 SIMD 和浮点寄存器                           |
| 反转向量半字中的元素                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-345-REV16?lang=en#isa_rev16_int" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-345-REV16?lang=en#isa_rev16_int">REV16</a>                                                                                                                         | 用于 SIMD 和浮点寄存器                           |
| 反转元素内的字节/半字/字，带谓词                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-553-REVB--REVH--REVW?lang=en#isa_revb_z_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-553-REVB--REVH--REVW?lang=en#isa_revb_z_z">REVB, REVH, REVW</a>                                                                                                              | 用于 SVE 可伸缩向量寄存器                       |

表 B2-1 字节反转指令

<div>

<span id="fn_tbl_chdcfhhe_a">a.</span> 可以对多个字进行操作。

</div>

</div>

###### B2.9.3.2 SIMD 操作中的字节序

SIMD 元素加载/存储指令在内存与 SIMD 和浮点寄存器堆之间传送元素向量。指令同时指定传送的长度和被传送数据元素的大小。该信息用于在大端和小端系统中都正确地加载和存储数据。

例如：

        LD1 {V0.4H}, [X1]

该指令将四个 16 位值加载到 64 位寄存器中。这四个元素按数组顺序出现在寄存器中，编号最低的元素取自最低的地址。元素内字节的顺序取决于字节序配置，如<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#fig_chdjbdhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#fig_chdjbdhb">图 B2-3</a>所示。因此，无论字节序配置如何，寄存器中元素的顺序都是相同的。

<div id="fig_chdjbdhb" class="documents-fignone">

<div>

<span class="documents-figcap">图 B2-3 SIMD 字节顺序示例</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b92?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b92" alt="SIMD byte order example" />

</div>

<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1"><code>BigEndian</code></a>`()` 伪代码函数判断数据的当前字节序。

<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse"><code>BigEndianReverse</code></a>`()` 伪代码函数反转位串（bitstring）的字节序。

<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1"><code>BigEndian</code></a>`()` 和 <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse"><code>BigEndianReverse</code></a>`()` 函数定义于<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode">A-profile 架构伪代码</a>中。

###### B2.9.3.3 SVE 操作中的字节序

<div class="documents-inline-definition-list">

R <sub>VDGQK</sub>  
<div id="vdgqk">

SIMD 加载和存储指令的字节与元素顺序规则适用于 SVE 加载和存储指令。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RFQJP</sub>  
<div id="rfqjp">

SVE 加载和存储指令执行的内存访问的数据字节序适用附加规则。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CNKCL</sub>  
<div id="cnkcl">

对于带谓词的 SVE 向量元素和结构加载与存储指令，使用内存元素访问大小执行字节序转换。字节序转换不使用向量元素的大小。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QHXPL</sub>  
<div id="qhxpl">

对于不带谓词的 SVE 向量寄存器加载与存储指令，向量字节元素按元素编号递增的顺序传送，不进行任何字节序转换。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RWLXY</sub>  
<div id="rwlxy">

对于不带谓词的 SVE 谓词寄存器加载与存储指令，来自谓词的每 8 位作为一个字节，按元素编号递增的顺序传送，不进行任何字节序转换。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YGSBQ</sub>  
<div id="ygsbq">

执行 SVE 加载指令时，字节序转换发生在任何向向量元素的符号扩展或零扩展之前。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KYRQW</sub>  
<div id="kyrqw">

执行 SVE 存储指令时，字节序转换发生在从向量元素到内存元素访问大小的任何截断之后。

</div>

</div>
