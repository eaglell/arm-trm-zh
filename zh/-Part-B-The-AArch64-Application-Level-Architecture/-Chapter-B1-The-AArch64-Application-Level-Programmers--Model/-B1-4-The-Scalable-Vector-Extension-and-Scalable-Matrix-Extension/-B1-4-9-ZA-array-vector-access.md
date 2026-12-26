##### ​B1.4.9 ZA 数组向量访问

##### B1.4.9 ZA 数组向量访问

<div class="documents-inline-definition-list">

R <sub>FFWNB</sub>  
<div id="ffwnb">

*ZA* 数组可以作为 SVL 位的向量来访问。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>PPPCM</sub>  
<div id="pppcm">

对 *ZA* 数组的无类型（untyped）向量访问表示为 ZA\[*N*\]，其中 *N* 的范围是 0 到 SVL<sub>B</sub>-1（含）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DTVZN</sub>  
<div id="dtvzn">

在 SME `LDR`（数组向量）和 `STR`（数组向量）指令中，通过一个 32 位通用向量选择寄存器 W*v* 与一个立即数向量选择偏移（vector select offset）*offs* 之和对 SVL<sub>B</sub> 取模来选择一个无类型的 *ZA 数组向量*（ZA array vector）。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>YXHFR</sub>  
<div id="yxhfr">

无类型 *ZA* 数组向量的首选反汇编形式是 ZA\[W*v*, *offs*\]，其中 *offs* 是范围 0-15（含）内的立即数。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>CRJPC</sub>  
<div id="crjpc">

*ZA* 数组可以作为 8 位、16 位、32 位、64 位或 128 位元素的向量来访问。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>WMVZT</sub>  
<div id="wmvzt">

对 *ZA* 数组的逐元素（elementwise）向量访问通过在 *ZA* 数组名和元素大小限定符后追加向量索引 "\[*N*\]" 来表示，其中 *N* 的范围是 0 到 SVL<sub>B</sub>-1（含），具体如下：

- 对 *ZA* 数组的 8 位元素向量访问表示为 ZA.B\[*N*\]。

- 对 *ZA* 数组的 16 位元素向量访问表示为 ZA.H\[*N*\]。

- 对 *ZA* 数组的 32 位元素向量访问表示为 ZA.S\[*N*\]。

- 对 *ZA* 数组的 64 位元素向量访问表示为 ZA.D\[*N*\]。

- 对 *ZA* 数组的 128 位元素向量访问表示为 ZA.Q\[*N*\]。

</div>

</div>
