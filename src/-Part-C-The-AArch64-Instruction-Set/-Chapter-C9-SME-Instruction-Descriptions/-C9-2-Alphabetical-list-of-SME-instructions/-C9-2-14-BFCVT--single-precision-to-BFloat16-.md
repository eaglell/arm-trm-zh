##### ​C9.2.14
BFCVT (single-precision to BFloat16)

##### C9.2.14 BFCVT (single-precision to BFloat16)

Multi-vector single-precision convert to BFloat16

This instruction converts each element of the two source vectors from single-precision to BFloat16 floating-point, and places the results in the half-width destination elements.

This instruction follows SME2 floating-point numerical behaviors corresponding to instructions that place their results in one or more SVE Z vectors.

This instruction is unpredicated.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac70?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac70" />

</div>

###### Encoding

<div>

    BFCVT  <Zd>.H, { <Zn1>.S-<Zn2>.S }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn::‘0’);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_bfcvt_z_mz2_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_bfcvt_z_mz2_zn1__4">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Zn2\>  
<a href="" id="isa_bfcvt_z_mz2_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 32;
    var result : bits(VL);
    let operand1 : bits(VL) = Z{VL}(n+0);
    let operand2 : bits(VL) = Z{VL}(n+1);
    for e = 0 to elements-1 do
        let element1 : bits(32) = GetElem{32, VL}(operand1, e);
        let element2 : bits(32) = GetElem{32, VL}(operand2, e);
        let res1 : bits(16) = FPConvertBF(element1, FPCR());
        let res2 : bits(16) = FPConvertBF(element2, FPCR());
        result = SetElem{VL, 16}(result, e, res1);
        result = SetElem{VL, 16}(result, elements+e, res2);
    end;
    Z{VL}(d) = result;

</div>
