##### ​B2.4.4 受限排序区域

##### B2.4.4 受限排序区域

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lor" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lor">FEAT_LOR</a> 引入了*受限排序区域*（limited ordering regions，LORegion），允许大型系统执行特殊的 load-acquire 和 store-release 指令，这些指令在一组观察者所观察到的范围内，为对 PA 空间中某个区域的内存访问提供顺序。

LORegion 定义在非安全 PA 空间中。如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl">FEAT_LORRL</a>，LORegion 也可以定义在 Realm PA 空间中。LORegion 不能定义在安全（Secure）或 Root PA 空间中。

此特性仅在 AArch64 状态下受支持。

###### B2.4.4.1 LORegion 的规范

<div class="documents-inline-definition-list">

I <sub>FXFSH</sub>  
<div id="fxfsh">

LORegion 定义在非安全 PA 空间中，如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl">FEAT_LORRL</a>，也可以定义在 Realm PA 空间中，它们使用一组 LORegion 描述符。LORegion 描述符的数量为 <span class="small">IMPLEMENTATION DEFINED</span>，可以通过读取 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-122-LORID-EL1--LORegionID--EL1-?lang=en#reg_aarch64_lorid_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-122-LORID-EL1--LORegionID--EL1-?lang=en#reg_aarch64_lorid_el1">LORID_EL1</a> 寄存器来发现。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KPZDS</sub>  
<div id="kpzds">

每个 LORegion 描述符由以下部分组成：

- 一个由以下值构成的元组：

  - 起始地址（Start Address）。

  - 结束地址（End Address）。

  - LORegion 编号（LORegion Number）。

  - 如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl">FEAT_LORRL</a>，还包括一个位，用于选择该描述符是匹配非安全 PA 空间中的地址，还是匹配来自 Realm 和非安全两个 PA 空间的地址。

- 有效位，指示该 LORegion 描述符是否有效。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BJCHX</sub>  
<div id="bjchx">

若某个 PA 位于起始地址与结束地址之间（含两端），则该内存位置位于由 LORegion 编号所标识的 LORegion 内。起始地址必须定义为 64KB 对齐，结束地址必须定义为一个 64KB 内存块的最高字节。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WSFZP</sub>  
<div id="wsfzp">

允许将多个地址范围互不重叠的 LORegion 描述符配置为相同的 LORegion 编号。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HTDSR</sub>  
<div id="htdsr">

LORegion 描述符使用系统寄存器空间中的 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1">LORSA_EL1</a>、<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-121-LOREA-EL1--LORegion-End-Address--EL1-?lang=en#reg_aarch64_lorea_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-121-LOREA-EL1--LORegion-End-Address--EL1-?lang=en#reg_aarch64_lorea_el1">LOREA_EL1</a>、<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-123-LORN-EL1--LORegion-Number--EL1-?lang=en#reg_aarch64_lorn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-123-LORN-EL1--LORegion-Number--EL1-?lang=en#reg_aarch64_lorn_el1">LORN_EL1</a> 和 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-120-LORC-EL1--LORegion-Control--EL1-?lang=en#reg_aarch64_lorc_el1">LORC_EL1</a> 寄存器进行编程。这些寄存器描述非安全 PA 空间中的内存地址。如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl">FEAT_LORRL</a>，可以将它们配置为同时描述 Realm 和非安全 PA 空间中的内存地址。如果在 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.NS == 0 时访问这些寄存器，则它们为 <span class="small">UNDEFINED</span>。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SRSLK</sub>  
<div id="srslk">

如果 LoadLOAcquire 或 StoreLORelease 未与任何 LORegion 匹配，则：

- LoadLOAcquire 的行为将与 Load-Acquire 相同，并且相对于所有访问（无论其属于哪个 LORegion）以相同的方式排序。

- StoreLORelease 的行为将与 Store-Release 相同，并且相对于所有访问（无论其属于哪个 LORegion）以相同的方式排序。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RGLVD</sub>  
<div id="rglvd">

如果没有实现任何 LORegion，则 LoadLOAcquire 和 StoreLORelease 的行为将分别与 Load-Acquire 和 Store-Release 相同。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KHRWB</sub>  
<div id="khrwb">

当实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_lorrl">FEAT_LORRL</a> 时，若某个地址被映射到同一 LORegion 的多个 LORegion 描述符所描述，且这些 LORegion 描述符未配置为相同的 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-124-LORSA-EL1--LORegion-Start-Address--EL1-?lang=en#reg_aarch64_lorsa_el1">LORSA_EL1</a>.RL 值，则对于访问该地址的具有 LO 语义的内存访问，无论所访问的 PA 空间是 Realm 还是非安全，以下哪一条成立均为 <span class="small">CONSTRAINED UNPREDICTABLE</span>：

- 该地址与该 LORegion 匹配。

- 该地址与该 LORegion 不匹配。

</div>

</div>
