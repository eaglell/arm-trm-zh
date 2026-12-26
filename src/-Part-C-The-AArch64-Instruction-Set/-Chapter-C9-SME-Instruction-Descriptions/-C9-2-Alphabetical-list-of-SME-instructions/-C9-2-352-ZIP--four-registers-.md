##### ​C9.2.352 ZIP
(four registers)

##### C9.2.352 ZIP (four registers)

Interleave elements from four vectors

This instruction places the four-way interleaved elements from the four source vectors in the corresponding elements of the four destination vectors.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-352-ZIP--four-registers-?lang=en#isa_zip_mz_z_iclass_8_bit_to_64_bit_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-352-ZIP--four-registers-?lang=en#isa_zip_mz_z_iclass_8_bit_to_64_bit_elements">8-bit to 64-bit elements</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-352-ZIP--four-registers-?lang=en#isa_zip_mz_z_iclass_128_bit_element" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-352-ZIP--four-registers-?lang=en#isa_zip_mz_z_iclass_128_bit_element">128-bit element</a>

###### 8-bit to 64-bit elements

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b34f?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b34f" />

</div>

###### Encoding

<div>

    ZIP  { <Zd1>.<T>-<Zd4>.<T> }, { <Zn1>.<T>-<Zn4>.<T> }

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

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a20e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a20e" />

</div>

###### Encoding

<div>

    ZIP  { <Zd1>.Q-<Zd4>.Q }, { <Zn1>.Q-<Zn4>.Q }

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
<a href="" id="isa_zip_mz_z_zd1__2">​</a>

Is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 4.

<!-- -->

\<T\>  
<a href="" id="isa_zip_mz_z_t__102">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Zd4\>  
<a href="" id="isa_zip_mz_z_zd4">​</a>

Is the name of the fourth scalable vector register of the destination multi-vector group, encoded as “Zd” times 4 plus 3.

<!-- -->

\<Zn1\>  
<a href="" id="isa_zip_mz_z_zn1__6">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn4\>  
<a href="" id="isa_zip_mz_z_zn4__3">​</a>

Is the name of the fourth scalable vector register of the source multi-vector group, encoded as “Zn” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    if VL < esize * 4 then EndOfDecode(Decode_UNDEF); end;
    let quads : integer{} = VL DIV (esize * 4);
    let operand0 : bits(VL) = Z{VL}(n);
    let operand1 : bits(VL) = Z{VL}(n+1);
    let operand2 : bits(VL) = Z{VL}(n+2);
    let operand3 : bits(VL) = Z{VL}(n+3);
    var result : bits(VL);
    for r = 0 to 3 do
        let base : integer{} = r * quads;
        for q = 0 to quads-1 do
            let op0elt : bits(esize) = GetElem{esize, VL}(operand0, base+q);
            result = SetElem{VL, esize}(result, 4*q+0, op0elt);
            let op1elt : bits(esize) = GetElem{esize, VL}(operand1, base+q);
            result = SetElem{VL, esize}(result, 4*q+1, op1elt);
            let op2elt : bits(esize) = GetElem{esize, VL}(operand2, base+q);
            result = SetElem{VL, esize}(result, 4*q+2, op2elt);
            let op3elt : bits(esize) = GetElem{esize, VL}(operand3, base+q);
            result = SetElem{VL, esize}(result, 4*q+3, op3elt);
        end;
        Z{VL}(d+r) = result;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
