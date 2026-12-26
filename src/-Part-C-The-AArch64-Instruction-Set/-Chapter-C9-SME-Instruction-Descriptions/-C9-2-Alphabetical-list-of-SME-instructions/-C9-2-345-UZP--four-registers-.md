##### ​C9.2.345 UZP
(four registers)

##### C9.2.345 UZP (four registers)

Concatenate elements from four vectors

This instruction concatenates every fourth element from each of the four source vectors and places them in the corresponding elements of the four destination vectors.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-345-UZP--four-registers-?lang=en#isa_uzp_mz_z_iclass_8_bit_to_64_bit_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-345-UZP--four-registers-?lang=en#isa_uzp_mz_z_iclass_8_bit_to_64_bit_elements">8-bit to 64-bit elements</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-345-UZP--four-registers-?lang=en#isa_uzp_mz_z_iclass_128_bit_element" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-345-UZP--four-registers-?lang=en#isa_uzp_mz_z_iclass_128_bit_element">128-bit element</a>

###### 8-bit to 64-bit elements

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8995e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8995e" />

</div>

###### Encoding

<div>

    UZP  { <Zd1>.<T>-<Zd4>.<T> }, { <Zn1>.<T>-<Zn4>.<T> }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘11’ && MaxImplementedSVL() < 256 then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn::‘00’);
    let d : integer = UInt(Zd::‘00’);

</div>

###### 128-bit element

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ba7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ba7" />

</div>

###### Encoding

<div>

    UZP  { <Zd1>.Q-<Zd4>.Q }, { <Zn1>.Q-<Zn4>.Q }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if MaxImplementedSVL() < 512 then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 128;
    let n : integer = UInt(Zn::‘00’);
    let d : integer = UInt(Zd::‘00’);

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_uzp_mz_z_zd1__2">​</a>

Is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 4.

<!-- -->

\<T\>  
<a href="" id="isa_uzp_mz_z_t__102">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Zd4\>  
<a href="" id="isa_uzp_mz_z_zd4">​</a>

Is the name of the fourth scalable vector register of the destination multi-vector group, encoded as “Zd” times 4 plus 3.

<!-- -->

\<Zn1\>  
<a href="" id="isa_uzp_mz_z_zn1__6">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn4\>  
<a href="" id="isa_uzp_mz_z_zn4__3">​</a>

Is the name of the fourth scalable vector register of the source multi-vector group, encoded as “Zn” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    if VL < esize * 4 then EndOfDecode(Decode_UNDEF); end;
    let quads : integer{} = VL DIV (esize * 4);
    var result0 : bits(VL);
    var result1 : bits(VL);
    var result2 : bits(VL);
    var result3 : bits(VL);
    for r = 0 to 3 do
        let operand : bits(VL) = Z{VL}(n+r);
        let base : integer{} = r * quads;
        for q = 0 to quads-1 do
            let opelt0 : bits(esize) = GetElem{esize, VL}(operand, 4*q+0);
            result0 = SetElem{VL, esize}(result0, base+q, opelt0);
            let opelt1 : bits(esize) = GetElem{esize, VL}(operand, 4*q+1);
            result1 = SetElem{VL, esize}(result1, base+q, opelt1);
            let opelt2 : bits(esize) = GetElem{esize, VL}(operand, 4*q+2);
            result2 = SetElem{VL, esize}(result2, base+q, opelt2);
            let opelt3 : bits(esize) = GetElem{esize, VL}(operand, 4*q+3);
            result3 = SetElem{VL, esize}(result3, base+q, opelt3);
        end;
    end;
    Z{VL}(d+0) = result0;
    Z{VL}(d+1) = result1;
    Z{VL}(d+2) = result2;
    Z{VL}(d+3) = result3;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
