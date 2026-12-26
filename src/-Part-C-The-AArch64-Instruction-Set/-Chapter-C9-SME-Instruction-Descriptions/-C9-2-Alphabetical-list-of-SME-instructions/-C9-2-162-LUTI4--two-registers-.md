##### ​C9.2.162
LUTI4 (two registers)

##### C9.2.162 LUTI4 (two registers)

Lookup table read with 4-bit indexes (two registers)

This instruction copies 8-bit, 16-bit or 32-bit elements from ZT0 to two destination vectors using packed 4-bit indexes from a segment of the source vector register. A segment corresponds to a portion of the source vector that is consumed in order to fill the destination vector. The segment is selected by the vector segment index modulo the total number of segments.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-162-LUTI4--two-registers-?lang=en#isa_luti4_mz2_ztz_iclass_consecutive" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-162-LUTI4--two-registers-?lang=en#isa_luti4_mz2_ztz_iclass_consecutive">Consecutive</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-162-LUTI4--two-registers-?lang=en#isa_luti4_mz2_ztz_iclass_strided" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-162-LUTI4--two-registers-?lang=en#isa_luti4_mz2_ztz_iclass_strided">Strided</a>

###### Consecutive

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a008?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a008" />

</div>

###### Encoding

<div>

    LUTI4  { <Zd1>.<T>-<Zd2>.<T> }, ZT0, <Zn>[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let isize : integer{} = 4;
    let n : integer = UInt(Zn);
    let dstride : integer = 1;
    let d : integer = UInt(Zd::‘0’);
    let imm : integer{} = UInt(i2);
    let nreg : integer{} = 2;

</div>

###### Strided

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a994?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a994" />

</div>

###### Encoding

<div>

    LUTI4  { <Zd1>.<T>, <Zd2>.<T> }, ZT0, <Zn>[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘10’ || size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let isize : integer{} = 4;
    let n : integer = UInt(Zn);
    let dstride : integer = 8;
    let d : integer = UInt(D::‘0’::Zd);
    let imm : integer{} = UInt(i2);
    let nreg : integer{} = 2;

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_luti4_mz2_ztz_zd1">​</a>

For the “Consecutive” variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 2.

<a href="" id="isa_luti4_mz2_ztz_zd1__3">​</a>

For the “Strided” variant: is the name of the first scalable vector register Z0-Z7 or Z16-Z23 of the destination multi-vector group, encoded as “D:`'0'`:Zd”.

<!-- -->

\<T\>  
<a href="" id="isa_luti4_mz2_ztz_t__17">​</a>

For the “Consecutive” variant: is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `B`        |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `RESERVED` |

<a href="" id="isa_luti4_mz2_ztz_t_bh">​</a>

For the “Strided” variant: is the size specifier, encoded in “size\<0\>”:

| **size\<0\>** | **\<T\>** |
|---------------|-----------|
| `0`           | `B`       |
| `1`           | `H`       |

<!-- -->

\<Zd2\>  
<a href="" id="isa_luti4_mz2_ztz_zd2">​</a>

For the “Consecutive” variant: is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zd” times 2 plus 1.

<a href="" id="isa_luti4_mz2_ztz_zd2__2">​</a>

For the “Strided” variant: is the name of the second scalable vector register Z8-Z15 or Z24-Z31 of the destination multi-vector group, encoded as “D:`'1'`:Zd”.

<!-- -->

\<Zn\>  
<a href="" id="isa_luti4_mz2_ztz_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<index\>  
<a href="" id="isa_luti4_mz2_ztz_index__27">​</a>

Is the vector segment index, in the range 0 to 3, encoded in the “i2” field.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    CheckSMEZT0Enabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let segments : integer{} = (esize DIV (isize * nreg)) as integer{1, 2, 4, 8, 16};
    let segment : integer{} = imm MOD segments;
    let indexes : bits(VL) = Z{VL}(n);
    var dst : integer = d;
    let table : bits(512) = ZT0{512}();
    for r = 0 to nreg-1 do
        let base : integer{} = (segment * nreg + r) * elements;
        var result : bits(VL);
        for e = 0 to elements-1 do
            let index : integer{} = UInt(GetElem{isize, VL}(indexes, base+e));
            let element : bits(32) = GetElem{32, 512}(table, index);
            result = SetElem{VL, esize}(result, e, element[esize-1:0]);
        end;
        Z{VL}(dst) = result;
        dst = dst + dstride;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
