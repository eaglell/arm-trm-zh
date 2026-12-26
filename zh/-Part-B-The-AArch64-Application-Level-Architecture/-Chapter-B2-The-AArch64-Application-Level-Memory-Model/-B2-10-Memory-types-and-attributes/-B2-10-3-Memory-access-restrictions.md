##### ​B2.10.3 内存访问限制

##### B2.10.3 内存访问限制

以下限制适用于内存访问：

- 对于由同一指令产生的对内存中任意两个相邻字节 *p* 和 *p+1* 的两个显式内存读效应，以及由同一指令产生的对内存中任意两个相邻字节 *p* 和 *p+1* 的两个显式内存写效应：

  - 字节 *p* 和 *p+1* 必须具有相同的内存类型和可共享性属性，否则结果为 <span class="small">CONSTRAINED UNPREDICTABLE</span>。例如，跨越 Normal 内存与 Device 内存之间边界的 `LD1`、`ST1` 或非对齐加载/存储是 <span class="small">CONSTRAINED UNPREDICTABLE</span> 的。

  - 除缓存分配提示可能存在差异外，Arm 已弃用（deprecate）为字节 *p* 和 *p+1* 设置不同可缓存性属性的做法。

  有关允许的 <span class="small">CONSTRAINED UNPREDICTABLE</span> 行为，另见 <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-13-Crossing-a-page-boundary-with-different-memory-types-or-Shareability-attributes?lang=en#cegccgae" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-13-Crossing-a-page-boundary-with-different-memory-types-or-Shareability-attributes?lang=en#cegccgae">以不同内存类型或可共享性属性跨越页边界</a>。

- 如果一条指令对任意类型 Device 内存引起多次访问，且这些访问跨越了与最小已实现转换粒度（translation granule）相对应的地址边界，则行为是 <span class="small">CONSTRAINED UNPREDICTABLE</span> 的，<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-14-Crossing-a-peripheral-boundary-with-a-Device-access?lang=en#cegjiecj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-14-Crossing-a-peripheral-boundary-with-a-Device-access?lang=en#cegjiecj">以 Device 访问跨越外设边界</a>描述了允许的行为。因此，重要的是，对易失性内存设备的访问不要使用一条跨越最小已实现转换粒度大小的地址边界的指令来进行。

  > #### 注
  >
  > - 所指的边界是两个 Device 内存区域之间的边界，这两个区域的大小均为最小已实现转换粒度的大小，且按最小已实现转换粒度的大小对齐。
  >
  > - 该限制意味着，对易失性内存设备的访问不要使用一条跨越最小已实现转换粒度大小的地址边界的指令来进行，这一点很重要。
  >
  > - Arm 预期该限制约束的是易失性内存设备在系统内存映射中的放置，而不是预期编译器感知内存访问的对齐。
