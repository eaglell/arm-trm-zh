##### ​C9.2.94
FMLAL (multiple vectors, FP8 to FP16)

##### C9.2.94 FMLAL (multiple vectors, FP8 to FP16)

Multi-vector 8-bit floating-point multiply-add to half-precision

This instruction multiplies the 8-bit floating-point elements of the two or four first and second source vectors. The unrounded products are scaled by 2<sup>-UInt(FPMR.LSCALE\[3:0\])</sup> before being added without intermediate rounding to the corresponding half-precision destination ZA elements.

The double-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo half or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA double-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

The 8-bit floating-point encoding format for the elements of the first source vector and the second source vector is selected by `FPMR.F8S1` and `FPMR.F8S2` respectively.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-94-FMLAL--multiple-vectors--FP8-to-FP16-?lang=en#isa_fmlal_za_z8z8w_iclass_two_za_double_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-94-FMLAL--multiple-vectors--FP8-to-FP16-?lang=en#isa_fmlal_za_z8z8w_iclass_two_za_double_vectors">Two ZA double-vectors</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-94-FMLAL--multiple-vectors--FP8-to-FP16-?lang=en#isa_fmlal_za_z8z8w_iclass_four_za_double_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-94-FMLAL--multiple-vectors--FP8-to-FP16-?lang=en#isa_fmlal_za_z8z8w_iclass_four_za_double_vectors">Four ZA double-vectors</a>

###### Two ZA double-vectors

###### (FEAT_SME_F8F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2c3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2c3" />

</div>

###### Encoding

<div>

    FMLAL  ZA.H[<Wv>, <offs1>:<offs2>{, VGx2}], { <Zn1>.B-<Zn2>.B }, { <Zm1>.B-<Zm2>.B }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F8F16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(Zm::‘0’);
    let offset : integer = UInt(o2::‘0’);
    let nreg : integer{} = 2;

</div>

###### Four ZA double-vectors

###### (FEAT_SME_F8F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2cb?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2cb" />

</div>

###### Encoding

<div>

    FMLAL  ZA.H[<Wv>, <offs1>:<offs2>{, VGx4}], { <Zn1>.B-<Zn4>.B }, { <Zm1>.B-<Zm4>.B }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F8F16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let n : integer = UInt(Zn::‘00’);
    let m : integer = UInt(Zm::‘00’);
    let offset : integer = UInt(o2::‘0’);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_fmlal_za_z8z8w_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs1\>  
<a href="" id="isa_fmlal_za_z8z8w_offs1__2">​</a>

Is the first vector select offset, encoded as “o2” times 2.

<!-- -->

\<offs2\>  
<a href="" id="isa_fmlal_za_z8z8w_offs2__2">​</a>

Is the second vector select offset, encoded as “o2” times 2 plus 1.

<!-- -->

\<Zn1\>  
<a href="" id="isa_fmlal_za_z8z8w_zn1__2">​</a>

For the “Two ZA double-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 2.

<a href="" id="isa_fmlal_za_z8z8w_zn1__3">​</a>

For the “Four ZA double-vectors” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn2\>  
<a href="" id="isa_fmlal_za_z8z8w_zn2__2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zm1\>  
<a href="" id="isa_fmlal_za_z8z8w_zm1__3">​</a>

For the “Two ZA double-vectors” variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 2.

<a href="" id="isa_fmlal_za_z8z8w_zm1__4">​</a>

For the “Four ZA double-vectors” variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 4.

<!-- -->

\<Zm2\>  
<a href="" id="isa_fmlal_za_z8z8w_zm2__2">​</a>

Is the name of the second scalable vector register of the second source multi-vector group, encoded as “Zm” times 2 plus 1.

<!-- -->

\<Zn4\>  
<a href="" id="isa_fmlal_za_z8z8w_zn4__2">​</a>

Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as “Zn” times 4 plus 3.

<!-- -->

\<Zm4\>  
<a href="" id="isa_fmlal_za_z8z8w_zm4__2">​</a>

Is the name of the fourth scalable vector register of the second source multi-vector group, encoded as “Zm” times 4 plus 3.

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
        let op1 : bits(VL) = Z{VL}(n+r);
        let op2 : bits(VL) = Z{VL}(m+r);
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
