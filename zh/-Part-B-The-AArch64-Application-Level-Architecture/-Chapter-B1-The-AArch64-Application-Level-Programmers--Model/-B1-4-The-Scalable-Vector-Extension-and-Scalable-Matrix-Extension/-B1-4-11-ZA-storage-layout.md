##### ​B1.4.11 ZA 存储布局

##### B1.4.11 ZA 存储布局

###### B1.4.11.1 ZA 数组向量与 tile 切片映射

<div class="documents-inline-definition-list">

I <sub>PYTLW</sub>  
<div id="pytlw">

每个水平 tile 切片对应一个 *ZA* 数组向量。

所有 tile 大小的水平切片映射如下表所示：

<div>

<table>
<thead>
<tr class="header">
<th><p>ZA 数组</p>
<p>向量</p></th>
<th><p>8 位元素 tile</p>
<p>水平切片</p></th>
<th><p>16 位元素 tile</p>
<p>水平切片</p></th>
<th><p>32 位元素 tile</p>
<p>水平切片</p></th>
<th><p>64 位元素 tile</p>
<p>水平切片</p></th>
<th><p>128 位元素 tile</p>
<p>水平切片</p></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>ZA[0]</td>
<td>ZA0H.B[0]</td>
<td>ZA0H.H[0]</td>
<td>ZA0H.S[0]</td>
<td>ZA0H.D[0]</td>
<td>ZA0H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[1]</td>
<td>ZA0H.B[1]</td>
<td>ZA1H.H[0]</td>
<td>ZA1H.S[0]</td>
<td>ZA1H.D[0]</td>
<td>ZA1H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[2]</td>
<td>ZA0H.B[2]</td>
<td>ZA0H.H[1]</td>
<td>ZA2H.S[0]</td>
<td>ZA2H.D[0]</td>
<td>ZA2H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[3]</td>
<td>ZA0H.B[3]</td>
<td>ZA1H.H[1]</td>
<td>ZA3H.S[0]</td>
<td>ZA3H.D[0]</td>
<td>ZA3H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[4]</td>
<td>ZA0H.B[4]</td>
<td>ZA0H.H[2]</td>
<td>ZA0H.S[1]</td>
<td>ZA4H.D[0]</td>
<td>ZA4H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[5]</td>
<td>ZA0H.B[5]</td>
<td>ZA1H.H[2]</td>
<td>ZA1H.S[1]</td>
<td>ZA5H.D[0]</td>
<td>ZA5H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[6]</td>
<td>ZA0H.B[6]</td>
<td>ZA0H.H[3]</td>
<td>ZA2H.S[1]</td>
<td>ZA6H.D[0]</td>
<td>ZA6H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[7]</td>
<td>ZA0H.B[7]</td>
<td>ZA1H.H[3]</td>
<td>ZA3H.S[1]</td>
<td>ZA7H.D[0]</td>
<td>ZA7H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[8]</td>
<td>ZA0H.B[8]</td>
<td>ZA0H.H[4]</td>
<td>ZA0H.S[2]</td>
<td>ZA0H.D[1]</td>
<td>ZA8H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[9]</td>
<td>ZA0H.B[9]</td>
<td>ZA1H.H[4]</td>
<td>ZA1H.S[2]</td>
<td>ZA1H.D[1]</td>
<td>ZA9H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[10]</td>
<td>ZA0H.B[10]</td>
<td>ZA0H.H[5]</td>
<td>ZA2H.S[2]</td>
<td>ZA2H.D[1]</td>
<td>ZA10H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[11]</td>
<td>ZA0H.B[11]</td>
<td>ZA1H.H[5]</td>
<td>ZA3H.S[2]</td>
<td>ZA3H.D[1]</td>
<td>ZA11H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[12]</td>
<td>ZA0H.B[12]</td>
<td>ZA0H.H[6]</td>
<td>ZA0H.S[3]</td>
<td>ZA4H.D[1]</td>
<td>ZA12H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[13]</td>
<td>ZA0H.B[13]</td>
<td>ZA1H.H[6]</td>
<td>ZA1H.S[3]</td>
<td>ZA5H.D[1]</td>
<td>ZA13H.Q[0]</td>
</tr>
<tr class="odd">
<td>ZA[14]</td>
<td>ZA0H.B[14]</td>
<td>ZA0H.H[7]</td>
<td>ZA2H.S[3]</td>
<td>ZA6H.D[1]</td>
<td>ZA14H.Q[0]</td>
</tr>
<tr class="even">
<td>ZA[15]</td>
<td>ZA0H.B[15]</td>
<td>ZA1H.H[7]</td>
<td>ZA3H.S[3]</td>
<td>ZA7H.D[1]</td>
<td>ZA15H.Q[0]</td>
</tr>
<tr class="odd">
<td><p>若适用</p>
<p>ZA[16] 至</p>
<p>ZA[SVL<sub>B</sub>-1]</p></td>
<td>…</td>
<td>…</td>
<td>…</td>
<td>…</td>
<td>…</td>
</tr>
</tbody>
</table>

</div>

</div>

</div>

###### B1.4.11.2 Tile 映射

<div class="documents-inline-definition-list">

I <sub>YVYJP</sub>  
<div id="yvyjp">

最小的 *ZA* tile 粒度（granule）是 128 位元素 tile。当将 *ZA* 存储视为 tile 的数组时，较大的 64 位、32 位、16 位和 8 位元素 tile 会与多个 128 位元素 tile 重叠，具体如下：

<div>

<table>
<thead>
<tr class="header">
<th>Tile</th>
<th>重叠于</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>ZA0.B</td>
<td><p>ZA0.Q, ZA1.Q, ZA2.Q, ZA3.Q, ZA4.Q, ZA5.Q, ZA6.Q, ZA7.Q,</p>
<p>ZA8.Q, ZA9.Q, ZA10.Q, ZA11.Q, ZA12.Q, ZA13.Q, ZA14.Q, ZA15.Q</p></td>
</tr>
<tr class="even">
<td>ZA0.H</td>
<td>ZA0.Q, ZA2.Q, ZA4.Q, ZA6.Q, ZA8.Q, ZA10.Q, ZA12.Q, ZA14.Q</td>
</tr>
<tr class="odd">
<td>ZA1.H</td>
<td>ZA1.Q, ZA3.Q, ZA5.Q, ZA7.Q, ZA9.Q, ZA11.Q, ZA13.Q, ZA15.Q</td>
</tr>
<tr class="even">
<td>ZA0.S</td>
<td>ZA0.Q, ZA4.Q, ZA8.Q, ZA12.Q</td>
</tr>
<tr class="odd">
<td>ZA1.S</td>
<td>ZA1.Q, ZA5.Q, ZA9.Q, ZA13.Q</td>
</tr>
<tr class="even">
<td>ZA2.S</td>
<td>ZA2.Q, ZA6.Q, ZA10.Q, ZA14.Q</td>
</tr>
<tr class="odd">
<td>ZA3.S</td>
<td>ZA3.Q, ZA7.Q, ZA11.Q, ZA15.Q</td>
</tr>
<tr class="even">
<td>ZA0.D</td>
<td>ZA0.Q, ZA8.Q</td>
</tr>
<tr class="odd">
<td>ZA1.D</td>
<td>ZA1.Q, ZA9.Q</td>
</tr>
<tr class="even">
<td>ZA2.D</td>
<td>ZA2.Q, ZA10.Q</td>
</tr>
<tr class="odd">
<td>ZA3.D</td>
<td>ZA3.Q, ZA11.Q</td>
</tr>
<tr class="even">
<td>ZA4.D</td>
<td>ZA4.Q, ZA12.Q</td>
</tr>
<tr class="odd">
<td>ZA5.D</td>
<td>ZA5.Q, ZA13.Q</td>
</tr>
<tr class="even">
<td>ZA6.D</td>
<td>ZA6.Q, ZA14.Q</td>
</tr>
<tr class="odd">
<td>ZA7.D</td>
<td>ZA7.Q, ZA15.Q</td>
</tr>
</tbody>
</table>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WGZBT</sub>  
<div id="wgzbt">

架构允许并发使用不同元素大小的 tile。

</div>

</div>

###### B1.4.11.3 水平 tile 切片映射

<div class="documents-inline-definition-list">

I <sub>NJJXW</sub>  
<div id="njjxw">

下图以 SVL 为 256 位为例，说明了 32 位元素和 64 位元素水平 tile 切片的 *ZA* 存储映射。

每个带编号的小方格代表 8 位。

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-9 SVL 为 256 位时的 ZA 存储映射：32 位和 64 位元素水平 tile 切片</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b172?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b172" alt="ZA storage mapping for SVL of 256 bits: 32-bit and 64-bit element horizontal tile slice" />

</div>

访问水平 tile 切片 ZA2H.S\[1\] 或 ZA4H.D\[2\] 的 SME 向量加载、存储或移动指令将这些切片视为具有以下布局的向量：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-10 ZA2H.S\[1\] 与 ZA4H.D\[2\] 的向量布局</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b113?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b113" alt="ZA2H.S[1] and ZA4H.D[2] vector layout" />

</div>

</div>

</div>

###### B1.4.11.4 垂直 tile 切片映射

<div class="documents-inline-definition-list">

I <sub>TNCCV</sub>  
<div id="tnccv">

下图以 SVL 为 256 位为例，说明了 32 位元素和 64 位元素垂直 tile 切片的 *ZA* 存储映射。

每个带编号的小方格代表 8 位。

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-11 SVL 为 256 位时的 ZA 存储映射：32 位和 64 位元素垂直 tile 切片</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89969?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89969" alt="ZA storage mapping for SVL of 256 bits: 32-bit and 64-bit element vertical tile slices" />

</div>

访问垂直 tile 切片 ZA2V.S\[1\] 或 ZA4V.D\[2\] 的 SME 向量加载、存储或移动指令将这些切片视为具有以下布局的向量：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-12 ZA2V.S\[1\] 与 ZA4V.D\[2\] 的向量布局</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9f3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9f3" alt="ZA2V.S[1] and ZA4V.D[2] vector layout" />

</div>

</div>

</div>

###### B1.4.11.5 混合水平与垂直 tile 切片映射

<div class="documents-inline-definition-list">

I <sub>CGXPJ</sub>  
<div id="cgxpj">

下图以 SVL 为 256 位为例，说明了各种元素大小 tile、水平 tile 切片和垂直 tile 切片的 *ZA* 存储映射。

每个小方格代表 8 位。

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-13 SVL 为 256 位时的 ZA 存储映射：各种垂直 tile 切片与 tile 切片</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab8c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab8c" alt="ZA storage mapping for SVL of 256 bits: various vertical and tile slices" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HVFMB</sub>  
<div id="hvfmb">

可以同时在具有不同元素大小的 tile 中使用互不重叠的 *ZA* 数组向量。例如，tile ZA1.H、ZA0.S 和 ZA2.D 没有共同的 *ZA* 数组向量，如下图所示（SVL 为 256 位）：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-14 在不同元素大小的 tile 中使用各种互不重叠的 ZA 数组向量</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3a3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3a3" alt="Using various non-overlapping ZA array vectors within tiles of different element sizes" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WDMCK</sub>  
<div id="wdmck">

可以访问具有不同元素大小的 tile 中相互重叠的 *ZA* 数组向量。例如，tile ZA0.H、ZA2.S 和 ZA6.D 具有共同的 *ZA* 数组向量。

</div>

</div>
