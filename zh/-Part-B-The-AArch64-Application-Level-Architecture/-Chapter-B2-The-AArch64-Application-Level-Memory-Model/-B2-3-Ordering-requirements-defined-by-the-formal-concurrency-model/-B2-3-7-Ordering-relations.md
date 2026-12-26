##### ​B2.3.7 顺序关系

##### B2.3.7 顺序关系

显式冒险有序先于（Explicit-hazard-ordered-before）  
若以下所有条件均成立，则效应 E<sub>1</sub> *显式冒险有序先于*效应 E<sub>2</sub>：

- E<sub>1</sub> 是显式内存读取效应（Explicit Memory Read Effect）。

- E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

- E<sub>1</sub> 和 E<sub>3</sub> 指向同一位置（Same Location）。

- E<sub>3</sub> 是显式内存读取效应。

- 以下任一条件成立：

  - E<sub>3</sub> 与 E<sub>4</sub> 属于同一单拷贝原子分组（single-copy-atomic grouping）。

  - E<sub>3</sub> 和 E<sub>4</sub> 是同一效应。

- E<sub>4</sub> 是显式内存读取效应。

- E<sub>4</sub> 一致性先于（Coherence-before）E<sub>5</sub>。

- E<sub>4</sub> 和 E<sub>5</sub> 来自不同的处理单元（Processing Element）。

- 以下任一条件成立：

  - E<sub>5</sub> 是显式内存写入效应（Explicit Memory Write Effect）。

  - E<sub>5</sub> 是隐式 TTD 内存写入效应（Implicit TTD Memory Write Effect）。

- 以下任一条件成立：

  - E<sub>5</sub> 与 E<sub>2</sub> 属于同一单拷贝原子分组。

  - E<sub>5</sub> 和 E<sub>2</sub> 是同一效应。

- 以下任一条件成立：

  - E<sub>2</sub> 是显式内存写入效应。

  - E<sub>2</sub> 是隐式 TTD 内存写入效应。

> #### Note
>
> 当 E<sub>1</sub> 或 E<sub>2</sub> 中的一个或两者均由 SVE 指令生成时，显式冒险有序先于关系不适用。

TTD 读取有序先于（TTD-read-ordered-before）  
若以下任一条件成立，则效应 E<sub>1</sub> *TTD 读取有序先于*效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - E<sub>1</sub> TLBI 先于（TLBI-before）E<sub>3</sub>。

  - E<sub>3</sub> 是 TLBI 效应（TLBI Effect）。

  - E<sub>3</sub> DSB 有序先于（DSB-ordered-before）E<sub>2</sub>。

- 以下所有条件均成立：

  - E<sub>1</sub> TLBI 先于 E<sub>3</sub>。

  - E<sub>3</sub> 是 TLBI 效应。

  - E<sub>3</sub> 指令取指屏障有序先于（Instruction-fetch-barrier-ordered-before）E<sub>2</sub>。

TTD 同一范围（TTD-in-same-scope）  
若以下任一条件成立，则效应 E<sub>1</sub> 与效应 E<sub>2</sub> *处于同一 TTD 范围*（TTD-in-same-scope）：

- 以下所有条件均成立：

  - E<sub>1</sub> 是隐式 TTD 内存读取效应（Implicit TTD Memory Read Effect）。

  - E<sub>1</sub> 转换内在先于（Translation-intrinsically-before）E<sub>3</sub>。

  - E<sub>3</sub> 是显式内存效应（Explicit Memory Effect）。

  - E<sub>3</sub> 和 E<sub>4</sub> 具有相同低位（Same Low-order Bits）。

  - E<sub>4</sub> 是显式内存效应。

  - E<sub>2</sub> 转换内在先于 E<sub>4</sub>。

  - E<sub>2</sub> 是隐式 TTD 内存读取效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是隐式 TTD 内存读取效应。

  - E<sub>1</sub> 转换内在先于 E<sub>3</sub>。

  - E<sub>3</sub> 是隐式标签内存读取效应（Implicit Tag Memory Read Effect）。

  - E<sub>3</sub> 和 E<sub>4</sub> 具有相同低位。

  - E<sub>4</sub> 是隐式标签内存读取效应。

  - E<sub>2</sub> 转换内在先于 E<sub>4</sub>。

  - E<sub>2</sub> 是隐式 TTD 内存读取效应。

<span id="tlbi_ordered_before">TLBI 有序先于（TLBI-ordered-before）</span>  
若以下任一条件成立，则效应 E<sub>1</sub> *TLBI 有序先于*效应 E<sub>2</sub>：

- E<sub>1</sub> TTD 读取有序先于 E<sub>2</sub>。

- 以下所有条件均成立：

  - E<sub>3</sub> 转换内在先于 E<sub>1</sub>。

  - E<sub>3</sub> TTD 读取有序先于 E<sub>2</sub>。

  - E<sub>3</sub> 和 E<sub>2</sub> 来自不同的处理单元。

- 以下所有条件均成立：

  - E<sub>1</sub> 与 E<sub>3</sub> 处于同一 TTD 范围。

  - E<sub>1</sub> 和 E<sub>3</sub> 在同一转换上下文（translation context）中生成。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> TTD 读取有序先于 E<sub>2</sub>。

  - E<sub>3</sub> 和 E<sub>2</sub> 来自不同的处理单元。

> #### Note
>
> TLBI 有序先于中提及“相同低位”的子句适用于如下情形：生成 E<sub>1</sub> 和 E<sub>4</sub> 的指令 I<sub>1</sub> 在程序顺序上位于生成 E<sub>3</sub> 和 E<sub>5</sub> 的指令 I<sub>2</sub> 之前，且 I<sub>1</sub> 和 I<sub>2</sub> 访问内存中相互重叠的字节。

指令读取有序先于（Instruction-read-ordered-before）  
若以下任一条件成立，则效应 E<sub>1</sub> *指令读取有序先于*效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - E<sub>1</sub> IC 先于（IC-before）E<sub>3</sub>。

  - E<sub>3</sub> 是 IC 效应（IC Effect）。

  - E<sub>3</sub> DSB 有序先于 E<sub>2</sub>。

- 以下所有条件均成立：

  - E<sub>1</sub> IC 先于 E<sub>3</sub>。

  - E<sub>3</sub> 是 IC 效应。

  - E<sub>3</sub> 指令取指屏障有序先于 E<sub>2</sub>。

- 以下所有条件均成立：

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC 的<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">有效值（Effective value）</a>为 1。

  - E<sub>1</sub> 一致性先于 E<sub>2</sub>。

IC 有序先于（IC-ordered-before）  
若以下所有条件均成立，则效应 E<sub>1</sub> *IC 有序先于*效应 E<sub>2</sub>：

- E<sub>1</sub> 是隐式指令内存读取效应（Implicit Instruction Memory Read Effect）。

- E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

- E<sub>3</sub> 是隐式指令内存读取效应。

- E<sub>3</sub> 指令读取有序先于 E<sub>2</sub>。

冒险有序先于（Hazard-ordered-before）  
若以下任一条件成立，则效应 E<sub>1</sub> *冒险有序先于*效应 E<sub>2</sub>：

- E<sub>1</sub> 显式冒险有序先于 E<sub>2</sub>。

- E<sub>1</sub> TLBI 有序先于 E<sub>2</sub>。

- E<sub>1</sub> IC 有序先于 E<sub>2</sub>。

<span id="ets_ordered_before">ETS 有序先于（ETS-ordered-before）</span>  
若以下任一条件成立，则效应 E<sub>1</sub> *ETS 有序先于*效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - 实现了 FEAT_ETS2。

  - E<sub>1</sub> 是显式内存效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 TLBUncacheable 故障效应（TLBUncacheable Fault Effect）。

  - E<sub>2</sub> 转换内在先于 E<sub>3</sub>。

  - E<sub>2</sub> 是隐式 TTD 内存读取效应。

- 以下所有条件均成立：

  - 实现了 FEAT_ETS3。

  - E<sub>1</sub> 是显式内存效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 MMU 故障效应（MMU Fault Effect）。

  - E<sub>2</sub> 转换内在先于 E<sub>3</sub>。

  - E<sub>2</sub> 是隐式 TTD 内存读取效应。

- 以下所有条件均成立：

  - 实现了 FEAT_ETS3。

  - E<sub>1</sub> 是显式内存效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是生成同步异常的 TagCheck 故障效应（TagCheck Fault Effect）。

  - E<sub>2</sub> 标签检查内在先于（Tag-check-intrinsically-before）E<sub>3</sub>。

  - E<sub>2</sub> 是隐式标签内存读取效应。

> #### Note
>
> 当 E<sub>1</sub> 由 Advanced SIMD、浮点、SVE 或 SME 指令生成时，ETS 有序先于关系不适用。当 E<sub>2</sub> 是为指令取指而生成的隐式 TTD 内存读取效应时，该关系同样不适用。

<span id="fetch_ordered_before">取指有序先于（Fetch-ordered-before）</span>  
若以下所有条件均成立，则效应 E<sub>1</sub> *取指有序先于*效应 E<sub>2</sub>：

- E<sub>1</sub> 是隐式指令内存读取效应。

- E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- E<sub>2</sub> 并非隐式指令内存读取效应。

<span id="scl_ordered_before">同一缓存行有序先于（Same-Cache-Line-ordered-before）</span>  
若以下任一条件成立，则效应 E<sub>1</sub> *同一缓存行有序先于*效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>1</sub> 和 E<sub>2</sub> 位于同一缓存行（Same Cache Line）。

  - E<sub>2</sub> 是 DC CVAU 效应（DC CVAU Effect）。

- 以下所有条件均成立：

  - E<sub>1</sub> 是 DC CVAU 效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>1</sub> 和 E<sub>2</sub> 位于同一缓存行。

  - E<sub>2</sub> 是显式内存效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是 DC CVAU 效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>1</sub> 和 E<sub>2</sub> 位于同一缓存行。

  - E<sub>2</sub> 是 DC CVAU 效应。

<span id="dsb_ordered_before">DSB 有序先于（DSB-ordered-before）</span>  
若以下任一条件成立，则效应 E<sub>1</sub> *DSB 有序先于*效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - 以下任一条件成立：

    - E<sub>1</sub> 是内存效应（Memory Effect）。

    - E<sub>1</sub> 是 DC CVAU 效应。

    - E<sub>1</sub> 是 IC 效应。

    - E<sub>1</sub> 是 TLBI 效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DSB FULL 效应（DSB FULL Effect）。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件均不成立：

    - E<sub>2</sub> 是隐式 TTD 内存效应（Implicit TTD Memory Effect）。

    - E<sub>2</sub> 是隐式指令内存读取效应。

- 以下所有条件均成立：

  - 实现了 FEAT_ETS2。

  - 以下任一条件成立：

    - E<sub>1</sub> 是内存效应。

    - E<sub>1</sub> 是 DC CVAU 效应。

    - E<sub>1</sub> 是 IC 效应。

    - E<sub>1</sub> 是 TLBI 效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DSB FULL 效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>2</sub> 是隐式 TTD 内存效应。

- 以下所有条件均成立：

  - 以下任一条件成立：

    - 以下所有条件均成立：

      - E<sub>1</sub> 是显式内存读取效应。

      - E<sub>1</sub> 并非由目的寄存器为 WZR 或 XZR 的原子指令生成。

    - 以下所有条件均成立：

      - E<sub>1</sub> 是隐式标签内存读取效应。

      - E<sub>1</sub> 和 E<sub>4</sub> 由同一条指令生成。

      - E<sub>4</sub> 是显式内存读取效应。

      - E<sub>4</sub> 并非由目的寄存器为 WZR 或 XZR 的原子指令生成。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DSB LD 效应（DSB LD Effect）。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件均不成立：

    - E<sub>2</sub> 是隐式 TTD 内存效应。

    - E<sub>2</sub> 是隐式指令内存读取效应。

- 以下所有条件均成立：

  - 实现了 FEAT_ETS2。

  - 以下任一条件成立：

    - 以下所有条件均成立：

      - E<sub>1</sub> 是显式内存读取效应。

      - E<sub>1</sub> 并非由目的寄存器为 WZR 或 XZR 的原子指令生成。

    - 以下所有条件均成立：

      - E<sub>1</sub> 是隐式标签内存读取效应。

      - E<sub>1</sub> 和 E<sub>4</sub> 由同一条指令生成。

      - E<sub>4</sub> 是显式内存读取效应。

      - E<sub>4</sub> 并非由目的寄存器为 WZR 或 XZR 的原子指令生成。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DSB LD 效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>2</sub> 是隐式 TTD 内存效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存写入效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DSB ST 效应（DSB ST Effect）。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件均不成立：

    - E<sub>2</sub> 是隐式 TTD 内存效应。

    - E<sub>2</sub> 是隐式指令内存读取效应。

- 以下所有条件均成立：

  - 实现了 FEAT_ETS2。

  - E<sub>1</sub> 是显式内存写入效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DSB ST 效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>2</sub> 是隐式 TTD 内存效应。

> #### Note
>
> 无论是否实现 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ets2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ets2">FEAT_ETS2</a>，当 E<sub>2</sub> 是为指令取指而生成的隐式 TTD 内存读取效应时，DSB 有序先于关系均不适用。

指令取指屏障有序先于（Instruction-fetch-barrier-ordered-before）  
若以下任一条件成立，则效应 E<sub>1</sub> *指令取指屏障有序先于*效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存读取效应。

  - 从 E<sub>1</sub> 到 E<sub>3</sub> 存在控制依赖（Control dependency）。

  - E<sub>3</sub> 是指令取指屏障效应（Instruction Fetch Barrier Effect）。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存读取效应。

  - 从 E<sub>1</sub> 到 E<sub>3</sub> 存在 Pick 控制依赖（Pick Control dependency）。

  - E<sub>3</sub> 是指令取指屏障效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存读取效应。

  - 从 E<sub>1</sub> 到 E<sub>3</sub> 存在地址依赖（Address dependency）。

  - E<sub>3</sub> 是显式内存效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>4</sub> 之前。

  - E<sub>4</sub> 是指令取指屏障效应。

  - E<sub>4</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存读取效应。

  - 从 E<sub>1</sub> 到 E<sub>3</sub> 存在 Pick 地址依赖（Pick Address dependency）。

  - E<sub>3</sub> 是显式内存效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>4</sub> 之前。

  - E<sub>4</sub> 是指令取指屏障效应。

  - E<sub>4</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存读取效应。

  - 从 E<sub>1</sub> 到 E<sub>3</sub> 存在 Pick 地址依赖。

  - 以下任一条件成立：

    - E<sub>3</sub> 标签检查内在先于 E<sub>4</sub>。

    - E<sub>3</sub> 转换内在先于 E<sub>4</sub>。

  - E<sub>4</sub> 是指令取指屏障效应。

  - E<sub>4</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- 以下所有条件均成立：

  - E<sub>1</sub> DSB 有序先于 E<sub>3</sub>。

  - E<sub>3</sub> 是指令取指屏障效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- 以下所有条件均成立：

  - E<sub>1</sub> 是隐式 TTD 内存读取效应。

  - E<sub>1</sub> 转换内在先于 E<sub>3</sub>。

  - E<sub>3</sub> 是指令取指屏障效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- 以下所有条件均成立：

  - E<sub>1</sub> 是隐式标签内存读取效应。

  - E<sub>1</sub> 标签检查内在先于 E<sub>3</sub>。

  - E<sub>3</sub> 是指令取指屏障效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- 以下所有条件均成立：

  - E<sub>1</sub> 是隐式 TTD 内存读取效应。

  - E<sub>1</sub> 转换内在先于 E<sub>3</sub>。

  - E<sub>3</sub> 是显式内存效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>4</sub> 之前。

  - E<sub>4</sub> 是指令取指屏障效应。

  - E<sub>4</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

- 以下所有条件均成立：

  - E<sub>1</sub> 是隐式标签内存读取效应。

  - E<sub>1</sub> 标签检查先于（Tag-check-before）E<sub>3</sub>。

  - E<sub>3</sub> 是显式内存效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>4</sub> 之前。

  - E<sub>4</sub> 是指令取指屏障效应。

  - E<sub>4</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

<span id="chdfadij">依赖有序先于（Dependency-ordered-before）</span>  
若以下任一条件成立，则效应 E<sub>1</sub> *依赖有序先于*效应 E<sub>2</sub>：

- 从 E<sub>1</sub> 到 E<sub>2</sub> 存在地址依赖。

- 从 E<sub>1</sub> 到 E<sub>2</sub> 存在数据依赖（Data dependency）。

- 以下所有条件均成立：

  - 从 E<sub>1</sub> 到 E<sub>2</sub> 存在控制依赖。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存写入效应。

    - E<sub>2</sub> 是隐式 TTD 内存写入效应。

    - E<sub>2</sub> 是 TLBI 效应。

    - E<sub>2</sub> 是 DC CVAU 效应。

    - E<sub>2</sub> 是 IC 效应。

- 以下所有条件均成立：

  - 从 E<sub>1</sub> 到 E<sub>3</sub> 存在地址依赖。

  - E<sub>3</sub> 是显式内存效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存写入效应。

    - E<sub>2</sub> 是隐式 TTD 内存写入效应。

- 以下所有条件均成立：

  - 从 E<sub>1</sub> 到 E<sub>3</sub> 存在地址依赖。

  - E<sub>3</sub> 是显式内存效应。

  - E<sub>2</sub> 是 E<sub>3</sub> 的局部内存读后继（Local memory read successor）。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存读取效应。

    - E<sub>2</sub> 是隐式标签内存读取效应。

- 以下所有条件均成立：

  - 从 E<sub>1</sub> 到 E<sub>3</sub> 存在数据依赖。

  - E<sub>3</sub> 是显式内存效应。

  - E<sub>2</sub> 是 E<sub>3</sub> 的局部内存读后继。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存读取效应。

    - E<sub>2</sub> 是隐式标签内存读取效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是隐式 TTD 内存读取效应。

  - E<sub>1</sub> 转换内在先于 E<sub>3</sub>。

  - E<sub>3</sub> 是显式内存效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存写入效应。

    - E<sub>2</sub> 是隐式 TTD 内存写入效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是隐式标签内存读取效应。

  - E<sub>1</sub> 标签检查先于 E<sub>3</sub>。

  - E<sub>3</sub> 是显式内存效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存写入效应。

    - E<sub>2</sub> 是隐式 TTD 内存写入效应。

<span id="intrinsically_ordered_before">内在有序先于（Intrinsically-ordered-before）</span>  
若以下任一条件成立，则效应 E<sub>1</sub> *内在有序先于*效应 E<sub>2</sub>：

- E<sub>1</sub> 标签检查内在先于 E<sub>2</sub>。

- E<sub>1</sub> 转换内在先于 E<sub>2</sub>。

- E<sub>1</sub> 取指内在先于（Fetch-intrinsically-before）E<sub>2</sub>。

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存效应。

  - 从 E<sub>1</sub> 到 E<sub>2</sub> 存在内在顺序依赖（Intrinsic Order Dependency）。

  - E<sub>2</sub> 是显式内存效应。

<span id="chdcchdgg3">Pick 有序先于（Pick-ordered-before）</span>  
若以下任一条件成立，则效应 E<sub>1</sub> *Pick 有序先于*效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - 从 E<sub>1</sub> 到 E<sub>2</sub> 存在 Pick 地址依赖。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存写入效应。

    - E<sub>2</sub> 是隐式 TTD 内存写入效应。

    - E<sub>2</sub> 是 TLBI 效应。

    - E<sub>2</sub> 是 DC CVAU 效应。

    - E<sub>2</sub> 是 IC 效应。

- 从 E<sub>1</sub> 到 E<sub>2</sub> 存在 Pick 数据依赖（Pick Data dependency）。

- 以下所有条件均成立：

  - 从 E<sub>1</sub> 到 E<sub>2</sub> 存在 Pick 控制依赖。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存写入效应。

    - E<sub>2</sub> 是隐式 TTD 内存写入效应。

    - E<sub>2</sub> 是 TLBI 效应。

    - E<sub>2</sub> 是 DC CVAU 效应。

    - E<sub>2</sub> 是 IC 效应。

- 以下所有条件均成立：

  - 从 E<sub>1</sub> 到 E<sub>3</sub> 存在 Pick 地址依赖。

  - E<sub>3</sub> 是显式内存效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存写入效应。

    - E<sub>2</sub> 是隐式 TTD 内存写入效应。

<span id="chdbeeai">原子有序先于（Atomic-ordered-before）</span>  
当且仅当 E<sub>1</sub> 和 E<sub>2</sub> 由同一条原子指令或同一对指向同一位置的成功 Load-Exclusive/Store-Exclusive 指令生成时，E<sub>1</sub> 和 E<sub>2</sub> 构成一个成功的读-改-写对（successful Read-Modify-Write pair）。

若以下任一条件成立，则效应 E<sub>1</sub> *原子有序先于*效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存效应。

  - E<sub>1</sub> 和 E<sub>2</sub> 构成一个成功的读-改-写对。

  - E<sub>2</sub> 是显式内存效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存效应。

  - E<sub>1</sub> 和 E<sub>3</sub> 构成一个成功的读-改-写对。

  - E<sub>2</sub> 是 E<sub>3</sub> 的局部内存读后继。

  - 以下任一条件成立：

    - E<sub>2</sub> 是具有 Acquire 语义的显式内存读取效应。

    - E<sub>2</sub> 是具有 AcquirePC 语义的显式内存读取效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是隐式 TTD 内存读取效应。

  - E<sub>1</sub> 和 E<sub>2</sub> 构成一个成功的读-改-写对。

  - E<sub>2</sub> 是隐式 TTD 内存写入效应。

<span id="chdbfffg">屏障有序先于（Barrier-ordered-before）</span>  
若以下任一条件成立，则效应 E<sub>1</sub> *屏障有序先于*效应 E<sub>2</sub>：

- 以下所有条件均成立：

  - 以下任一条件成立：

    - E<sub>1</sub> 是显式内存效应。

    - E<sub>1</sub> 是隐式标签内存读取效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DMB FULL 效应（DMB FULL Effect）。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存效应。

    - E<sub>2</sub> 是隐式标签内存读取效应。

    - E<sub>2</sub> 是 MMU 故障效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DMB FULL 效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>2</sub> 是 DC CVAU 效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是 DC CVAU 效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DMB FULL 效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>2</sub> 是显式内存效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是 DC CVAU 效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DMB FULL 效应。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>2</sub> 是 DC CVAU 效应。

- 以下所有条件均成立：

  - 以下任一条件成立：

    - 以下所有条件均成立：

      - E<sub>1</sub> 是显式内存读取效应。

      - E<sub>1</sub> 并非由目的寄存器为 WZR 或 XZR 的原子指令生成。

    - 以下所有条件均成立：

      - E<sub>1</sub> 是隐式标签内存读取效应。

      - E<sub>1</sub> 和 E<sub>4</sub> 由同一条指令生成。

      - E<sub>4</sub> 是显式内存读取效应。

      - E<sub>4</sub> 并非由目的寄存器为 WZR 或 XZR 的原子指令生成。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DMB LD 效应（DMB LD Effect）。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存效应。

    - E<sub>2</sub> 是隐式标签内存读取效应。

    - E<sub>2</sub> 是 MMU 故障效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是显式内存写入效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>3</sub> 之前。

  - E<sub>3</sub> 是 DMB ST 效应（DMB ST Effect）。

  - E<sub>3</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存写入效应。

    - E<sub>2</sub> 是 MMU 故障效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是具有 Release 语义的显式内存写入效应。

  - E<sub>3</sub> 和 E<sub>1</sub> 由同一条原子指令生成。

  - E<sub>3</sub> 是具有 Acquire 语义的显式内存读取效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存效应。

    - E<sub>2</sub> 是隐式标签内存读取效应。

    - E<sub>2</sub> 是 MMU 故障效应。

- 以下所有条件均成立：

  - E<sub>1</sub> 是具有 Release 语义的显式内存写入效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>2</sub> 是具有 Acquire 语义的显式内存读取效应。

- 以下所有条件均成立：

  - 以下任一条件成立：

    - E<sub>1</sub> 是具有 Acquire 语义的显式内存读取效应。

    - E<sub>1</sub> 是具有 AcquirePC 语义的显式内存读取效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - 以下任一条件成立：

    - E<sub>2</sub> 是显式内存效应。

    - E<sub>2</sub> 是隐式标签内存读取效应。

    - E<sub>2</sub> 是 MMU 故障效应。

- 以下所有条件均成立：

  - 以下任一条件成立：

    - E<sub>1</sub> 是显式内存效应。

    - E<sub>1</sub> 是隐式标签内存读取效应。

  - E<sub>1</sub> 在程序顺序上位于 E<sub>2</sub> 之前。

  - E<sub>2</sub> 是具有 Release 语义的显式内存写入效应。

<span id="chdfjbjcd0">局部有序先于（Locally-ordered-before）</span>  
若以下任一条件成立，则效应 E<sub>1</sub> *局部有序先于*效应 E<sub>2</sub>：

- E<sub>1</sub> 内在有序先于 E<sub>2</sub>。

- E<sub>1</sub> ETS 有序先于 E<sub>2</sub>。

- E<sub>1</sub> 取指有序先于 E<sub>2</sub>。

- E<sub>1</sub> 同一缓存行有序先于 E<sub>2</sub>。

- E<sub>1</sub> DSB 有序先于 E<sub>2</sub>。

- E<sub>1</sub> 指令取指屏障有序先于 E<sub>2</sub>。

- E<sub>2</sub> 是 E<sub>1</sub> 的局部内存写后继（Local memory write successor）。

- 以下所有条件均成立：

  - E<sub>3</sub> 是 E<sub>1</sub> 的局部内存写后继。

  - E<sub>3</sub> 与 E<sub>2</sub> 属于同一单拷贝原子分组。

- E<sub>1</sub> 依赖有序先于 E<sub>2</sub>。

- E<sub>1</sub> Pick 有序先于 E<sub>2</sub>。

- E<sub>1</sub> 原子有序先于 E<sub>2</sub>。

- E<sub>1</sub> 屏障有序先于 E<sub>2</sub>。

- 以下所有条件均成立：

  - E<sub>1</sub> 局部有序先于 E<sub>3</sub>。

  - E<sub>3</sub> 局部有序先于 E<sub>2</sub>。

<span id="chdifhbfh0">Pick 局部有序先于（Pick-locally-ordered-before）</span>  
若以下所有条件均成立，则效应 E<sub>1</sub> *Pick 局部有序先于*效应 E<sub>2</sub>：

- 从 E<sub>1</sub> 到 E<sub>3</sub> 存在 Pick 依赖（Pick dependency）。

- E<sub>3</sub> 局部有序先于 E<sub>2</sub>。

- E<sub>2</sub> 是显式内存写入效应。

<span id="locally_hardware_required_ordered_before">局部硬件要求有序先于（Locally-hardware-required-ordered-before）</span>  
若以下任一条件成立，则效应 E<sub>1</sub> *局部硬件要求有序先于*效应 E<sub>2</sub>：

- E<sub>1</sub> 局部有序先于 E<sub>2</sub>。

- E<sub>1</sub> Pick 局部有序先于 E<sub>2</sub>。

- 以下所有条件均成立：

  - E<sub>1</sub> 局部硬件要求有序先于 E<sub>3</sub>。

  - E<sub>3</sub> 局部硬件要求有序先于 E<sub>2</sub>。

硬件要求有序先于（Hardware-required-ordered-before）  
若以下任一条件成立，则效应 E<sub>1</sub> *硬件要求有序先于*效应 E<sub>2</sub>：

- E<sub>1</sub> 局部硬件要求有序先于 E<sub>2</sub>。

- E<sub>1</sub> 冒险有序先于 E<sub>2</sub>。
