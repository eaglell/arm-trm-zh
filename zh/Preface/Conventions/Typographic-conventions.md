#### 排版
约定

##### 排版约定

排版约定如下：

*斜体（italic）*  
用于引入专用术语，并表示引用。

粗体（bold）  
用于表示信号名，并在适当场合用于描述性列表中的术语。

`等宽（monospace）`  
用于汇编语法描述、伪代码和源代码示例。

也用于正文中的指令助记符，以及对汇编语法描述、伪代码和源代码示例中出现的其他条目的引用。

小型大写字母（SMALL CAPITALS）  
用于正文中少数具有特定技术含义、且在<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary">术语表</a>中定义的术语。

彩色文字  
表示链接。链接可以是：

- URL，例如 <https://support.arm.com>。

- 指向某一章或附录、某个术语表条目、或手册中定义该彩色术语之小节的链接，例如 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babfdijc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babfdijc">简单顺序执行</a>或 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>。

{ 和 }  
花括号 { 和 } 有两种截然不同的用途：

可选项  
在语法描述中，花括号括起可选项。在下面的示例中，它们表示 `<shift>`参数是可选的：

        ADD <Wd|WSP>, <Wn|WSP>, #<imm>{, <shift>}

类似地，花括号也可用于一般化的字段描述，例如 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.{I}PS 指 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a> 寄存器中名为 IPS 或 PS 的字段。

项的集合  
花括号可用于括起集合。例如，<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} 指由两个寄存器字段构成的集合，即 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H 和 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE。

注（Notes）  
注的格式如下：

> #### 注
>
> 这是一个注。

在本手册中，注仅用于提供附加信息，通常用于帮助理解正文。虽然注可能会重复手册中其他位置给出的架构信息，但注绝不提供架构定义的任何部分。
