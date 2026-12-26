##### ​C9.2.310
UMLSLL (multiple and single vector)

##### C9.2.310 UMLSLL (multiple and single vector)

Multi-vector unsigned integer multiply-subtract long long by vector

This instruction multiplies each unsigned 8-bit or 16-bit element in the one, two, or four first source vectors by each unsigned 8-bit or 16-bit element in the second source vector, widens each product to 32 bits or 64 bits, and destructively subtracts these values from the corresponding 32-bit or 64-bit elements of the ZA quad-vector groups.

The quad-vector group within all of, each half of, or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo all, half, or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA quad-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction is unpredicated.

ID_AA64SMFR0_EL1.I16I64 indicates whether the 16-bit integer variant is implemented.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-310-UMLSLL--multiple-and-single-vector-?lang=en#isa_umlsll_za_zzv_iclass_one_za_quad_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-310-UMLSLL--multiple-and-single-vector-?lang=en#isa_umlsll_za_zzv_iclass_one_za_quad_vector">One ZA quad-vector</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-310-UMLSLL--multiple-and-single-vector-?lang=en#isa_umlsll_za_zzv_iclass_two_za_quad_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-310-UMLSLL--multiple-and-single-vector-?lang=en#isa_umlsll_za_zzv_iclass_two_za_quad_vectors">Two ZA quad-vectors</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-310-UMLSLL--multiple-and-single-vector-?lang=en#isa_umlsll_za_zzv_iclass_four_za_quad_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-310-UMLSLL--multiple-and-single-vector-?lang=en#isa_umlsll_za_zzv_iclass_four_za_quad_vectors">Four ZA quad-vectors</a>

###### One ZA quad-vector

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899b2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899b2" />

</div>

###### Encoding for the 32-bit variant

(FEAT_SME2) Applies when `(sz == '0')`

<div>

    UMLSLL  ZA.S[<Wv>, <offs1>:<offs4>], <Zn>.B, <Zm>.B

</div>

###### Encoding for the 64-bit variant

(FEAT_SME2 && FEAT_SME_I16I64) Applies when `(sz == '1')`

<div>

    UMLSLL  ZA.D[<Wv>, <offs1>:<offs4>], <Zn>.H, <Zm>.H

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if sz == ‘1’ && !IsFeatureImplemented(FEAT_SME_I16I64) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32 << UInt(sz);
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o2::‘00’);
    let nreg : integer{} = 1;

</div>

###### Two ZA quad-vectors

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac36?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac36" />

</div>

###### Encoding for the 32-bit variant

(FEAT_SME2) Applies when `(sz == '0')`

<div>

    UMLSLL  ZA.S[<Wv>, <offs1>:<offs4>{, VGx2}], { <Zn1>.B-<Zn2>.B }, <Zm>.B

</div>

###### Encoding for the 64-bit variant

(FEAT_SME2 && FEAT_SME_I16I64) Applies when `(sz == '1')`

<div>

    UMLSLL  ZA.D[<Wv>, <offs1>:<offs4>{, VGx2}], { <Zn1>.H-<Zn2>.H }, <Zm>.H

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if sz == ‘1’ && !IsFeatureImplemented(FEAT_SME_I16I64) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32 << UInt(sz);
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o1::‘00’);
    let nreg : integer{} = 2;

</div>

###### Four ZA quad-vectors

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5d9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5d9" />

</div>

###### Encoding for the 32-bit variant

(FEAT_SME2) Applies when `(sz == '0')`

<div>

    UMLSLL  ZA.S[<Wv>, <offs1>:<offs4>{, VGx4}], { <Zn1>.B-<Zn4>.B }, <Zm>.B

</div>

###### Encoding for the 64-bit variant

(FEAT_SME2 && FEAT_SME_I16I64) Applies when `(sz == '1')`

<div>

    UMLSLL  ZA.D[<Wv>, <offs1>:<offs4>{, VGx4}], { <Zn1>.H-<Zn4>.H }, <Zm>.H

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if sz == ‘1’ && !IsFeatureImplemented(FEAT_SME_I16I64) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32 << UInt(sz);
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o1::‘00’);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_umlsll_za_zzv_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs1\>  
<a href="" id="isa_umlsll_za_zzv_offs1__3">​</a>

For the “One ZA quad-vector” variants: is the first vector select offset, encoded as “o2” times 4.

<a href="" id="isa_umlsll_za_zzv_offs1__4">​</a>

For the “Four ZA quad-vectors” and “Two ZA quad-vectors” variants: is the first vector select offset, encoded as “o1” times 4.

<!-- -->

\<offs4\>  
<a href="" id="isa_umlsll_za_zzv_offs4">​</a>

For the “One ZA quad-vector” variants: is the fourth vector select offset, encoded as “o2” times 4 plus 3.

<a href="" id="isa_umlsll_za_zzv_offs4__2">​</a>

For the “Four ZA quad-vectors” and “Two ZA quad-vectors” variants: is the fourth vector select offset, encoded as “o1” times 4 plus 3.

<!-- -->

\<Zn\>  
<a href="" id="isa_umlsll_za_zzv_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_umlsll_za_zzv_zm__2">​</a>

Is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_umlsll_za_zzv_zn1">​</a>

Is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn”.

<!-- -->

\<Zn2\>  
<a href="" id="isa_umlsll_za_zzv_zn2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” plus 1 modulo 32.

<!-- -->

\<Zn4\>  
<a href="" id="isa_umlsll_za_zzv_zn4">​</a>

Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as “Zn” plus 3 modulo 32.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let vectors : integer = VL DIV 8;
    let vstride : integer = vectors DIV nreg;
    let vbase : bits(32) = X{32}(v);
    var vec : integer = (UInt(vbase) + offset) MOD vstride;
    var result : bits(VL);
    vec = vec - vec MOD 4;
    for r = 0 to nreg-1 do
        let operand1 : bits(VL) = Z{VL}((n+r) MOD 32);
        let operand2 : bits(VL) = Z{VL}(m);
        for i = 0 to 3 do
            let operand3 : bits(VL) = ZAvector{VL}(vec+i);
            for e = 0 to elements-1 do
                let element1 : integer = UInt(GetElem{esize DIV 4, VL}(operand1, 4*e+i));
                let element2 : integer = UInt(GetElem{esize DIV 4, VL}(operand2, 4*e+i));
                let product : bits(esize) = (element1 * element2)[esize-1:0];
                let element3 : bits(esize) = GetElem{esize, VL}(operand3, e);
                result = SetElem{VL, esize}(result, e, element3 - product);
            end;
            ZAvector{VL}(vec+i) = result;
        end;
        vec = vec + vstride;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
