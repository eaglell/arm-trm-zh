##### ​B2.4.6 SVE 内存排序
松弛

##### B2.4.6 SVE 内存排序松弛

<div class="documents-inline-definition-list">

I <sub>CTNGV</sub>  
<div id="ctngv">

对于由 SVE 加载和存储指令产生的读取和写入，Arm 内存模型是松弛（relaxed）的。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QLJPC</sub>  
<div id="qljpc">

当由 SVE 向量加载指令产生的两个读取之间存在地址依赖（address dependency）时，该依赖不会对 dependency-ordered-before 关系产生贡献。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YMBMZ</sub>  
<div id="ymbmz">

当一对读取访问同一位置，且其中至少一个读取由 SVE 加载指令产生时，对于给定的观察者（observer），hazard-ordered-before 关系不适用于这一对读取。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CJHWV</sub>  
<div id="cjhwv">

当单条 SVE 向量存储指令对同一位置产生多个写入时，该指令确保这些写入按向量元素编号递增的顺序出现在该位置的一致性顺序（coherence order）中。同一 SVE 存储指令产生的内存效应之间不存在其他排序限制。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LVXTJ</sub>  
<div id="lvxtj">

若单条 SVE 加载指令产生多个读取，则这些读取针对不同元素和不同寄存器出现的顺序在架构上未定义。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VMDYZ</sub>  
<div id="vmdyz">

若两个内存读取之间存在地址依赖，且第二个读取由 SVE 非时间局部性（non-temporal）向量加载指令产生，则在不存在任何其他用于建立顺序的屏障机制的情况下，被访问内存地址所在可共享域（shareability domain）内的其他观察者可以以任意顺序观察到这些内存访问。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CCWGN</sub>  
<div id="ccwgn">

对于产生多个单拷贝原子（single-copy atomic）访问且访问对象为 Normal 或 Device 内存的任何 SVE 加载或存储指令，并不要求 PE 之外的内存系统能够识别单拷贝原子内存元素访问的大小。

</div>

</div>
