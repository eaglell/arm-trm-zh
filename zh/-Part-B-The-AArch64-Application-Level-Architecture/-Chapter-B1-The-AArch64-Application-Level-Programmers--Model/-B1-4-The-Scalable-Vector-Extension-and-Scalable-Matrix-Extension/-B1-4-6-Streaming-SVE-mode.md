##### ​B1.4.6 流式 SVE 模式

##### B1.4.6 流式 SVE 模式

<div class="documents-inline-definition-list">

R <sub>XDPXS</sub>  
<div id="xdpxs">

实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> 的 PE 具有流式 SVE 模式（Streaming SVE mode）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZTTNW</sub>  
<div id="zttnw">

在流式 SVE 模式下：

- SME 和 SME2 指令访问流式 SVE 寄存器状态（Streaming SVE register state），其包括：

  - SVE 可伸缩向量寄存器 Z0 到 Z31。

  - SVE 谓词寄存器 P0 到 P15。

  - SVE First Fault 寄存器 FFR（若实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64">FEAT_SME_FA64</a> 且在当前异常级别启用）。

- 可以切换 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.ZA，以按需启用和禁用 ZA 存储（ZA storage）和 ZT0 寄存器。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RSWFQ</sub>  
<div id="rswfq">

当 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.SM 的有效值以任何方式从 0 变为 1 时，会执行一次进入流式 SVE 模式的操作，并且流式 SVE 寄存器状态的所有已实现位都被置零。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KFRQZ</sub>  
<div id="kfrqz">

当 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.SM 的有效值以任何方式从 1 变为 0 时，会执行一次退出流式 SVE 模式的操作，并且在新进入的模式下，SVE 可伸缩向量寄存器、SVE 谓词寄存器和 FFR 的所有已实现位都被置零。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NHNFF</sub>  
<div id="nhnff">

合法（legal）指令是指在 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.{SM, ZA} 处于所需状态时架构允许其执行的指令，除非其在当前异常级别的执行被某个可配置的陷入（trap）或启用（enable）所阻止。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HZFSG</sub>  
<div id="hzfsg">

非法（illegal）指令是指当 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.SM 和 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.ZA 未处于所需状态时，PE 尝试执行它会导致取一个 SME 非法指令异常（SME illegal instruction exception）的指令，除非其在当前异常级别的执行被更高优先级的可配置陷入或启用所阻止。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VJZBC</sub>  
<div id="vjzbc">

在流式 SVE 模式下：

- 流式 SVE 寄存器状态是有效的，访问该状态的 SME 和 SME2 指令是合法的。

- 当 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.ZA 为 1 时，访问 ZA 存储或 ZT0 寄存器的 SME 和 SME2 指令是合法的。

- 不访问 ZA 存储或 ZT0 寄存器的 SME 和 SME2 指令是合法的。

- 访问 SVE 可伸缩向量寄存器或与其编号对应的 SIMD&FP 寄存器的合法指令，访问的是流式 SVE 寄存器状态。

- 若 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64">FEAT_SME_FA64</a> 未实现或未在当前异常级别启用，则以下指令是非法的：

  - 部分 SVE 和 SVE2 指令。<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions?lang=en#autogen_instructions_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions?lang=en#autogen_instructions_sve">SVE 指令描述</a>中的各条指令描述说明了哪些是非法的。

  - 部分 Advanced SIMD 和浮点指令。<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions?lang=en#autogen_instructions_a64_fpasimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions?lang=en#autogen_instructions_a64_fpasimd">A64 Advanced SIMD 和浮点指令描述</a>中的各条指令描述说明了哪些是合法的。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XBBFD</sub>  
<div id="xbbfd">

当 PE 不处于流式 SVE 模式时：

- 流式 SVE 寄存器状态无效，访问该状态的 SME 和 SME2 指令是非法的。

- 当 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.ZA 为 1 时：

  - 访问 ZA 存储的 SME `LDR`（数组向量）、`STR`（数组向量）和 `ZERO`（tile）指令是合法的。所有其他访问 ZA 存储的指令都是非法的。

  - 访问 ZT0 寄存器的 SME2 `LDR`（表）、`STR`（表）和 `ZERO`（表）指令是合法的。所有其他访问 ZT0 寄存器的指令都是非法的。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TDSPN</sub>  
<div id="tdspn">

在流式 SVE 模式下，若 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64">FEAT_SME_FA64</a> 未实现或未在当前异常级别启用，以下指令可能会被显著延迟：

- 依赖于从向量或 SIMD&FP 寄存器源生成并写入通用目标寄存器、谓词目标寄存器或 NZCV 条件标志的结果的指令。

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions?lang=en#autogen_instructions_a64_fpasimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions?lang=en#autogen_instructions_a64_fpasimd">A64 Advanced SIMD 和浮点指令描述</a>与 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions?lang=en#autogen_instructions_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions?lang=en#autogen_instructions_sve">SVE 指令描述</a>中各指令描述的操作信息（Operational information）一节说明了哪些指令受影响。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MHTLZ</sub>  
<div id="mhtlz">

当 <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.SM 的有效值以任何方式从 0 变为 1 或从 1 变为 0 时，<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> 被设置为值 `0x0000_0000_0800_009F`，将所有累积状态位（cumulative status bit）置 1。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YTZVD</sub>  
<div id="ytzvd">

涉及 SVE 可伸缩向量寄存器 Z0-Z31 的值的陈述，隐含地也涉及由 SIMD&FP 寄存器名 V0-V31、Q0-Q31、D0-D31、S0-S31、H0-H31 和 B0-B31 访问的这些寄存器的低位部分。

</div>

</div>

另见：

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beidccbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beidccbc">AArch64 执行状态中的寄存器</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9">关于 PSTATE.ZA</a>。

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE/-B1-3-1-Accessing-PSTATE-fields-at-EL0?lang=en#beibigdgb2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE/-B1-3-1-Accessing-PSTATE-fields-at-EL0?lang=en#beibigdgb2">在 EL0 访问 PSTATE 字段</a>。

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">流式 SVE 模式下的浮点行为</a>。
