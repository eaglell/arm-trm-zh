##### ​B1.4.12 SME2 Multi-vector operands

##### B1.4.12 SME2 Multi-vector operands

<div class="documents-inline-definition-list">

R <sub>KLRKJ</sub>  
<div id="klrkj">

Multi-vector operands allow certain SME2 instructions to access as source and destination operands:

- A group of 2 or 4 SVE *Z* vector registers.

- A group of 2 or 4 *ZA* tile slices.

- A group of 2, 4, 8, or 16 *ZA* array vectors.

</div>

</div>

###### B1.4.12.1 Z multi-vector operands

<div class="documents-inline-definition-list">

D <sub>PSTFY</sub>  
<div id="pstfy">

A multi-vector operand consisting of 2 or 4 SVE *Z* vector registers is called *Z* multi-vector operand.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VCXBQ</sub>  
<div id="vcxbq">

A *Z* multi-vector operand can occupy:

- Consecutively numbered *Z* registers.

- *Z* registers with strided numbering.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>NYNRZ</sub>  
<div id="nynrz">

A *Z* multi-vector operand occupying 2 consecutively numbered *Z* vectors consists of Z*n+0* and Z*n+1*, where (*n+x* modulo 32) is a register number in the range 0 to 31 inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DZDBM</sub>  
<div id="dzdbm">

A *Z* multi-vector operand occupying 4 consecutively numbered *Z* vectors consists of Z*n+0* to Z*n+3*, where (*n+x* modulo 32) is a register number in the range 0 to 31 inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>VYKCM</sub>  
<div id="vykcm">

The preferred disassembly for a *Z* multi-vector operand of consecutively numbered *Z* vectors is a dash-separated register range, for example { Z0.S-Z1.S } or { Z30.B-Z1.B }. Toolchains must also support assembler source code which uses the alternative comma-separated list notation, for example { Z0.S, Z1.S } or { Z30.B, Z31.B, Z0.B, Z1.B}, and disassemblers may provide an option to select between the dash-separated range and comma-separated list notations.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>PCYZS</sub>  
<div id="pcyzs">

A *Z* multi-vector operand occupying two *Z* vectors with strided register numbering consists of a first register in the range Z0-Z7 or Z16-Z23, followed by a second register with a number that is 8 higher than the first.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>RZTTV</sub>  
<div id="rzttv">

A *Z* multi-vector operand occupying four *Z* vectors with strided register numbering consists of a first register in the range Z0-Z3 or Z16-Z19, followed by three registers with a number that is each 4 higher than the last.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DMTSL</sub>  
<div id="dmtsl">

The preferred disassembly for a *Z* multi-vector operand of *Z* vectors with strided register numbering is a comma-separated register list, for example { Z0.D, Z8.D } or { Z0.H, Z4.H, Z8.H, Z12.H }.

</div>

</div>

###### B1.4.12.2 ZA multi-slice operands

<div class="documents-inline-definition-list">

D <sub>JMCTK</sub>  
<div id="jmctk">

A multi-vector operand consisting of two or four *ZA* tile slices is called *ZA* multi-slice operand.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SCHNH</sub>  
<div id="schnh">

A *ZA* multi-slice operand can occupy:

- Consecutively numbered horizontal *ZA* tile slices.

- Consecutively numbered vertical *ZA* tile slices.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>VXMGC</sub>  
<div id="vxmgc">

In a *ZA* multi-slice operand that consists of:

- Two *ZA* tile slices, the lowest numbered slice is a multiple of 2.

- Four *ZA* tile slices, the lowest numbered slice is a multiple of 4.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>JFDSB</sub>  
<div id="jfdsb">

In instructions operating on *ZA* multi-slice operands, the lowest-numbered slice is selected by rounding down the sum of a 32-bit general-purpose register (slice index register W*s*) and an offset (slice index offset *offs*) to the nearest lower multiple of the number of the slices in the ZA multi-slice operand, modulo the number of slices in the named tile.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XMMKZ</sub>  
<div id="xmmkz">

Instructions operating on the following *ZA* multi-slice operands are treated as <span class="small">UNDEFINED</span>:

- The four-slice operand in a 64-bit element tile when SVL is 128 bits.

- The two-slice operand in a 128-bit element tile when SVL is 128 bits.

- The four-slice operand in a 128-bit element tile when SVL is 128 bits or 256 bits.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>GJTMX</sub>  
<div id="gjtmx">

The preferred disassembly for a *ZA* multi-slice operand is as follows:

- ZA*t*H.*T*\[W*s*, *offs1*:*offs2*\], for horizontal *ZA* two-slice operands, where *offs2* = *offs1* + 1.

- ZA*t*H.*T*\[W*s*, *offs1*:*offs4*\], for horizontal *ZA* four-slice operands, where *offs4* = *offs1* + 3.

- ZA*t*V.*T*\[W*s*, *offs1*:*offs2*\], for vertical *ZA* two-slice operands, where *offs2* = *offs1* + 1.

- ZA*t*V.*T*\[W*s*, *offs1*:*offs4*\], for vertical *ZA* four-slice operands, where *offs4* = *offs1* + 3.

</div>

</div>

###### B1.4.12.3 ZA multi-vector operands

<div class="documents-inline-definition-list">

D <sub>RGXBK</sub>  
<div id="rgxbk">

A multi-vector operand consisting of two, four, eight, or sixteen *ZA* array vectors is called *ZA* multi-vector operand.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>TGDRF</sub>  
<div id="tgdrf">

One *ZA* array vector is called a *ZA* single-vector group.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>FCYGL</sub>  
<div id="fcygl">

Two consecutively-numbered vectors in the *ZA* array are called a *ZA* double-vector group.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>GCTYB</sub>  
<div id="gctyb">

Four consecutively-numbered vectors in the *ZA* array are called a *ZA* quad-vector group.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PMQRQ</sub>  
<div id="pmqrq">

The *ZA* multi-vector operand consists of one, two, or four vector groups, where a vector group is one of the following:

- *ZA* single-vector group.

- *ZA* double-vector group.

- *ZA* quad-vector group.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KLBYZ</sub>  
<div id="klbyz">

The SME2 architecture includes multi-vector instructions that access a *ZA* multi-vector operand consisting of the same number of vector groups as there are vectors in each *Z* multi-vector operand.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HPKZM</sub>  
<div id="hpkzm">

The preferred disassembly for a *ZA* multi-vector operand consisting of two or four vector groups, defined in declarations <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#kqzyz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#kqzyz">D<sub>KQZYZ</sub></a>, <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#jwrsn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#jwrsn">D<sub>JWRSN</sub></a>, and <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#ttngh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-12-SME2-Multi-vector-operands?lang=en#ttngh">D<sub>TTNGH</sub></a>, includes the symbol `VGx2` or `VGx4`, respectively. The symbol `VGx2` or `VGx4` can optionally be omitted in assembler source code if it can be inferred from the other operands.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>CLJBX</sub>  
<div id="cljbx">

In instructions that access a *ZA* multi-vector operand, the lowest-numbered vector is selected by the sum of a 32-bit general-purpose register (vector select register W*v*) and an offset (vector select offset *offs*), modulo one of the following values:

- SVL<sub>B</sub> when the operand consists of one *ZA* vector group.

- SVL<sub>B</sub>/2 when the operand consists of two *ZA* vector groups.

- SVL<sub>B</sub>/4 when the operand consists of four *ZA* vector groups.

</div>

</div>

**B1.4.12.3.1 ZA multi-vector operands of single-vector groups**

<div class="documents-inline-definition-list">

D <sub>QFPHH</sub>  
<div id="qfphh">

In instructions where the *ZA* multi-vector operand consists of two single-vector groups, each vector group is held in a separate half of the *ZA* array: ZA\[*n+0*\] and ZA\[SVL<sub>B</sub>/2 + *n+0*\], where *n* is in the range 0 to (SVL<sub>B</sub>/2 - 1) inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>TTHGQ</sub>  
<div id="tthgq">

In instructions where the *ZA* multi-vector operand consists of four single-vector groups, each vector group is held in a separate quarter of the *ZA* array: ZA\[*n+0*\], ZA\[SVL<sub>B</sub>/4 + *n+0*\], ZA\[SVL<sub>B</sub>/2 + *n+0*\], and ZA\[SVL<sub>B</sub>\*3/4 + *n+0*\], where *n* is in the range 0 to (SVL<sub>B</sub>/4 - 1) inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>KQZYZ</sub>  
<div id="kqzyz">

The preferred disassembly for a *ZA* multi-vector operand of single-vector groups is:

- ZA.*T*\[W*v*, *offs*, VGx2\], when the operand consists of two single-vector groups.

- ZA.*T*\[W*v*, *offs*, VGx4\], when the operand consists of four single-vector groups.

Where *offs* is in the range 0 to 7 inclusive, and *T* is one of B, H, S, or D.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BYBQL</sub>  
<div id="bybql">

The mapping between *ZA* multi-vector operands of single-vector groups and 32-bit element *ZA* tile slices when SVL is 256 bits is illustrated in the following diagram:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-15 ZA array vector view and 32-bit element ZA tile slice view for single-vector groups</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89dc6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89dc6" alt="ZA array vector view and 32-bit element ZA tile slice view for single-vector groups" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MLNNG</sub>  
<div id="mlnng">

The mapping between *ZA* multi-vector operands of single-vector groups and 64-bit element *ZA* tile slices when SVL is 256 bits is illustrated in the following diagram:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-16 ZA array vector view and 64-bit element ZA tile slice view for single-vector groups</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897de?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897de" alt="ZA array vector view and 64-bit element ZA tile slice view for single-vector groups" />

</div>

</div>

</div>

**B1.4.12.3.2 ZA multi-vector operands of double-vector groups**

<div class="documents-inline-definition-list">

D <sub>RBSQJ</sub>  
<div id="rbsqj">

In instructions where the *ZA* multi-vector operand consists of one double-vector group, the vector group is held in *ZA* array vectors: ZA\[*n+0*\] to ZA\[*n+1*\], where *n* is a multiple of 2 in the range 0 to (SVL<sub>B</sub> - 2) inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>KKVVG</sub>  
<div id="kkvvg">

In instructions where the *ZA* multi-vector operand consists of two double-vector groups, each vector group is held in a separate half of the *ZA* array: ZA\[*n+0*\] to ZA\[*n+1*\], and ZA\[SVL<sub>B</sub>/2 + *n+0*\] to ZA\[SVL<sub>B</sub>/2 + *n+1*\], where *n* is a multiple of 2 in the range 0 to (SVL<sub>B</sub>/2 - 2) inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>VMYGN</sub>  
<div id="vmygn">

In instructions where the *ZA* multi-vector operand consists of four double-vector groups, each vector group is held in a separate quarter of the *ZA* array: ZA\[*n+0*\] to ZA\[*n+1*\], ZA\[SVL<sub>B</sub>/4 + *n+0*\] to ZA\[SVL<sub>B</sub>/4 + *n+1*\], ZA\[SVL<sub>B</sub>/2 + *n+0*\] to ZA\[SVL<sub>B</sub>/2 + *n+1*\], and ZA\[SVL<sub>B</sub>\*3/4 + *n+0*\] to ZA\[SVL<sub>B</sub>\*3/4 + *n+1*\], where *n* is a multiple of 2 in the range 0 to (SVL<sub>B</sub>/4 - 2) inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>JWRSN</sub>  
<div id="jwrsn">

The preferred disassembly for a *ZA* multi-vector operand of double-vector groups is:

- ZA.*T*\[W*v*, *offs1*:*offs2*\], where: *offs1* is a multiple of 2 in the range 0 to 14 inclusive, when the operand consists of one double-vector group.

- ZA.*T*\[W*v*, *offs1*:*offs2*, VGx2\], where *offs1* is a multiple of 2 in the range 0 to 6 inclusive, when the operand consists of two double-vector groups.

- ZA.*T*\[W*v*, *offs1*:*offs2*, VGx4\], where *offs1* is a multiple of 2 in the range 0 to 6 inclusive, when the operand consists of four double-vector groups.

Where *offs2* = *offs1* + 1, and *T* is one of B, H, S, or D.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LZRTK</sub>  
<div id="lzrtk">

The mapping between *ZA* multi-vector operands of double-vector groups and 32-bit element *ZA* tile slices when SVL is 256 bits is illustrated in the following diagram:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-17 ZA array vector view and 32-bit element ZA tile slice view for double-vector groups</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b4e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b4e" alt="ZA array vector view and 32-bit element ZA tile slice view for double-vector groups" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JYQTB</sub>  
<div id="jyqtb">

The mapping between *ZA* multi-vector operands of double-vector groups and 64-bit element *ZA* tile slices when SVL is 256 bits is illustrated in the following diagram:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-18 ZA array vector view and 64-bit element ZA tile slice view for double-vector groups</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b226?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b226" alt="ZA array vector view and 64-bit element ZA tile slice view for double-vector groups" />

</div>

</div>

</div>

**B1.4.12.3.3 ZA multi-vector operands of quad-vector groups**

<div class="documents-inline-definition-list">

D <sub>WSTWB</sub>  
<div id="wstwb">

In instructions where the *ZA* multi-vector operand consists of one quad-vector group, the vector group is held in *ZA* array vectors: ZA\[*n+0*\] to ZA\[*n+3*\], where *n* is a multiple of 4 in the range 0 to (SVL<sub>B</sub> - 4) inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>QJXHS</sub>  
<div id="qjxhs">

In instructions where the *ZA* multi-vector operand consists of two quad-vector groups, each vector group is held in a separate half of the *ZA* array: ZA\[*n+0*\] to ZA\[*n+3*\], and ZA\[SVL<sub>B</sub>/2 + *n+0*\] to ZA\[SVL<sub>B</sub>/2 + *n+3*\], where *n* is a multiple of 4 in the range 0 to (SVL<sub>B</sub>/2 - 4) inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>BQWJD</sub>  
<div id="bqwjd">

In instructions where the *ZA* multi-vector operand consists of four quad-vector groups, each vector group is held in a separate quarter of the *ZA* array: ZA\[*n+0*\] to ZA\[*n+3*\], ZA\[SVL<sub>B</sub>/4 + *n+0*\] to ZA\[SVL<sub>B</sub>/4 + *n+3*\], ZA\[SVL<sub>B</sub>/2 + *n+0*\] to ZA\[SVL<sub>B</sub>/2 + *n+3*\], and ZA\[SVL<sub>B</sub>\*3/4 + *n+0*\] to ZA\[SVL<sub>B</sub>\*3/4 + *n+3*\], where *n* is a multiple of 4 in the range 0 to (SVL<sub>B</sub>/4 - 4) inclusive.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>TTNGH</sub>  
<div id="ttngh">

The preferred disassembly for a *ZA* multi-vector operand of quad-vector groups is:

- ZA.*T*\[W*v*, *offs1*:*offs4*\], where: *offs1* is a multiple of 4 in the range 0 to 12 inclusive, when the operand consists of one quad-vector group.

- ZA.*T*\[W*v*, *offs1*:*offs4*, VGx2\], where *offs1* is 0 or 4, when the operand consists of two quad-vector groups.

- ZA.*T*\[W*v*, *offs1*:*offs4*, VGx4\], where *offs1* is 0 or 4, when the operand consists of four quad-vector groups.

Where *offs4* = *offs1* + 3, and *T* is one of B, H, S, or D.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZNSGW</sub>  
<div id="znsgw">

The mapping between *ZA* multi-vector operands of quad-vector groups and 32-bit element *ZA* tile slices when SVL is 256 bits is illustrated in the following diagram:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-19 ZA array vector view and 32-bit element ZA tile slice view for quad-vector groups</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aaf6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aaf6" alt="ZA array vector view and 32-bit element ZA tile slice view for quad-vector groups" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KBMLX</sub>  
<div id="kbmlx">

The mapping between *ZA* multi-vector operands of quad-vector groups and 64-bit element *ZA* tile slices when SVL is 256 bits is illustrated in the following diagram:

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure B1-20 ZA array vector view and 64-bit element ZA tile slice view for quad-vector groups</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aef9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aef9" alt="ZA array vector view and 64-bit element ZA tile slice view for quad-vector groups" />

</div>

</div>

</div>
