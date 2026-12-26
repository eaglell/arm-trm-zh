##### ​A1.3.4 Arm Debug

##### A1.3.4 Arm 调试

Armv8 及以后的架构支持以下两种调试模型：

自托管调试（Self-hosted debug）  
在该模型中，PE 产生*调试异常（debug exception）*。调试异常是 Armv8 异常模型的一部分。

外部调试（External debug）  
在该模型中，*调试事件（debug event）*使 PE 进入*调试状态（Debug state）*。在调试状态下，PE 由外部调试器控制。

所有 Armv8 及以后的实现都支持这两种模型。特定用户选择哪种模型，取决于产品设计开发生命周期不同阶段的调试需求。例如，在硬件实现调试和操作系统启动（OS bring-up）阶段可以使用外部调试，而在应用程序开发阶段可以使用自托管调试。

关于自托管调试的更多信息：

- 在 AArch64 状态中，参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug?lang=en#bcgefacd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug?lang=en#bcgefacd">AArch64 自托管调试</a>。
- 在 AArch32 状态中，参见 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug?lang=en#g2bcgefacd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug?lang=en#g2bcgefacd">AArch32 自托管调试</a>。

<!-- -->

关于外部调试的更多信息，参见<a href="/documentation/ddi0487/na/-Part-H-External-Debug?lang=en#part_external_debug" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug?lang=en#part_external_debug">外部调试</a>。
