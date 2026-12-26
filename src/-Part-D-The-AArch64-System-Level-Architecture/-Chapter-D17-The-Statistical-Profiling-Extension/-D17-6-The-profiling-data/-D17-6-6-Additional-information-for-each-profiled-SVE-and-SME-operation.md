##### ​D17.6.6 Additional information for each
profiled SVE and SME operation

##### D17.6.6 Additional information for each profiled SVE and SME operation

<div class="documents-inline-definition-list">

I <sub>CKWPL</sub>  
<div id="ckwpl">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1">FEAT_SPEv1p1</a> is implemented, SVE and SME operations are sampled as described in this section.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>WRNLK</sub>  
<div id="wrnlk">

This section uses the following terms:

<span id="cacdjebd">Maximum implemented SVE vector length</span>  
- The *Maximum implemented Streaming SVE vector length* means the implemented width of the SVE scalable vector registers in Streaming SVE mode.

- The *Maximum implemented Non-streaming SVE vector length* means the implemented width of the SVE scalable vector registers in Non-streaming SVE mode.

See <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-1-Maximum-implemented-SVE-vector-lengths?lang=en#beiceffjj1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-1-Maximum-implemented-SVE-vector-lengths?lang=en#beiceffjj1">Maximum implemented SVE vector lengths</a>.

<span id="cacbccjfh0">Effective SVE vector length (VL)</span>  
Means the current SVE vector length, `SVL` or `NSVL`:

- The *Effective Streaming SVE vector length (SVL)* is less than or equal to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd">Maximum implemented Streaming SVE vector length</a>.

- The *Effective Non-streaming SVE vector length (NSVL)* is less than or equal to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd">Maximum implemented Non-streaming SVE vector length</a>.

See <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3">Configurable SVE vector lengths</a>.

<span id="cacddcbed6">Effective tile size</span>  
Means the tile size of the current instruction, determined by `SVL` and the element size used by the instruction. The Effective tile size is less than or equal to the square of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd">Maximum implemented Streaming SVE vector length</a>, divided by the element size.

<span id="caccgfdfe0">Sampled SVE SIMD operation</span>  
Means a sampled operation that reads from or writes to the SVE vector or predicate registers but not the SME ZA storage, and that is not a non-SIMD SVE instruction or operation. This includes instructions with scalar inputs or outputs. Non-SIMD SVE instructions are defined by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#babfgcgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#babfgcgh">Definition of terms</a>. For example, the following instructions are in this category:

- `ADD Z0.S, P7/M, Z0.S, Z1.S`.

- `FMLALB Z2.S, Z3.H, Z4.H`.

- `TBL Z5.H, { Z6.H }, Z7.H`.

- `LASTA W0, P6, Z8.S`.

- `LUTI4 {Z8.H-Z9.H}, ZT0, Z10[2]`.

- `FMAX {Z0.H-Z1.H}, {Z2.H-Z3.H}, {Z4.H-Z5.H}`.

<span id="cachfgggb0">Sampled SME vector SIMD operation</span>  
Means a sampled operation reading from or writing to SME ZA array vectors or tile slices, which is not reading from or writing to a 2D ZA tile. For example, the following instructions are in this category:

- `ADD ZA.S[W8, 3, VGx2], {Z0.S-Z1.S}, {Z2.S-Z3.S}`.

- `FMLAL ZA.S[W9, 4:5, VGx4], {Z4.H-Z7.H}, {Z8.H-Z11.H}`.

- `MOVA Z11.S, P3/M, ZA0H.S[W12,1]`.

- `LD1W {ZA1V.S[W13,0]}, P4/Z, [X1,X2,LSL 2]`.

<span id="cacjhdibd0">Sampled SME tile SIMD operation</span>  
Means a sampled operation reading from or writing to a 2D ZA tile or multiple ZA tiles. For example, the following instructions are in this category:

- `SMOPA ZA0.S, P0/M, P1/M, Z2.B, Z3.B`.

- `ZERO {ZA1.H}`.

<span id="cacdachi">Sampled effective vector length</span>  
Means the length in bits of the vector or vectors operated on by a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0">Sampled SVE SIMD operation</a> or a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0">Sampled SME vector SIMD operation</a>. That is, the number of elements in the vector multiplied by the element size.

In cases where the Sampled effective vector length for the input operands of the sampled operation and the Sampled effective vector length for the output operand of the sampled operation differ, the Sampled effective vector length of the output operand is used.

For a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0">Sampled SVE SIMD operation</a> or a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0">Sampled SME vector SIMD operation</a> which reads or writes only SVE predicate registers, the Sampled effective vector length is:

- The length in bits of the predicate operated on multiplied by 8, when predicate-as-mask encoding is used.

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacbccjfh0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacbccjfh0">VL</a>, when predicate-as-counter encoding is used.

<span id="sampled_effective_tile_size">Sampled effective tile size</span>  
Means the size in bits of the ZA tile or tiles operated on by a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacjhdibd0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacjhdibd0">Sampled SME tile SIMD operation</a>. That is, the number of elements in the ZA tile or tiles multiplied by the element size.

<span id="cacedadi">Sampled predicated operation</span>  
Means a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0">Sampled SVE SIMD operation</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0">Sampled SME vector SIMD operation</a>, or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacjhdibd0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacjhdibd0">Sampled SME tile SIMD operation</a> that is one of:

- An operation that writes to one or more SVE scalable vector registers or ZA tile slices under a Governing predicate or predicates using either zeroing or merging predication.

- A predicated store of a one or more SVE scalable vector registers or ZA tile slices.

For an implementation that samples micro-operations, an SVE or SME instruction might be split up into one or more micro-operations, some of which are predicated and some of which are not predicated.

</div>

</div>

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacedadi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacedadi">Sampled predicated operation</a> excludes operations that do not write a vector register, or do so but not using zeroing or merging predication, and applies to machine instructions rather than aliases. For example, the following instructions are not predicated SVE instructions under this definition:
>
> - `CNTP`, `LASTA`, and `PTRUE` do not write to vector registers.
>
> - `FADDV` and `SMAXV` write scalar values to SIMD&FP registers.
>
> - `COMPACT` and `SEL` (vectors) write to vector registers, and have a predicate operand, but do not use that predicate as a Governing predicate for zeroing or merging predication.
>
> - `MOV` (vector, predicated) appears to be a predicated SVE instruction because it specifies merging predication through the `<PG>/M` operand, but it is actually an alias for the `SEL` (vectors) instruction. However, `MOV` (scalar, predicated) is an alias for the predicated SVE instruction, `CPY` (scalar).

<div class="documents-inline-definition-list">

I <sub>XYGNN</sub>  
<div id="xygnn">

In some implementations, a SIMD instruction might be split into one or more micro-operations, each operating on only a part of the vector or tile specified by the instruction. When such an operation is sampled by the Statistical Profiling Unit (SPU), the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi">Sampled effective vector length</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#sampled_effective_tile_size" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#sampled_effective_tile_size">Sampled effective tile size</a> might be smaller than the Effective vector length or Effective tile size specified by `SVL` or `NSVL`.

Furthermore, some instructions might not affect the whole vector or tile specified by the instruction. For example, a predicated operation or an instruction such as `ZERO` (tiles) that specifies a mask in the instruction. This might affect how an individual micro-operation functions, and, for an implementation that samples operations, how the micro-operation is described by the SPU when sampled.

> <span class="documents-figcap"> Example D17-4 Vector length </span>
>
> <div>
>
> </div>
>
> To support a vector length of 1024 bits, an implementation might split all instructions into four micro-operations on 256-bit vector paths. The implementation must, however, implement 1024-bit wide vector registers.
>
> This behavior might vary based on operation type. For example, an implementation that has a full-width data-path for most operations might choose to break certain complex operations, such as non-contiguous load or stores, into shorter vectors.

> <span class="documents-figcap"> Example D17-5 Effective SVE vector length less-than the Maximum implemented </span>
>
> <div>
>
> </div>
>
> To support an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacbccjfh0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacbccjfh0">Effective SVE vector length</a> less-than the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd">Maximum implemented SVE vector length</a>, an implementation might choose to execute all operations at the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd">Maximum implemented SVE vector length</a> and discard the results above the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacbccjfh0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacbccjfh0">Effective SVE vector length</a>. Discarded results, arising from difference between <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdjebd">Maximum implemented SVE vector length</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacbccjfh0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacbccjfh0">Effective vector length</a>, do not form part of the sampled operation and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi">Sampled effective SVE vector length</a> does not include any discarded portions of the vector.
>
> Results discarded because of predication are part of the sampled operation.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DDCQB</sub>  
<div id="ddcqb">

If an implementation samples micro-operations, then, because any arbitrary translation of architecture instructions to an equivalent sequence of micro-ops is permitted, it is <span class="small">IMPLEMENTATION SPECIFIC</span>, and might vary between operation types, whether an operation due to a SIMD SVE, SME, or Advanced SIMD instruction is treated as an equivalent <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0">Sampled SVE SIMD data-processing operation</a>, a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0">Sampled SME vector SIMD operation</a>, a sampled Advanced SIMD operation, or a sampled scalar operation. This includes SIMD load and store operations.

For example, when all of the following are true, a sampled micro-op generated by a SIMD SVE instruction might be recorded as a sampled Advanced SIMD operation:

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi">Sampled effective vector length</a> is 128 bits.

- The operation is unpredicated, and does not have a predicate register as an input or output.

- The operation has an equivalent Advanced SIMD operation.

This might be because the properties of the instruction are not preserved in the micro-ops after the instruction has been decoded, and so the PE cannot determine the classification of the original instruction at the point where an operation is sampled.

Arm recommends that a SIMD micro-op is sampled as a type appropriate for the SIMD instruction which generated the micro-op. See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-2-Information-collected-for-micro-ops?lang=en#babdcifjd6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-2-Information-collected-for-micro-ops?lang=en#babdcifjd6">Information collected for micro-ops</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LMHHC</sub>  
<div id="lmhhc">

The division of instructions into micro-operations must be fixed prior to sampling to guarantee consistently accurate statistical sampling.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MDBYZ</sub>  
<div id="mdbyz">

A <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0">Sampled SVE SIMD data-processing operation</a> generates a Data processing, SVE vector format <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>, and:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is implemented, then the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>.EVL field records the upper bound of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi">Sampled effective vector length</a> multiplied by the number of vectors operated on by the sampled operation. If the result is greater than 2048 bits, then the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>.EVL field is set to `0b111`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is not implemented, then the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>.EVL field records the upper bound of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi">Sampled effective vector length</a>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is not implemented, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether any of the following Sampled SVE SIMD data-processing operations generate an Other or a Data processing, SVE vector format <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>:

- A data-processing operation which involves the ZT registers.

- A data-processing operation with a multi-vector operand which accesses only SVE scalable vector registers.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MZJMH</sub>  
<div id="mzjmh">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is implemented, then a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacjhdibd0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacjhdibd0">Sampled SME tile SIMD operation</a> generates a Data processing, SME array format <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>, and:

- If the operation operates on the whole ZA array at once, then the Operation Type packet.ETS field is set to `0b1111`.

- Otherwise, the Operation Type packet.ETS field records an upper bound of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#sampled_effective_tile_size" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#sampled_effective_tile_size">Sampled effective tile size</a> for the sampled operation.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is not implemented, then a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacjhdibd0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacjhdibd0">Sampled SME tile SIMD operation</a> generates an Other format Operation Type packet.

> #### Note
>
> The Data processing, SME array format does not record whether the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacjhdibd0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacjhdibd0">Sampled SME tile SIMD operation</a> was predicated, or not.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CYBGV</sub>  
<div id="cybgv">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is implemented, then a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0">Sampled SME vector data-processing operation</a> generates a Data processing, SME array format <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>, and the Operation Type packet.ETS field records an upper bound of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacdachi">Sampled effective vector length</a> multiplied by the number of vectors operated on by the sampled operation.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is not implemented, then a Sampled SME vector data-processing operation generates an Other format Operation Type packet.

> #### Note
>
> The Data processing, SME array format does not record whether the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cachfgggb0">Sampled SME vector data-processing operation</a> was predicated, or not.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LQXZR</sub>  
<div id="lqxzr">

A Sampled SVE vector load/store operation generates a Load/store, SVE or SME format <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MJQCL</sub>  
<div id="mjqcl">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is implemented, then a Sampled SME vector load/store operation generates a Load/store, SVE or SME format <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is not implemented, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether a Sampled SME vector load/store operation generates a Load/store, SVE or SME format or an Unspecified load/store format <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JCLMP</sub>  
<div id="jclmp">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is implemented and a Sampled SME vector load/store operation or Sampled SVE SIMD load/store operation generates a Load/store, SVE or SME format Operation Type packet, then the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>.EVL field records the upper bound of the Sampled effective vector length multiplied by the number of vectors loaded or stored by the sampled operation. If this product is greater than 2048 bits, then the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>.EVL field is set to `0b111`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is not implemented and a Sampled SME vector load/store operation or Sampled SVE SIMD load/store operation generates a Load/store, SVE or SME format Operation Type packet, then the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a>.EVL field records the upper bound of the Sampled effective vector length.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BHKSC</sub>  
<div id="bhksc">

For a sampled SVE cache prefetch operation:

- The profiling operation captures an <span class="small">IMPLEMENTATION DEFINED</span> subset of the information captured for an SVE load instruction.

- The profiling operation treats the operation type as Other when generating the sample records and filtering based on operation.

- It is <span class="small">IMPLEMENTATION DEFINED</span> whether the operation is treated as a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#caccgfdfe0">Sampled SVE SIMD operation</a>:

  - If treated as a Sampled SVE SIMD operation, then the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a> format is Data processing, SVE vector payload.

  - If not treated as a Sampled SVE SIMD operation, then the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-7-Operation-Type-packet?lang=en#packet_spe_operation_type_packet">Operation Type packet</a> format is Other payload.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MYPFF</sub>  
<div id="mypff">

For a sampled non-contiguous SVE load or store operation that makes multiple memory accesses, the sampled data virtual address is the address accessed by a random one of the load or store operations chosen from the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacedadi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacedadi">Sampled predicated operation</a>. If the chosen load or store operation is for an Inactive element, the data virtual address packet is not output.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-4-Additional-information-for-each-profiled-memory-access-operation?lang=en#cacchejc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-4-Additional-information-for-each-profiled-memory-access-operation?lang=en#cacchejc">Additional information for each profiled memory access operation</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NHSYR</sub>  
<div id="nhsyr">

For a sampled contiguous SVE load or store operation that makes multiple memory accesses, the sampled data virtual address is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

- The address accessed for the lowest element in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacedadi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacedadi">Sampled predicated operation</a>.

- The address used for the access containing the lowest Active element in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacedadi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-6-Additional-information-for-each-profiled-SVE-and-SME-operation?lang=en#cacedadi">Sampled predicated operation</a>.

If the corresponding element is an Inactive element, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the data virtual address packet is output.

</div>

</div>
