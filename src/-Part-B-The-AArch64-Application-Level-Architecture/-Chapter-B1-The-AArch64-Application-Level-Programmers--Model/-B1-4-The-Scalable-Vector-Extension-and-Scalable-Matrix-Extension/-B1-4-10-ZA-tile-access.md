##### ​B1.4.10 ZA tile access

##### B1.4.10 ZA tile access

<div class="documents-inline-definition-list">

D <sub>VSVMX</sub>  
<div id="vsvmx">

A *ZA tile* is a square, two-dimensional sub-array of elements within the *ZA* array.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WLRTV</sub>  
<div id="wlrtv">

Depending on the element size with which it is accessed, the ZA array is treated as containing one or more *ZA* tiles, as described in the following sections.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DWMYT</sub>  
<div id="dwmyt">

A *ZA* tile is indicated by appending the tile number to the *ZA* name.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>ZGBHT</sub>  
<div id="zgbht">

A *ZA tile slice* is a one-dimensional set of horizontally or vertically contiguous elements within a *ZA* tile.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PZNWB</sub>  
<div id="pznwb">

A vector access to a tile reads or writes a *ZA* tile slice.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NFXHH</sub>  
<div id="nfxhh">

A *ZA* tile can be accessed as vectors of 8-bit, 16-bit, 32-bit, 64-bit, or 128-bit elements.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YZDBS</sub>  
<div id="yzdbs">

A *ZA* tile can be accessed as horizontal slices of SVL bits.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GPVSZ</sub>  
<div id="gpvsz">

A *ZA* tile is accessed as horizontal slices if the V field in the accessing instruction opcode is 0.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>TRHTX</sub>  
<div id="trhtx">

An access to horizontal tile slices is indicated by an "H" suffix on the *ZA* tile name.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HBYTT</sub>  
<div id="hbytt">

A *ZA* tile can be accessed as vertical slices of SVL bits.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GPPPK</sub>  
<div id="gpppk">

A *ZA* tile is accessed as vertical slices if the V field in the accessing instruction opcode is 1.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>WSBVG</sub>  
<div id="wsbvg">

An access to vertical tile slices is indicated by a “V” suffix on the *ZA* tile name.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TWWTL</sub>  
<div id="twwtl">

In SME instructions, the tile slice is selected by the sum of a 32-bit general-purpose slice index register W*s* and an immediate slice index offset *offs*, modulo the number of slices in the named tile.

</div>

</div>

###### B1.4.10.1 Accessing an 8-bit element ZA tile

<div class="documents-inline-definition-list">

D <sub>HMSNH</sub>  
<div id="hmsnh">

An 8-bit element *ZA* tile is indicated by a ".B" qualifier following the tile name.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>NLCNH</sub>  
<div id="nlcnh">

There is a single tile named ZA0.B which consists of \[SVL<sub>B</sub> × SVL<sub>B</sub>\] 8-bit elements and occupies all of the *ZA* storage.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NBSMJ</sub>  
<div id="nbsmj">

An access to a horizontal or vertical 8-bit element ZA tile slice reads or writes SVL<sub>B</sub> 8-bit elements.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>NMHLM</sub>  
<div id="nmhlm">

An access to a horizontal or vertical 8-bit element ZA tile slice is indicated by appending a slice index "\[*N*\]" to the tile name, direction suffix, and qualifier. For example, where *N* is in the range 0 to SVL<sub>B</sub>-1 inclusive:

- ZA0H.B\[*N*\] indicates a horizontal 8-bit element *ZA* tile slice selection.

- ZA0V.B\[*N*\] indicates a vertical 8-bit element *ZA* tile slice selection.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JVTNY</sub>  
<div id="jvtny">

Horizontal and vertical ZA0.B slice accesses are illustrated in the following diagram for SVL of 256 bits:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-4 Horizontal and vertical ZA0.B slice for SVL of 256</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d25?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d25" alt="Horizontal and vertical ZA0.B slice for SVL of 256" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DCSDX</sub>  
<div id="dcsdx">

An access to the horizontal slice ZA0H.B\[*N*\] reads or writes the SVL<sub>B</sub> bytes in *ZA* array vector ZA.B\[*N*\].

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FHYSQ</sub>  
<div id="fhysq">

An access to the vertical slice ZA0V.B\[*N*\] reads or writes the 8-bit element \[*N*\] within each horizontal slice of ZA0.B.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>CDDVV</sub>  
<div id="cddvv">

The preferred disassembly is:

- ZA0H.B\[W*s*, *offs*\], for a horizontal 8-bit element *ZA* tile slice selection.

- ZA0V.B\[W*s*, *offs*\], for a vertical 8-bit element *ZA* tile slice selection.

Where *offs* is an immediate in the range 0-15 inclusive.

</div>

</div>

###### B1.4.10.2 Accessing a 16-bit element ZA tile

<div class="documents-inline-definition-list">

D <sub>LNXPD</sub>  
<div id="lnxpd">

A 16-bit element *ZA* tile is indicated by a ".H" qualifier following the tile name.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>GWZDM</sub>  
<div id="gwzdm">

There are two tiles named ZA0.H and ZA1.H. Each tile consists of \[SVL<sub>H</sub> × SVL<sub>H</sub>\] 16-bit elements, and occupies half of the *ZA* storage.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NMGXG</sub>  
<div id="nmgxg">

An access to a horizontal or vertical 16-bit element ZA tile slice reads or writes SVL<sub>H</sub> 16-bit elements.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DHKMC</sub>  
<div id="dhkmc">

An access to a horizontal or vertical 16-bit element ZA tile slice is indicated by appending a slice index "\[*N*\]" to the tile name, direction suffix, and qualifier. For example, where *t* is 0 or 1, and *N* is in the range 0 to SVL<sub>H</sub>-1 inclusive:

- ZA*t*H.H\[*N*\] indicates a horizontal 16-bit element *ZA* tile slice selection.

- ZA*t*V.H\[*N*\] indicates a vertical 16-bit element *ZA* tile slice selection.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZSWJW</sub>  
<div id="zswjw">

Horizontal and vertical ZA*t*.H slice accesses, where *t* is 0 or 1, are illustrated in the following diagram for SVL of 256 bits:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-5 Horizontal and vertical ZAt.H slice for SVL of 256</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a72c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a72c" alt="Horizontal and vertical ZAt.H slice for SVL of 256" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BTLQC</sub>  
<div id="btlqc">

An access to the horizontal slice ZA*t*H.H\[*N*\] reads or writes the SVL<sub>H</sub> 16-bit elements in *ZA* array vector ZA.H\[*t* + 2 \* *N*\].

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NGJBJ</sub>  
<div id="ngjbj">

An access to the vertical slice ZA*t*V.H\[*N*\] reads or writes the 16-bit element \[*N*\] within each horizontal slice of ZA*t*.H.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>RHQJT</sub>  
<div id="rhqjt">

The preferred disassembly is as follows:

- ZA*t*H.H\[W*s*, *offs*\], for a horizontal 16-bit element *ZA* tile slice selection.

- ZA*t*V.H\[W*s*, *offs*\], for a vertical 16-bit element *ZA* tile slice selection.

Where *t* is 0 or 1, and *offs* is an immediate in the range 0-7 inclusive.

</div>

</div>

###### B1.4.10.3 Accessing a 32-bit element ZA tile

<div class="documents-inline-definition-list">

D <sub>HBKZV</sub>  
<div id="hbkzv">

A 32-bit element *ZA* tile is indicated by a ".S" qualifier following the tile name.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>RDRRT</sub>  
<div id="rdrrt">

There are four tiles named ZA0.S, ZA1.S, ZA2.S, and ZA3.S. Each tile consists of \[SVL<sub>S</sub> × SVL<sub>S</sub>\] 32-bit elements, and occupies a quarter of the *ZA* storage.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XFPPL</sub>  
<div id="xfppl">

An access to a horizontal or vertical 32-bit element ZA tile slice reads or writes SVL<sub>S</sub> 32-bit elements.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>JFPSJ</sub>  
<div id="jfpsj">

An access to a horizontal or vertical 32-bit element ZA tile slice is indicated by appending a slice index "\[*N*\]" to the tile name, direction suffix, and qualifier. For example, where *t* is 0, 1, 2, or 3, and *N* is in the range 0 to SVL<sub>S</sub>-1 inclusive:

- ZA*t*H.S\[*N*\] indicates a horizontal 32-bit element *ZA* tile slice selection.

- ZA*t*V.S\[*N*\] indicates a vertical 32-bit element *ZA* tile slice selection.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SZXZR</sub>  
<div id="szxzr">

Horizontal and vertical ZA*t*.S slice accesses, where *t* is 0, 1, 2, or 3, are illustrated in the following diagram for SVL of 256 bits:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-6 Horizontal and vertical ZAt.S slice for SVL of 256</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a628?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a628" alt="Horizontal and vertical ZAt.S slice for SVL of 256" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JBJZY</sub>  
<div id="jbjzy">

An access to the horizontal slice ZA*t*H.S\[*N*\] reads or writes the SVL<sub>S</sub> 32-bit elements in *ZA* array vector ZA.S\[*t* + 4 \* *N*\].

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GBYSJ</sub>  
<div id="gbysj">

An access to the vertical slice ZA*t*V.S\[*N*\] reads or writes the 32-bit element \[*N*\] within each horizontal slice of ZA*t*.S.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>LQLJH</sub>  
<div id="lqljh">

The preferred disassembly is:

- ZA*t*H.S\[W*s*, *offs*\], for a horizontal 32-bit element *ZA* tile slice selection.

- ZA*t*V.S\[W*s*, *offs*\], for a vertical 32-bit element *ZA* tile slice selection.

Where *t* is 0, 1, 2, or 3, and *offs* is 0, 1, 2, or 3.

</div>

</div>

###### B1.4.10.4 Accessing a 64-bit element ZA tile

<div class="documents-inline-definition-list">

D <sub>TWMMM</sub>  
<div id="twmmm">

A 64-bit element *ZA* tile is indicated by a ".D" qualifier following the tile name.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>THPSD</sub>  
<div id="thpsd">

There are eight tiles named ZA0.D, ZA1.D, ZA2.D, ZA3.D, ZA4.D, ZA5.D, ZA6.D, and ZA7.D. Each tile consists of \[SVL<sub>D</sub> × SVL<sub>D</sub>\] 64-bit elements, and occupies an eighth of the *ZA* storage.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZXYBQ</sub>  
<div id="zxybq">

An access to a horizontal or vertical 64-bit element ZA tile slice reads or writes SVL<sub>D</sub> 64-bit elements.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DCXSX</sub>  
<div id="dcxsx">

An access to a horizontal or vertical 64-bit element ZA tile slice is indicated by appending a slice index "\[*N*\]" to the tile name, direction suffix, and qualifier. For example, where *t* is in the range 0-7 inclusive, and *N* is in the range 0 to SVL<sub>D</sub>-1 inclusive:

- ZA*t*H.D\[*N*\] indicates a horizontal 64-bit element *ZA* tile slice selection.

- ZA*t*V.D\[*N*\] indicates a vertical 64-bit element *ZA* tile slice selection.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LGJZC</sub>  
<div id="lgjzc">

Horizontal and vertical ZA*t*.D slice accesses, where *t* is in the range 0-7 inclusive, are illustrated in the following diagram for SVL of 256 bits:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-7 Horizontal and vertical ZAt.D slice for SVL of 256</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4a4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4a4" alt="Horizontal and vertical ZAt.D slice for SVL of 256" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CVVJK</sub>  
<div id="cvvjk">

An access to the horizontal slice ZA*t*H.D\[*N*\] reads or writes the SVL<sub>D</sub> 64-bit elements in *ZA* array vector ZA.D\[*t* + 8 \* *N*\].

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JYQKK</sub>  
<div id="jyqkk">

An access to the vertical slice ZA*t*V.D\[*N*\] reads or writes the 64-bit element \[*N*\] within each horizontal slice of ZA*t*.D.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>MQQPX</sub>  
<div id="mqqpx">

The preferred disassembly is:

- ZA*t*H.D\[W*s*, *offs*\], for a horizontal 64-bit element *ZA* tile slice selection.

- ZA*t*V.D\[W*s*, *offs*\], for a vertical 64-bit element *ZA* tile slice selection.

Where *t* is in the range 0-7 inclusive, and *offs* is 0 or 1.

</div>

</div>

###### B1.4.10.5 Accessing a 128-bit element ZA tile

<div class="documents-inline-definition-list">

D <sub>GZDSH</sub>  
<div id="gzdsh">

A 128-bit element *ZA* tile is indicated by a ".Q" qualifier following the tile name.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>RPMJL</sub>  
<div id="rpmjl">

There are 16 tiles named ZA0.Q, ZA1.Q, ZA2.Q, ZA3.Q, ZA4.Q, ZA5.Q, ZA6.Q, ZA7.Q, ZA8.Q, ZA9.Q, ZA10.Q, ZA11.Q, ZA12.Q, ZA13.Q, ZA14.Q, and ZA15.Q. Each tile consists of \[SVL<sub>Q</sub> × SVL<sub>Q</sub>\] 128-bit elements, and occupies 1/16 of the *ZA* storage.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QGHPF</sub>  
<div id="qghpf">

An access to a horizontal or vertical 128-bit element ZA tile slice reads or writes SVL<sub>Q</sub> 128-bit elements.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>RLQKW</sub>  
<div id="rlqkw">

An access to a horizontal or vertical 128-bit element ZA tile slice is indicated by appending a slice index "\[*N*\]" to the tile name, direction suffix, and qualifier. For example, where *t* is in the range 0-15 inclusive, and *N* is in the range 0 to SVL<sub>Q</sub>-1 inclusive:

- ZA*t*H.Q\[*N*\] indicates a horizontal 128-bit element *ZA* tile slice selection.

- ZA*t*V.Q\[*N*\] indicates a vertical 128-bit element *ZA* tile slice selection.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YQPWS</sub>  
<div id="yqpws">

Horizontal and vertical ZA*t*.Q slice accesses, where *t* is in the range 0-15 inclusive, are illustrated in the following diagram for SVL of 256 bits:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-8 Horizontal and vertical ZAt.Q slice for SVL of 256</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898f3?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898f3" alt="Horizontal and vertical ZAt.Q slice for SVL of 256" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PJTQJ</sub>  
<div id="pjtqj">

An access to the horizontal slice ZA*t*H.Q\[*N*\] reads or writes the SVL<sub>Q</sub> 128-bit elements in *ZA* array vector ZA.Q\[*t* + 16 \* *N*\].

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TRJFZ</sub>  
<div id="trjfz">

An access to the vertical slice ZA*t*V.Q\[*N*\] reads or writes the 128-bit element \[*N*\] within each horizontal slice of ZA*t*.Q.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>VCLJP</sub>  
<div id="vcljp">

The preferred disassembly is:

- ZA*t*H.Q\[W*s*, 0\], for a horizontal 128-bit element *ZA* tile slice selection.

- ZA*t*V.Q\[W*s*, 0\], for a vertical 128-bit element *ZA* tile slice selection.

Where *t* is in the range 0-15 inclusive, and the slice index offset is always zero.

</div>

</div>
