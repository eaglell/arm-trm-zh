##### ​C9.2.161
LUTI2 (single)

##### C9.2.161 LUTI2 (single)

Lookup table read with 2-bit indexes (single)

This instruction copies 8-bit, 16-bit or 32-bit elements from ZT0 to one destination vector using packed 2-bit indexes from a segment of the source vector register. A segment corresponds to a portion of the source vector that is consumed in order to fill the destination vector. The segment is selected by the vector segment index modulo the total number of segments.

This instruction is unpredicated.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5c6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5c6" />

</div>

###### Encoding

<div>

    LUTI2  <Zd>.<T>, ZT0, <Zn>[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let isize : integer{} = 2;
    let n : integer{} = UInt(Zn);
    let d : integer{} = UInt(Zd);
    let imm : integer{} = UInt(i4);
    let nreg : integer{} = 1;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_luti2_z_ztz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_luti2_z_ztz_t__17">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `B`        |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `RESERVED` |

<!-- -->

\<Zn\>  
<a href="" id="isa_luti2_z_ztz_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<index\>  
<a href="" id="isa_luti2_z_ztz_index__28">​</a>

Is the vector segment index, in the range 0 to 15, encoded in the “i4” field.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    CheckSMEZT0Enabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let segments : integer{} = esize DIV (isize * nreg);
    let segment : integer{} = imm MOD segments;
    let indexes : bits(VL) = Z{VL}(n);
    let dst : integer = d;
    let table : bits(512) = ZT0{512}();
    for r = 0 to nreg-1 do
        let base : integer{} = (segment * nreg + r) * elements;
        var result : bits(VL);
        for e = 0 to elements-1 do
            let index : integer{} = UInt(GetElem{isize, VL}(indexes, base+e));
            let element : bits(32) = GetElem{32, 512}(table, index);
            result = SetElem{VL, esize}(result, e, element[esize-1:0]);
        end;
        Z{VL}(dst+r) = result;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
