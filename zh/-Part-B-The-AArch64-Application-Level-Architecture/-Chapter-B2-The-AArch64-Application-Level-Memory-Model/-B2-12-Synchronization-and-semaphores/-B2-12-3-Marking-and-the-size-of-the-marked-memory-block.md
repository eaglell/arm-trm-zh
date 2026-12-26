##### ​B2.12.3 标记与被标记内存块的大小

##### B2.12.3 标记与被标记内存块的大小

当执行 Load-Exclusive 指令时，所产生的被标记块会忽略 64 位内存地址的最低有效位。

当执行 Load-Exclusive 指令时，通过忽略内存地址的最低有效位，创建一个大小为 2<sup>*a*</sup> 字节的被标记块。被标记地址（marked address）是该被标记块内的任何地址。被标记内存块的大小称为*独占保留粒度（Exclusives reservation granule）*。独占保留粒度是 <span class="small">IMPLEMENTATION DEFINED</span> 的，范围为 4-512 字（words）。

> #### Note
>
> 该定义意味着独占保留粒度为：
>
> - 在 *a* 为 4 的实现中为 4 个字。
>
> - 在 *a* 为 11 的实现中为 512 个字。
>
> 例如，在 *a* 为 4 的实现中，对地址 `0x341B4` 的一次成功 `LDXRB` 使用该地址的 bits\[47:4\] 定义一个被标记块。这意味着从 `0x341B0` 到 `0x341BF` 的四个字的内存被标记为独占访问。

在某些实现中，CTR 标识独占保留粒度，参见 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>。否则，软件必须假定实现了最大的独占保留粒度，即 512 个字。
