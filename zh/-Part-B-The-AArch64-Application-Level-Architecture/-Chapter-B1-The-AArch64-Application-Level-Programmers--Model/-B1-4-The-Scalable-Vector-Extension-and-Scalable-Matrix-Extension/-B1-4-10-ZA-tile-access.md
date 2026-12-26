##### ​B1.4.10 ZA tile 访问

##### B1.4.10 ZA tile 访问

<div class="documents-inline-definition-list">

D <sub>VSVMX</sub>  
<div id="vsvmx">

*ZA* tile（ZA 切片块）是 *ZA* 数组内一个由元素组成的正方形二维子数组。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WLRTV</sub>  
<div id="wlrtv">

依据访问时所用的元素大小，ZA 数组被视为包含一个或多个 *ZA* tile，具体如以下各节所述。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DWMYT</sub>  
<div id="dwmyt">

一个 *ZA* tile 通过在 *ZA* 名称后追加 tile 编号来表示。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>ZGBHT</sub>  
<div id="zgbht">

*ZA* tile 切片（ZA tile slice）是 *ZA* tile 内一组水平或垂直连续元素构成的一维集合。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PZNWB</sub>  
<div id="pznwb">

对 tile 的向量访问读取或写入一个 *ZA* tile 切片。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NFXHH</sub>  
<div id="nfxhh">

一个 *ZA* tile 可以作为 8 位、16 位、32 位、64 位或 128 位元素的向量来访问。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YZDBS</sub>  
<div id="yzdbs">

一个 *ZA* tile 可以作为 SVL 位的水平切片来访问。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GPVSZ</sub>  
<div id="gpvsz">

如果访问指令操作码中的 V 字段为 0，则 *ZA* tile 作为水平切片访问。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>TRHTX</sub>  
<div id="trhtx">

对水平 tile 切片的访问通过在 *ZA* tile 名称后追加 "H" 后缀来表示。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HBYTT</sub>  
<div id="hbytt">

一个 *ZA* tile 可以作为 SVL 位的垂直切片来访问。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GPPPK</sub>  
<div id="gpppk">

如果访问指令操作码中的 V 字段为 1，则 *ZA* tile 作为垂直切片访问。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>WSBVG</sub>  
<div id="wsbvg">

对垂直 tile 切片的访问通过在 *ZA* tile 名称后追加 "V" 后缀来表示。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TWWTL</sub>  
<div id="twwtl">

在 SME 指令中，tile 切片通过一个 32 位通用切片索引寄存器 W*s* 与一个立即数切片索引偏移（slice index offset）*offs* 之和对所指定 tile 中的切片数取模来选择。

</div>

</div>

###### B1.4.10.1 访问 8 位元素的 ZA tile

<div class="documents-inline-definition-list">

D <sub>HMSNH</sub>  
<div id="hmsnh">

8 位元素的 *ZA* tile 通过在 tile 名称后跟随 ".B" 限定符来表示。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>NLCNH</sub>  
<div id="nlcnh">

只有一个名为 ZA0.B 的 tile，它由 \[SVL<sub>B</sub> × SVL<sub>B</sub>\] 个 8 位元素组成，并占据全部 *ZA* 存储。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NBSMJ</sub>  
<div id="nbsmj">

对水平或垂直 8 位元素 ZA tile 切片的访问读取或写入 SVL<sub>B</sub> 个 8 位元素。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>NMHLM</sub>  
<div id="nmhlm">

对水平或垂直 8 位元素 ZA tile 切片的访问通过在 tile 名称、方向后缀和限定符后追加切片索引 "\[*N*\]" 来表示。例如，其中 *N* 的范围是 0 到 SVL<sub>B</sub>-1（含）：

- ZA0H.B\[*N*\] 表示一个水平 8 位元素 *ZA* tile 切片选择。

- ZA0V.B\[*N*\] 表示一个垂直 8 位元素 *ZA* tile 切片选择。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JVTNY</sub>  
<div id="jvtny">

下图以 SVL 为 256 位为例说明了 ZA0.B 的水平切片和垂直切片访问：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-4 SVL 为 256 位时 ZA0.B 的水平切片和垂直切片</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d25?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d25" alt="Horizontal and vertical ZA0.B slice for SVL of 256" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DCSDX</sub>  
<div id="dcsdx">

对水平切片 ZA0H.B\[*N*\] 的访问读取或写入 *ZA* 数组向量 ZA.B\[*N*\] 中的 SVL<sub>B</sub> 个字节。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FHYSQ</sub>  
<div id="fhysq">

对垂直切片 ZA0V.B\[*N*\] 的访问读取或写入 ZA0.B 的每个水平切片中的 8 位元素 \[*N*\]。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>CDDVV</sub>  
<div id="cddvv">

首选反汇编形式为：

- ZA0H.B\[W*s*, *offs*\]，用于水平 8 位元素 *ZA* tile 切片选择。

- ZA0V.B\[W*s*, *offs*\]，用于垂直 8 位元素 *ZA* tile 切片选择。

其中 *offs* 是范围 0-15（含）内的立即数。

</div>

</div>

###### B1.4.10.2 访问 16 位元素的 ZA tile

<div class="documents-inline-definition-list">

D <sub>LNXPD</sub>  
<div id="lnxpd">

16 位元素的 *ZA* tile 通过在 tile 名称后跟随 ".H" 限定符来表示。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>GWZDM</sub>  
<div id="gwzdm">

有两个名为 ZA0.H 和 ZA1.H 的 tile。每个 tile 由 \[SVL<sub>H</sub> × SVL<sub>H</sub>\] 个 16 位元素组成，并占据 *ZA* 存储的一半。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NMGXG</sub>  
<div id="nmgxg">

对水平或垂直 16 位元素 ZA tile 切片的访问读取或写入 SVL<sub>H</sub> 个 16 位元素。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DHKMC</sub>  
<div id="dhkmc">

对水平或垂直 16 位元素 ZA tile 切片的访问通过在 tile 名称、方向后缀和限定符后追加切片索引 "\[*N*\]" 来表示。例如，其中 *t* 为 0 或 1，*N* 的范围是 0 到 SVL<sub>H</sub>-1（含）：

- ZA*t*H.H\[*N*\] 表示一个水平 16 位元素 *ZA* tile 切片选择。

- ZA*t*V.H\[*N*\] 表示一个垂直 16 位元素 *ZA* tile 切片选择。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZSWJW</sub>  
<div id="zswjw">

下图以 SVL 为 256 位为例说明了 ZA*t*.H（其中 *t* 为 0 或 1）的水平切片和垂直切片访问：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-5 SVL 为 256 位时 ZAt.H 的水平切片和垂直切片</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a72c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a72c" alt="Horizontal and vertical ZAt.H slice for SVL of 256" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BTLQC</sub>  
<div id="btlqc">

对水平切片 ZA*t*H.H\[*N*\] 的访问读取或写入 *ZA* 数组向量 ZA.H\[*t* + 2 \* *N*\] 中的 SVL<sub>H</sub> 个 16 位元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NGJBJ</sub>  
<div id="ngjbj">

对垂直切片 ZA*t*V.H\[*N*\] 的访问读取或写入 ZA*t*.H 的每个水平切片中的 16 位元素 \[*N*\]。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>RHQJT</sub>  
<div id="rhqjt">

首选反汇编形式如下：

- ZA*t*H.H\[W*s*, *offs*\]，用于水平 16 位元素 *ZA* tile 切片选择。

- ZA*t*V.H\[W*s*, *offs*\]，用于垂直 16 位元素 *ZA* tile 切片选择。

其中 *t* 为 0 或 1，*offs* 是范围 0-7（含）内的立即数。

</div>

</div>

###### B1.4.10.3 访问 32 位元素的 ZA tile

<div class="documents-inline-definition-list">

D <sub>HBKZV</sub>  
<div id="hbkzv">

32 位元素的 *ZA* tile 通过在 tile 名称后跟随 ".S" 限定符来表示。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>RDRRT</sub>  
<div id="rdrrt">

有四个名为 ZA0.S、ZA1.S、ZA2.S 和 ZA3.S 的 tile。每个 tile 由 \[SVL<sub>S</sub> × SVL<sub>S</sub>\] 个 32 位元素组成，并占据 *ZA* 存储的四分之一。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XFPPL</sub>  
<div id="xfppl">

对水平或垂直 32 位元素 ZA tile 切片的访问读取或写入 SVL<sub>S</sub> 个 32 位元素。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>JFPSJ</sub>  
<div id="jfpsj">

对水平或垂直 32 位元素 ZA tile 切片的访问通过在 tile 名称、方向后缀和限定符后追加切片索引 "\[*N*\]" 来表示。例如，其中 *t* 为 0、1、2 或 3，*N* 的范围是 0 到 SVL<sub>S</sub>-1（含）：

- ZA*t*H.S\[*N*\] 表示一个水平 32 位元素 *ZA* tile 切片选择。

- ZA*t*V.S\[*N*\] 表示一个垂直 32 位元素 *ZA* tile 切片选择。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SZXZR</sub>  
<div id="szxzr">

下图以 SVL 为 256 位为例说明了 ZA*t*.S（其中 *t* 为 0、1、2 或 3）的水平切片和垂直切片访问：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-6 SVL 为 256 位时 ZAt.S 的水平切片和垂直切片</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a628?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a628" alt="Horizontal and vertical ZAt.S slice for SVL of 256" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JBJZY</sub>  
<div id="jbjzy">

对水平切片 ZA*t*H.S\[*N*\] 的访问读取或写入 *ZA* 数组向量 ZA.S\[*t* + 4 \* *N*\] 中的 SVL<sub>S</sub> 个 32 位元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GBYSJ</sub>  
<div id="gbysj">

对垂直切片 ZA*t*V.S\[*N*\] 的访问读取或写入 ZA*t*.S 的每个水平切片中的 32 位元素 \[*N*\]。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>LQLJH</sub>  
<div id="lqljh">

首选反汇编形式为：

- ZA*t*H.S\[W*s*, *offs*\]，用于水平 32 位元素 *ZA* tile 切片选择。

- ZA*t*V.S\[W*s*, *offs*\]，用于垂直 32 位元素 *ZA* tile 切片选择。

其中 *t* 为 0、1、2 或 3，*offs* 为 0、1、2 或 3。

</div>

</div>

###### B1.4.10.4 访问 64 位元素的 ZA tile

<div class="documents-inline-definition-list">

D <sub>TWMMM</sub>  
<div id="twmmm">

64 位元素的 *ZA* tile 通过在 tile 名称后跟随 ".D" 限定符来表示。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>THPSD</sub>  
<div id="thpsd">

有八个名为 ZA0.D、ZA1.D、ZA2.D、ZA3.D、ZA4.D、ZA5.D、ZA6.D 和 ZA7.D 的 tile。每个 tile 由 \[SVL<sub>D</sub> × SVL<sub>D</sub>\] 个 64 位元素组成，并占据 *ZA* 存储的八分之一。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZXYBQ</sub>  
<div id="zxybq">

对水平或垂直 64 位元素 ZA tile 切片的访问读取或写入 SVL<sub>D</sub> 个 64 位元素。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DCXSX</sub>  
<div id="dcxsx">

对水平或垂直 64 位元素 ZA tile 切片的访问通过在 tile 名称、方向后缀和限定符后追加切片索引 "\[*N*\]" 来表示。例如，其中 *t* 的范围是 0-7（含），*N* 的范围是 0 到 SVL<sub>D</sub>-1（含）：

- ZA*t*H.D\[*N*\] 表示一个水平 64 位元素 *ZA* tile 切片选择。

- ZA*t*V.D\[*N*\] 表示一个垂直 64 位元素 *ZA* tile 切片选择。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LGJZC</sub>  
<div id="lgjzc">

下图以 SVL 为 256 位为例说明了 ZA*t*.D（其中 *t* 的范围是 0-7（含））的水平切片和垂直切片访问：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-7 SVL 为 256 位时 ZAt.D 的水平切片和垂直切片</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4a4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4a4" alt="Horizontal and vertical ZAt.D slice for SVL of 256" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CVVJK</sub>  
<div id="cvvjk">

对水平切片 ZA*t*H.D\[*N*\] 的访问读取或写入 *ZA* 数组向量 ZA.D\[*t* + 8 \* *N*\] 中的 SVL<sub>D</sub> 个 64 位元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JYQKK</sub>  
<div id="jyqkk">

对垂直切片 ZA*t*V.D\[*N*\] 的访问读取或写入 ZA*t*.D 的每个水平切片中的 64 位元素 \[*N*\]。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>MQQPX</sub>  
<div id="mqqpx">

首选反汇编形式为：

- ZA*t*H.D\[W*s*, *offs*\]，用于水平 64 位元素 *ZA* tile 切片选择。

- ZA*t*V.D\[W*s*, *offs*\]，用于垂直 64 位元素 *ZA* tile 切片选择。

其中 *t* 的范围是 0-7（含），*offs* 为 0 或 1。

</div>

</div>

###### B1.4.10.5 访问 128 位元素的 ZA tile

<div class="documents-inline-definition-list">

D <sub>GZDSH</sub>  
<div id="gzdsh">

128 位元素的 *ZA* tile 通过在 tile 名称后跟随 ".Q" 限定符来表示。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>RPMJL</sub>  
<div id="rpmjl">

有 16 个名为 ZA0.Q、ZA1.Q、ZA2.Q、ZA3.Q、ZA4.Q、ZA5.Q、ZA6.Q、ZA7.Q、ZA8.Q、ZA9.Q、ZA10.Q、ZA11.Q、ZA12.Q、ZA13.Q、ZA14.Q 和 ZA15.Q 的 tile。每个 tile 由 \[SVL<sub>Q</sub> × SVL<sub>Q</sub>\] 个 128 位元素组成，并占据 *ZA* 存储的 1/16。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QGHPF</sub>  
<div id="qghpf">

对水平或垂直 128 位元素 ZA tile 切片的访问读取或写入 SVL<sub>Q</sub> 个 128 位元素。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>RLQKW</sub>  
<div id="rlqkw">

对水平或垂直 128 位元素 ZA tile 切片的访问通过在 tile 名称、方向后缀和限定符后追加切片索引 "\[*N*\]" 来表示。例如，其中 *t* 的范围是 0-15（含），*N* 的范围是 0 到 SVL<sub>Q</sub>-1（含）：

- ZA*t*H.Q\[*N*\] 表示一个水平 128 位元素 *ZA* tile 切片选择。

- ZA*t*V.Q\[*N*\] 表示一个垂直 128 位元素 *ZA* tile 切片选择。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YQPWS</sub>  
<div id="yqpws">

下图以 SVL 为 256 位为例说明了 ZA*t*.Q（其中 *t* 的范围是 0-15（含））的水平切片和垂直切片访问：

<div class="documents-fignone">

<div>

<span class="documents-figcap">图 B1-8 SVL 为 256 位时 ZAt.Q 的水平切片和垂直切片</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898f3?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898f3" alt="Horizontal and vertical ZAt.Q slice for SVL of 256" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PJTQJ</sub>  
<div id="pjtqj">

对水平切片 ZA*t*H.Q\[*N*\] 的访问读取或写入 *ZA* 数组向量 ZA.Q\[*t* + 16 \* *N*\] 中的 SVL<sub>Q</sub> 个 128 位元素。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TRJFZ</sub>  
<div id="trjfz">

对垂直切片 ZA*t*V.Q\[*N*\] 的访问读取或写入 ZA*t*.Q 的每个水平切片中的 128 位元素 \[*N*\]。

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>VCLJP</sub>  
<div id="vcljp">

首选反汇编形式为：

- ZA*t*H.Q\[W*s*, 0\]，用于水平 128 位元素 *ZA* tile 切片选择。

- ZA*t*V.Q\[W*s*, 0\]，用于垂直 128 位元素 *ZA* tile 切片选择。

其中 *t* 的范围是 0-15（含），切片索引偏移始终为零。

</div>

</div>
