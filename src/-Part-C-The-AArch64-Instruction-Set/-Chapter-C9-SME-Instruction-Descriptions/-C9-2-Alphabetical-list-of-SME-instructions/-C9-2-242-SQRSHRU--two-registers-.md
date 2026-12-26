##### ​C9.2.242
SQRSHRU (two registers)

##### C9.2.242 SQRSHRU (two registers)

Multi-vector signed 32-bit integer saturating rounding shift right narrow by immediate to unsigned 16-bit integer

This instruction shifts right by an immediate value the signed integer value in each element of the two source vectors, and places the rounded results in the half-width destination elements. Each result element is saturated to the half-width N-bit element’s unsigned integer range 0 to (2<sup>N</sup>)-1. The immediate shift amount is an unsigned value in the range 1 to 16.

This instruction is unpredicated.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89964?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89964" />

</div>

###### Encoding

<div>

    SQRSHRU  <Zd>.H, { <Zn1>.S-<Zn2>.S }, #<const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 16;
    let n : integer = UInt(Zn::‘0’);
    let d : integer = UInt(Zd);
    let shift : integer = esize - UInt(imm4);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sqrshru_z_mz2_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_sqrshru_z_mz2_zn1__4">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Zn2\>  
<a href="" id="isa_sqrshru_z_mz2_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<const\>  
<a href="" id="isa_sqrshru_z_mz2_const__10">​</a>

Is the immediate shift amount, in the range 1 to 16, encoded as 16 minus “imm4”.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (2 * esize);
    var result : bits(VL);
    for r = 0 to 1 do
        let operand : bits(VL) = Z{VL}(n+r);
        for e = 0 to elements-1 do
            let element : bits(2 * esize) = GetElem{2 * esize, VL}(operand, e);
            let res : integer = (SInt(element) + 1 << (shift-1)) >> shift;
            result = SetElem{VL, esize}(result, r*elements + e, UnsignedSat{esize}(res));
        end;
    end;
    Z{VL}(d) = result;

</div>
