##### ​C9.2.93
FMLAL (multiple and single vector, FP8 to FP16)

##### C9.2.93 FMLAL (multiple and single vector, FP8 to FP16)

Multi-vector 8-bit floating-point multiply-add by vector to half-precision

This instruction multiplies the 8-bit floating-point elements of the one, two, or four first source vectors and the second source vector. The unrounded products are scaled by 2<sup>-UInt(FPMR.LSCALE\[3:0\])</sup> before being added without intermediate rounding to the corresponding half-precision destination ZA elements.

The double-vector group within all of, each half of, or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo all, half, or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA double-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

The 8-bit floating-point encoding format for the elements of the first source vector and the second source vector is selected by `FPMR.F8S1` and `FPMR.F8S2` respectively.

This instruction is unpredicated.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-93-FMLAL--multiple-and-single-vector--FP8-to-FP16-?lang=en#isa_fmlal_za_z8z8v_iclass_one_za_double_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-93-FMLAL--multiple-and-single-vector--FP8-to-FP16-?lang=en#isa_fmlal_za_z8z8v_iclass_one_za_double_vector">One ZA double-vector</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-93-FMLAL--multiple-and-single-vector--FP8-to-FP16-?lang=en#isa_fmlal_za_z8z8v_iclass_two_za_double_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-93-FMLAL--multiple-and-single-vector--FP8-to-FP16-?lang=en#isa_fmlal_za_z8z8v_iclass_two_za_double_vectors">Two ZA double-vectors</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-93-FMLAL--multiple-and-single-vector--FP8-to-FP16-?lang=en#isa_fmlal_za_z8z8v_iclass_four_za_double_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-93-FMLAL--multiple-and-single-vector--FP8-to-FP16-?lang=en#isa_fmlal_za_z8z8v_iclass_four_za_double_vectors">Four ZA double-vectors</a>

###### One ZA double-vector

###### (FEAT_SME_F8F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a054?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a054" />

</div>

###### Encoding

<div>

    FMLAL  ZA.H[<Wv>, <offs1>:<offs2>], <Zn>.B, <Zm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F8F16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o3::‘0’);
    let nreg : integer{} = 1;

</div>

###### Two ZA double-vectors

###### (FEAT_SME_F8F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a61b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a61b" />

</div>

###### Encoding

<div>

    FMLAL  ZA.H[<Wv>, <offs1>:<offs2>{, VGx2}], { <Zn1>.B-<Zn2>.B }, <Zm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F8F16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o2::‘0’);
    let nreg : integer{} = 2;

</div>

###### Four ZA double-vectors

###### (FEAT_SME_F8F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aaed?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aaed" />

</div>

###### Encoding

<div>

    FMLAL  ZA.H[<Wv>, <offs1>:<offs2>{, VGx4}], { <Zn1>.B-<Zn4>.B }, <Zm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F8F16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn);
    let m : integer = UInt(‘0’::Zm);
    let offset : integer = UInt(o2::‘0’);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_fmlal_za_z8z8v_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs1\>  
<a href="" id="isa_fmlal_za_z8z8v_offs1">​</a>

For the “One ZA double-vector” variant: is the first vector select offset, encoded as “o3” times 2.

<a href="" id="isa_fmlal_za_z8z8v_offs1__2">​</a>

For the “Four ZA double-vectors” and “Two ZA double-vectors” variants: is the first vector select offset, encoded as “o2” times 2.

<!-- -->

\<offs2\>  
<a href="" id="isa_fmlal_za_z8z8v_offs2">​</a>

For the “One ZA double-vector” variant: is the second vector select offset, encoded as “o3” times 2 plus 1.

<a href="" id="isa_fmlal_za_z8z8v_offs2__2">​</a>

For the “Four ZA double-vectors” and “Two ZA double-vectors” variants: is the second vector select offset, encoded as “o2” times 2 plus 1.

<!-- -->

\<Zn\>  
<a href="" id="isa_fmlal_za_z8z8v_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmlal_za_z8z8v_zm__2">​</a>

Is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_fmlal_za_z8z8v_zn1">​</a>

Is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn”.

<!-- -->

\<Zn2\>  
<a href="" id="isa_fmlal_za_z8z8v_zn2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” plus 1 modulo 32.

<!-- -->

\<Zn4\>  
<a href="" id="isa_fmlal_za_z8z8v_zn4">​</a>

Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as “Zn” plus 3 modulo 32.

###### Operation

<div>

    CheckFPMREnabled();
    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 16;
    let vectors : integer = VL DIV 8;
    let vstride : integer = vectors DIV nreg;
    let vbase : bits(32) = X{32}(v);
    var vec : integer = (UInt(vbase) + offset) MOD vstride;
    var result : bits(VL);
    vec = vec - vec MOD 2;
    for r = 0 to nreg-1 do
        let op1 : bits(VL) = Z{VL}((n+r) MOD 32);
        let op2 : bits(VL) = Z{VL}(m);
        for i = 0 to 1 do
            let op3 : bits(VL) = ZAvector{VL}(vec + i);
            for e = 0 to elements-1 do
                let elem1 : bits(8) = GetElem{8, VL}(op1, 2 * e + i);
                let elem2 : bits(8) = GetElem{8, VL}(op2, 2 * e + i);
                let elem3 : bits(16) = GetElem{16, VL}(op3, e);
                let sum : bits(16) = FP8MulAddFP{16}(elem3, elem1, elem2, FPCR(), FPMR());
                result = SetElem{VL, 16}(result, e, sum);
            end;
            ZAvector{VL}(vec + i) = result;
        end;
        vec = vec + vstride;
    end;

</div>
