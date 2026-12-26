##### ​B1.4.6 Streaming SVE mode

##### B1.4.6 Streaming SVE mode

<div class="documents-inline-definition-list">

R <sub>XDPXS</sub>  
<div id="xdpxs">

A PE with <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> has *Streaming SVE mode*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZTTNW</sub>  
<div id="zttnw">

In Streaming SVE mode:

- SME and SME2 instructions access *Streaming SVE register state*, which comprises:

  - SVE scalable vector registers, Z0 to Z31.

  - SVE predicate registers, P0 to P15.

  - SVE First Fault register, FFR, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64">FEAT_SME_FA64</a> is implemented and enabled at the current Exception level.

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.ZA can be toggled, to enable and disable the *ZA storage* and *ZT0 register* as required.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RSWFQ</sub>  
<div id="rswfq">

When the Effective value of <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.SM is changed by any method from 0 to 1, an entry to Streaming SVE mode is performed, and all implemented bits of Streaming SVE register state are set to zero.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KFRQZ</sub>  
<div id="kfrqz">

When the Effective value of <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.SM is changed by any method from 1 to 0, an exit from Streaming SVE mode is performed, and in the newly-entered mode, all implemented bits of the SVE scalable vector registers, SVE predicate registers, and FFR, are set to zero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NHNFF</sub>  
<div id="nhnff">

A *legal* instruction is an instruction that the architecture permits execution of when <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.{SM, ZA} are in the required state, unless its execution at the current Exception level is prevented by a configurable trap or enable.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HZFSG</sub>  
<div id="hzfsg">

An *illegal* instruction is an instruction whose attempted execution by a PE when <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.SM and <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.ZA are not in the required state causes an *SME illegal instruction exception* to be taken, unless its execution at the current Exception level is prevented by a higher-priority configurable trap or enable.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VJZBC</sub>  
<div id="vjzbc">

In Streaming SVE mode:

- Streaming SVE register state is valid, and SME and SME2 instructions that access it are legal.

- When <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.ZA is 1, SME and SME2 instructions that access ZA storage or the ZT0 register are legal.

- SME and SME2 instructions that do not access ZA storage or the ZT0 register are legal.

- Legal instructions that access the SVE scalable vector registers or their correspondingly numbered SIMD&FP registers access Streaming SVE register state.

- The following are illegal if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64">FEAT_SME_FA64</a> is not implemented or not enabled at the current Exception level:

  - Some SVE and SVE2 instructions. The individual instruction descriptions in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions?lang=en#autogen_instructions_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions?lang=en#autogen_instructions_sve">SVE Instruction Descriptions</a> describe which are illegal.

  - Some Advanced SIMD and Floating-point instructions. The individual instruction descriptions in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions?lang=en#autogen_instructions_a64_fpasimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions?lang=en#autogen_instructions_a64_fpasimd">A64 Advanced SIMD and Floating-point Instruction Descriptions</a> describe which are legal.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XBBFD</sub>  
<div id="xbbfd">

When the PE is not in Streaming SVE mode:

- Streaming SVE register state is not valid, and SME and SME2 instructions that access it are illegal.

- When <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.ZA is 1:

  - SME `LDR` (array vector), `STR` (array vector), and `ZERO` (tiles) instructions that access ZA storage are legal. All other instructions that access ZA storage are illegal.

  - SME2 `LDR` (table), `STR` (table), and `ZERO` (table) instructions that access the ZT0 register are legal. All other instructions that access the ZT0 register are illegal.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TDSPN</sub>  
<div id="tdspn">

In Streaming SVE mode, the following instructions might be significantly delayed if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64">FEAT_SME_FA64</a> is not implemented or not enabled at the current Exception level:

- Instructions that are dependent on results generated from vector or SIMD&FP register sources written to a general-purpose destination register, a predicate destination register, or the NZCV condition flags.

The Operational information sections of instruction descriptions in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions?lang=en#autogen_instructions_a64_fpasimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions?lang=en#autogen_instructions_a64_fpasimd">A64 Advanced SIMD and Floating-point Instruction Descriptions</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions?lang=en#autogen_instructions_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions?lang=en#autogen_instructions_sve">SVE Instruction Descriptions</a> describe which instructions are affected.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MHTLZ</sub>  
<div id="mhtlz">

When the Effective value of <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE?lang=en#beibiihah1">PSTATE</a>.SM is changed by any method from 0 to 1 or from 1 to 0, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> is set to the value `0x0000_0000_0800_009F`, setting all the cumulative status bits to 1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YTZVD</sub>  
<div id="ytzvd">

Statements which refer to the value of the SVE scalable vector registers, Z0-Z31, implicitly also refer to the lower bits of those registers accessed by the SIMD&FP register names V0-V31, Q0-Q31, D0-D31, S0-S31, H0-H31, and B0-B31.

</div>

</div>

See also:

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beidccbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beidccbc">Registers in AArch64 Execution state</a>.

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9">About PSTATE.ZA</a>.

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE/-B1-3-1-Accessing-PSTATE-fields-at-EL0?lang=en#beibigdgb2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE/-B1-3-1-Accessing-PSTATE-fields-at-EL0?lang=en#beibigdgb2">Accessing PSTATE fields at EL0</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D22-The-Scalable-Matrix-Extension/-D22-5-Floating-point-behaviors-in-Streaming-SVE-mode?lang=en#babffjjbb5">Floating-point behaviors in Streaming SVE mode</a>.
