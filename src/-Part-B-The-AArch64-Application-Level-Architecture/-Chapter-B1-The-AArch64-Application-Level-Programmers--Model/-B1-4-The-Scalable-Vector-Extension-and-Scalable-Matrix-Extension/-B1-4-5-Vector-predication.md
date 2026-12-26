##### ​B1.4.5 Vector predication

##### B1.4.5 Vector predication

<div class="documents-inline-definition-list">

R <sub>JFJZX</sub>  
<div id="jfjzx">

There are the following vector predication concepts:

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beigchhhe5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beigchhhe5">Predicate-as-mask</a>, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> is implemented.

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beifbhfcb3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beifbhfcb3">Predicate-as-counter</a>, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sve2p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sve2p1">FEAT_SVE2p1</a> is implemented.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HWRFM</sub>  
<div id="hwrfm">

The assembler syntax for a predicate register is of the form:

- `Pg` for predicate-as-mask.

- `PNg` for predicate-as-counter.

`Pg` and `PNg` refer to the same SVE predicate register.

</div>

</div>

The remainder of this section contains:

<div>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beigchhhe5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beigchhhe5">Predicate-as-mask</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beifbhfcb3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beifbhfcb3">Predicate-as-counter</a>

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beidahabc8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#beidahabc8">SVE predicated instructions</a>

</div>

###### B1.4.5.1 Predicate-as-mask

<div class="documents-inline-definition-list">

I <sub>JHCTW</sub>  
<div id="jhctw">

Most SVE instructions interpret SVE predicate registers as a predicate-as-mask encoding.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XMPLM</sub>  
<div id="xmplm">

A predicate-as-mask encoding is divided into 1-bit, 2-bit, 4-bit, or 8-bit *predicate elements*. Each predicate element corresponds to a vector element in an SVE scalable vector register.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XVRKX</sub>  
<div id="xvrkx">

Unless an instruction description states otherwise, SVE instructions treat an SVE predicate register as containing one or more predicate elements of equal size.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XCZQR</sub>  
<div id="xczqr">

When an SVE instruction treats an SVE predicate register as containing multiple predicate elements, the element size is encoded in the opcode of the instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HRPMD</sub>  
<div id="hrpmd">

If the lowest-numbered bit of a predicate element is 0, the value of the predicate element is FALSE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DNMFH</sub>  
<div id="dnmfh">

If the lowest-numbered bit of a predicate element is 1, the value of the predicate element is TRUE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LTGQC</sub>  
<div id="ltgqc">

For SVE instructions that generate predicate-as-mask encodings, all bits except the lowest-numbered bit of each destination predicate element are set to zero if all the following are true:

- The instructions are not used to move and permute predicate elements.

- The instructions are not predicate logical operations.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HBMLS</sub>  
<div id="hbmls">

For SVE instructions that consume predicate-as-mask encodings, all bits except the lowest-numbered bit of each source predicate element are ignored on reads if all the following are true:

- The instructions are not used to move and permute predicate elements.

- The instructions are not predicate logical operations.

</div>

</div>

###### B1.4.5.2 Predicate-as-counter

<div class="documents-inline-definition-list">

R <sub>DSFKR</sub>  
<div id="dsfkr">

SME2 and SVE2.1 multi-vector instructions interpret bits\[15:0\] of SVE predicate registers as a *predicate-as-counter encoding*:

<div>

<table id="tbl_beigedeac7">
<caption>Table B1-4 Predicate-as-counter encoding</caption>
<thead>
<tr class="header">
<th><p>Bit[15]</p>
<p>Invert</p></th>
<th><p>Bits[14:(LSZ+1)]<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#fn_tbl_beigedeac7_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#fn_tbl_beigedeac7_a"><sup>a</sup></a></p>
<p>Element count<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#fn_tbl_beigedeac7_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#fn_tbl_beigedeac7_b"><sup>b</sup></a></p></th>
<th><p>Bits[LSZ:0]</p>
<p>Element size</p></th>
<th>Meaning</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0bX</code></td>
<td><code>0bXXXXXXXXXXXXXX</code></td>
<td><code>0b1</code></td>
<td>Byte-size elements</td>
</tr>
<tr class="even">
<td><code>0bX</code></td>
<td><code>0bXXXXXXXXXXXXX</code></td>
<td><code>0b10</code></td>
<td>Halfword-size elements</td>
</tr>
<tr class="odd">
<td><code>0bX</code></td>
<td><code>0bXXXXXXXXXXXX</code></td>
<td><code>0b100</code></td>
<td>Word-size elements</td>
</tr>
<tr class="even">
<td><code>0bX</code></td>
<td><code>0bXXXXXXXXXXX</code></td>
<td><code>0b1000</code></td>
<td>Doubleword-size elements</td>
</tr>
<tr class="odd">
<td><code>0bX</code></td>
<td><code>0bXXXXXXXXXXX</code></td>
<td><code>0b0000</code></td>
<td>Any-size elements. All FALSE predicate.</td>
</tr>
</tbody>
</table>

Table B1-4 Predicate-as-counter encoding

<div>

<span id="fn_tbl_beigedeac7_a">a.</span> LSZ is the number of trailing zeros in the element size field.

<span id="fn_tbl_beigedeac7_b">b.</span> The 4 most significant bits are reserved.

</div>

</div>

Element size, bits\[LSZ:0\]  
For values shown in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#tbl_beigedeac7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#tbl_beigedeac7">Table B1-4</a> other than `0b0000`:

- Number of trailing zeros is log<sub>2</sub>(element size in bytes).

  For example, 2 trailing zeros is log<sub>2</sub>(4 bytes). This means word-size elements.

Element count, bits\[14:(LSZ+1)\]  
An unsigned integer value:

- The number of consecutive elements, starting from element 0, that are TRUE or FALSE according to bit\[15\].

Invert, bit\[15\]  
`0b0`  
\[14:(LSZ+1)\] is holding the number of TRUE elements. All other elements are FALSE.

`0b1`  
\[14:(LSZ+1)\] is holding the number of FALSE elements. All other elements are TRUE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZPLKP</sub>  
<div id="zplkp">

The maximum number of elements that the predicate-as-counter encoding can count is four vectors of byte elements, where the length of each vector is the largest architecturally defined length, 2048 bits:

<div>

<table id="tbl_beiiabbbd8">
<caption>Table B1-5</caption>
<thead>
<tr class="header">
<th><p>Bit[15]</p>
<p>Invert</p></th>
<th><p>Bits[14:(LSZ+1)]</p>
<p>Element count</p></th>
<th><p>Bits[LSZ:0]</p>
<p>Element size</p></th>
<th>Total number of bits</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>1 bit</td>
<td><p>4 reserved bits. 10 count bits.</p>
<p>10 count bits can count 1024 elements, which is the number of byte elements in four 2048-bit long vectors.</p></td>
<td>1 bit</td>
<td>16 bits</td>
</tr>
</tbody>
</table>

Table B1-5

</div>

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>BJMYH</sub>  
<div id="bjmyh">

The canonical all-FALSE predicate-as-counter encoding has an element count of zero, with the invert bit set to 0 and an element size field set to `0b0000`.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>JGSYR</sub>  
<div id="jgsyr">

The canonical all-TRUE predicate-as-counter encoding has an element count of zero, with the invert bit set to 1 and a nonzero element size field determined by the generating instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YCRMW</sub>  
<div id="ycrmw">

If the *Effective SVE vector length* (VL) is greater than 128 bits, then an instruction generating a predicate-as-counter encoding sets bits 16 and higher to zero.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SGVTC</sub>  
<div id="sgvtc">

If VL is greater than 128 bits, then an instruction consuming a predicate-as-counter encoding ignores bits 16 and higher.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YSTVC</sub>  
<div id="ystvc">

An instruction consuming a predicate-as-counter encoding uses the least significant bits of the element count field required to count the number of bytes in VL times four. The instruction ignores the more significant bits in the element count field. <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#tbl_beigabjba3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-5-Vector-predication?lang=en#tbl_beigabjba3">Table B1-6</a> gives an example for VL = 512 bits and byte-size elements:

<div>

<table id="tbl_beigabjba3">
<caption>Table B1-6</caption>
<thead>
<tr class="header">
<th><p>Bit[15]</p>
<p>Invert</p></th>
<th><p>Bits[14:(LSZ+1)]</p>
<p>Element count</p></th>
<th><p>Bits[LSZ:0]</p>
<p>Element size</p></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>1 bit</td>
<td><p>4 reserved bits, bits[14:11]. The instruction ignores these.</p>
<p>2 bits, bits[10:9]. The instruction ignores these.</p>
<p>8 count bits, bits[8:1]. The instruction uses these.</p>
<p>8 count bits can count 256 elements, which is the number of byte elements in four 512-bit long vectors.</p></td>
<td>1 bit</td>
</tr>
</tbody>
</table>

Table B1-6

</div>

</div>

</div>

See also:

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beicccdhg2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beicccdhg2">P0-P15</a>.

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3">Configurable SVE vector lengths</a>.

###### B1.4.5.3 SVE predicated instructions

<div class="documents-inline-definition-list">

I <sub>VKHDR</sub>  
<div id="vkhdr">

If an instruction supports predication, it is known as a *predicated instruction*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FNFRN</sub>  
<div id="fnfrn">

The predicate operand that is used to determine the *Active elements* of a predicated instruction is known as the *Governing predicate*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SVYXB</sub>  
<div id="svyxb">

An instruction that does not have a Governing predicate operand and implicitly treats all other vector and predicate elements as Active is known as an *unpredicated instruction*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KNKBN</sub>  
<div id="knkbn">

Many predicated instructions can only use P0-P7 as the Governing predicate.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LZVFJ</sub>  
<div id="lzvfj">

When a Governing predicate element is TRUE, the corresponding element in other vector or predicate operands is an Active element.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CNFLG</sub>  
<div id="cnflg">

When a Governing predicate element is FALSE, the corresponding element in other vector or predicate operands is an *Inactive element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CBYJH</sub>  
<div id="cbyjh">

Predicated instructions process Active elements.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LDXSF</sub>  
<div id="ldxsf">

Predicated instructions do not process Inactive elements.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GJLPZ</sub>  
<div id="gjlpz">

Unpredicated instructions process all elements in their vector or predicate operands.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WLQBD</sub>  
<div id="wlqbd">

When a predicated instruction writes to a vector destination register or a predicate destination register, one of the following happens:

- The Inactive elements in the destination register are set to zero.

- The Inactive elements in the destination register retain their previous value.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QBHRN</sub>  
<div id="qbhrn">

Zeroing predication is performed when the Inactive elements in the destination register are set to zero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YPYRF</sub>  
<div id="ypyrf">

Merging predication is performed when Inactive elements in the destination register retain their previous value.

</div>

</div>
