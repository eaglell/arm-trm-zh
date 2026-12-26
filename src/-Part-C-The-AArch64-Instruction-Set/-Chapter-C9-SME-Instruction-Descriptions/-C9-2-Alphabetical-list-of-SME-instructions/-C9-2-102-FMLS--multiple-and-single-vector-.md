##### ​C9.2.102
FMLS (multiple and single vector)

##### C9.2.102 FMLS (multiple and single vector)

Multi-vector floating-point fused multiply-subtract by vector

This instruction multiplies the floating-point elements of the two or four first source vectors and the second source vector. The products are subtracted without intermediate rounding from the corresponding floating-point destination ZA elements.

The single-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo half or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA single-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME ZA-targeting floating-point behaviors.

This instruction is unpredicated.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-102-FMLS--multiple-and-single-vector-?lang=en#isa_fmls_za_zzv_iclass_two_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-102-FMLS--multiple-and-single-vector-?lang=en#isa_fmls_za_zzv_iclass_two_za_single_vectors">Two ZA single-vectors</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-102-FMLS--multiple-and-single-vector-?lang=en#isa_fmls_za_zzv_iclass_two_za_single_vectors_of_half_precision_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-102-FMLS--multiple-and-single-vector-?lang=en#isa_fmls_za_zzv_iclass_two_za_single_vectors_of_half_precision_elements">Two ZA single-vectors of half-precision elements</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-102-FMLS--multiple-and-single-vector-?lang=en#isa_fmls_za_zzv_iclass_four_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-102-FMLS--multiple-and-single-vector-?lang=en#isa_fmls_za_zzv_iclass_four_za_single_vectors">Four ZA single-vectors</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-102-FMLS--multiple-and-single-vector-?lang=en#isa_fmls_za_zzv_iclass_four_za_single_vectors_of_half_precision_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-102-FMLS--multiple-and-single-vector-?lang=en#isa_fmls_za_zzv_iclass_four_za_single_vectors_of_half_precision_elements">Four ZA single-vectors of half-precision elements</a>

###### Two ZA single-vectors

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac41?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac41" />

</div>

###### Encoding for the 32-bit variant

(FEAT_SME2) Applies when `(sz == '0')`

<div>

    FMLS  ZA.S[<Wv>, <offs>{, VGx2}], { <Zn1>.S-<Zn2>.S }, <Zm>.S

</div>

###### Encoding for the 64-bit variant

(FEAT_SME2 && FEAT_SME_F64F64) Applies when `(sz == '1')`

<div>

    FMLS  ZA.D[<Wv>, <offs>{, VGx2}], { <Zn1>.D-<Zn2>.D }, <Zm>.D

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if sz == ‘1’ && !IsFeatureImplemented(FEAT_SME_F64F64) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 32 << UInt(sz);
    let n : integer = UInt(Zn);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let nreg : integer{} = 2;

</div>

###### Two ZA single-vectors of half-precision elements

###### (FEAT_SME_F16F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f58?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f58" />

</div>

###### Encoding

<div>

    FMLS  ZA.H[<Wv>, <offs>{, VGx2}], { <Zn1>.H-<Zn2>.H }, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F16F16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 16;
    let n : integer = UInt(Zn);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let nreg : integer{} = 2;

</div>

###### Four ZA single-vectors

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad80?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad80" />

</div>

###### Encoding for the 32-bit variant

(FEAT_SME2) Applies when `(sz == '0')`

<div>

    FMLS  ZA.S[<Wv>, <offs>{, VGx4}], { <Zn1>.S-<Zn4>.S }, <Zm>.S

</div>

###### Encoding for the 64-bit variant

(FEAT_SME2 && FEAT_SME_F64F64) Applies when `(sz == '1')`

<div>

    FMLS  ZA.D[<Wv>, <offs>{, VGx4}], { <Zn1>.D-<Zn4>.D }, <Zm>.D

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if sz == ‘1’ && !IsFeatureImplemented(FEAT_SME_F64F64) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 32 << UInt(sz);
    let n : integer = UInt(Zn);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let nreg : integer{} = 4;

</div>

###### Four ZA single-vectors of half-precision elements

###### (FEAT_SME_F16F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acf1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acf1" />

</div>

###### Encoding

<div>

    FMLS  ZA.H[<Wv>, <offs>{, VGx4}], { <Zn1>.H-<Zn4>.H }, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F16F16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 16;
    let n : integer = UInt(Zn);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_fmls_za_zzv_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_fmls_za_zzv_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_fmls_za_zzv_zn1">​</a>

Is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn”.

<!-- -->

\<Zn2\>  
<a href="" id="isa_fmls_za_zzv_zn2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” plus 1 modulo 32.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmls_za_zzv_zm__2">​</a>

Is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<Zn4\>  
<a href="" id="isa_fmls_za_zzv_zn4">​</a>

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
    for r = 0 to nreg-1 do
        let op1 : bits(VL) = Z{VL}((n+r) MOD 32);
        let op2 : bits(VL) = Z{VL}(m);
        let op3 : bits(VL) = ZAvector{VL}(vec);
        for e = 0 to elements-1 do
            var elem1 : bits(esize) = GetElem{esize, VL}(op1, e);
            elem1 = FPNeg{esize}(elem1, FPCR());
            let elem2 : bits(esize) = GetElem{esize, VL}(op2, e);
            let elem3 : bits(esize) = GetElem{esize, VL}(op3, e);
            let sum : bits(esize) = FPMulAdd_ZA{esize}(elem3, elem1, elem2, FPCR());
            result = SetElem{VL, esize}(result, e, sum);
        end;
        ZAvector{VL}(vec) = result;
        vec = vec + vstride;
    end;

</div>
