##### ​B2.3.8 观察关系

##### B2.3.8 观察关系

Explicit-Observed-by（显式被观察于）  
若以下条件之一成立，则效应 E<sub>1</sub> *Explicit-Observed-by*（显式被观察于）效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个显式内存效应（Explicit Memory Effect）。

  - E<sub>2</sub> 从内存读取（Reads-from-memory）E<sub>1</sub>。

  - E<sub>1</sub> 和 E<sub>2</sub> 来自不同的处理单元（Processing Element）。

  - E<sub>2</sub> 是一个显式内存效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个显式内存效应。

  - E<sub>1</sub> 一致性先于（Coherence-before）E<sub>2</sub>。

  - E<sub>1</sub> 和 E<sub>2</sub> 来自不同的处理单元。

  - E<sub>2</sub> 是一个显式内存效应。

Tag-Observed-by（标签被观察于）  
若以下条件之一成立，则效应 E<sub>1</sub> *Tag-Observed-by*（标签被观察于）效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个显式内存写效应。

  - E<sub>2</sub> 从内存读取 E<sub>1</sub>。

  - E<sub>1</sub> 和 E<sub>2</sub> 来自不同的处理单元。

  - E<sub>2</sub> 是一个隐式标签内存读效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个隐式标签内存读效应。

  - E<sub>1</sub> 一致性先于 E<sub>2</sub>。

  - E<sub>1</sub> 和 E<sub>2</sub> 来自不同的处理单元。

  - E<sub>2</sub> 是一个显式内存写效应。

TLBUncacheable-coherence-before（TLB 不可缓存一致性先于）  
若以下所有条件均成立，则效应 E<sub>1</sub> *TLBUncacheable-coherence-before*（TLB 不可缓存一致性先于）效应 E<sub>2</sub>：

- E<sub>1</sub> 是一个隐式 TTD 内存读效应。

- E<sub>1</sub> 转换内在先于（Translation-intrinsically-before）E<sub>3</sub>。

- E<sub>3</sub> 是一个 TLBUncacheable 错误效应（TLBUncacheable Fault Effect）。

- E<sub>1</sub> 一致性先于 E<sub>2</sub>。

- 以下条件之一成立：

  - E<sub>2</sub> 是一个显式内存写效应。

  - E<sub>2</sub> 是一个隐式 TTD 内存写效应。

Hardware-Update-coherence-before（硬件更新一致性先于）  
若以下所有条件均成立，则效应 E<sub>1</sub> *Hardware-Update-coherence-before*（硬件更新一致性先于）效应 E<sub>2</sub>：

- E<sub>1</sub> 是一个显式内存读效应。

- E<sub>1</sub> 一致性先于 E<sub>2</sub>。

- E<sub>2</sub> 是一个隐式 TTD 内存写效应。

<span id="tlbi_coherence_before">TLBI-coherence-before（TLBI 一致性先于）</span>  
若以下所有条件均成立，则效应 E<sub>1</sub> *TLBI-coherence-before*（TLBI 一致性先于）效应 E<sub>2</sub>：

- E<sub>1</sub> 是一个 TLBI 效应。

- E<sub>1</sub> TLBI 先于（TLBI-before）E<sub>3</sub>。

- E<sub>3</sub> 是一个隐式 TTD 内存读效应。

- E<sub>3</sub> 一致性先于 E<sub>2</sub>。

- E<sub>2</sub> 是一个内存写效应（Memory Write Effect）。

TTD-Observed-by（TTD 被观察于）  
若以下条件之一成立，则效应 E<sub>1</sub> *TTD-Observed-by*（TTD 被观察于）效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个隐式 TTD 内存效应。

  - E<sub>2</sub> 从内存读取 E<sub>1</sub>。

- 以下所有条件均成立：

  - E<sub>2</sub> 从内存读取 E<sub>1</sub>。

  - E<sub>2</sub> 是一个隐式 TTD 内存效应。

- E<sub>1</sub> TLBUncacheable-coherence-before E<sub>2</sub>。

- E<sub>1</sub> Hardware-Update-coherence-before E<sub>2</sub>。

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个隐式 TTD 内存写效应。

  - E<sub>1</sub> 一致性先于 E<sub>2</sub>。

  - E<sub>2</sub> 是一个内存写效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个内存写效应。

  - E<sub>1</sub> 一致性先于 E<sub>2</sub>。

  - E<sub>2</sub> 是一个隐式 TTD 内存写效应。

- E<sub>1</sub> TLBI-coherence-before E<sub>2</sub>。

IC-Coherence-before（IC 一致性先于）  
若以下条件之一成立，则效应 E<sub>1</sub> *IC-coherence-before*（IC 一致性先于）效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值</a>（Effective value）为 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC 为 0。

  - <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值</a>为 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.IDC 为 0。

  - E<sub>1</sub> 是一个 IC 效应（IC Effect）。

  - E<sub>1</sub> IC 先于（IC-before）E<sub>3</sub>。

  - E<sub>3</sub> 是一个隐式指令内存读效应（Implicit Instruction Memory Read Effect）。

  - E<sub>3</sub> 一致性先于 E<sub>4</sub>。

  - E<sub>4</sub> 是一个内存写效应。

  - E<sub>4</sub> DC 先于（DC-before）E<sub>2</sub>。

  - E<sub>2</sub> 是一个 DC CVAU 效应。

- 以下所有条件均成立：

  - <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值</a>为 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC 为 0。

  - <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值</a>为 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.IDC 为 1。

  - E<sub>1</sub> 是一个 IC 效应。

  - E<sub>1</sub> IC 先于 E<sub>3</sub>。

  - E<sub>3</sub> 是一个隐式指令内存读效应。

  - E<sub>3</sub> 一致性先于 E<sub>2</sub>。

  - E<sub>2</sub> 是一个内存写效应。

- 以下所有条件均成立：

  - <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值</a>为 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC 为 1。

  - <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值</a>为 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.IDC 为 1。

  - E<sub>1</sub> 是一个隐式指令内存读效应。

  - E<sub>1</sub> 一致性先于 E<sub>2</sub>。

  - E<sub>2</sub> 是一个内存写效应。

Instruction-Observed-by（指令被观察于）  
若以下条件之一成立，则效应 E<sub>1</sub> *Instruction-Observed-by*（指令被观察于）效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - E<sub>2</sub> 从内存读取 E<sub>1</sub>。

  - E<sub>2</sub> 是一个隐式指令内存读效应。

- E<sub>1</sub> IC 先于 E<sub>2</sub>。

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个 DC CVAU 效应。

  - E<sub>1</sub> DC 先于 E<sub>2</sub>。

  - E<sub>2</sub> 是一个内存写效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是一个内存写效应。

  - E<sub>1</sub> DC 先于 E<sub>2</sub>。

  - E<sub>2</sub> 是一个 DC CVAU 效应。

- E<sub>1</sub> IC-coherence-before E<sub>2</sub>。

Observed-by（被观察于）  
若以下条件之一成立，则效应 E<sub>1</sub> *Observed-by*（被观察于）效应 E<sub>2</sub>：

- E<sub>1</sub> Explicit-Observed-by E<sub>2</sub>，或被观察于与 E<sub>2</sub> 属于同一单副本原子（single-copy-atomic）分组的某个效应。

- E<sub>1</sub> Tag-Observed-by E<sub>2</sub>，或被观察于与 E<sub>2</sub> 属于同一单副本原子分组的某个效应。

- E<sub>1</sub> TTD-Observed-by E<sub>2</sub>。

- E<sub>1</sub> Instruction-Observed-by E<sub>2</sub>。
