##### ​C9.2.346 UZP
(two registers)

##### C9.2.346 UZP (two registers)

Concatenate elements from two vectors

This instruction concatenates every second element from each of the first and second source vectors and places them in the corresponding elements of the two destination vectors.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-346-UZP--two-registers-?lang=en#isa_uzp_mz_zz_iclass_8_bit_to_64_bit_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-346-UZP--two-registers-?lang=en#isa_uzp_mz_zz_iclass_8_bit_to_64_bit_elements">8-bit to 64-bit elements</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-346-UZP--two-registers-?lang=en#isa_uzp_mz_zz_iclass_128_bit_element" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-346-UZP--two-registers-?lang=en#isa_uzp_mz_zz_iclass_128_bit_element">128-bit element</a>

###### 8-bit to 64-bit elements

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1e6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1e6" />

</div>

###### Encoding

<div>

    UZP  { <Zd1>.<T>-<Zd2>.<T> }, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd::‘0’);

</div>

###### 128-bit element

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab6d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab6d" />

</div>

###### Encoding

<div>

    UZP  { <Zd1>.Q-<Zd2>.Q }, <Zn>.Q, <Zm>.Q

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if MaxImplementedSVL() < 256 then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 128;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd::‘0’);

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_uzp_mz_zz_zd1">​</a>

Is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 2.

<!-- -->

\<T\>  
<a href="" id="isa_uzp_mz_zz_t__5">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Zd2\>  
<a href="" id="isa_uzp_mz_zz_zd2">​</a>

Is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zd” times 2 plus 1.

<!-- -->

\<Zn\>  
<a href="" id="isa_uzp_mz_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_uzp_mz_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    if VL < esize * 2 then EndOfDecode(Decode_UNDEF); end;
    let pairs : integer{} = VL DIV (esize * 2);
    var result0 : bits(VL);
    var result1 : bits(VL);
    for r = 0 to 1 do
        let base : integer{} = r * pairs;
        let operand : bits(VL) = if r == 0 then Z{VL}(n) else Z{VL}(m);
        for p = 0 to pairs-1 do
            let opelt0 : bits(esize) = GetElem{esize, VL}(operand, 2*p+0);
            result0 = SetElem{VL, esize}(result0, base+p, opelt0);
            let opelt1 : bits(esize) = GetElem{esize, VL}(operand, 2*p+1);
            result1 = SetElem{VL, esize}(result1, base+p, opelt1);
        end;
    end;
    Z{VL}(d+0) = result0;
    Z{VL}(d+1) = result1;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
