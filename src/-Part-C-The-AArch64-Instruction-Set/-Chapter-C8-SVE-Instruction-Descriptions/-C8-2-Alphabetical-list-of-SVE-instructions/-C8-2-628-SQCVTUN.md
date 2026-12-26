##### ​C8.2.628
SQCVTUN

##### C8.2.628 SQCVTUN

Signed 32-bit integer saturating extract narrow to interleaved unsigned 16-bit integer

This instruction saturates the signed integer value in each element of the pair of source vectors to unsigned integer value that is half the original source element width, and places the two-way interleaved results in the half-width destination elements.

This instruction is unpredicated.

###### SVE2

###### (FEAT_SME2 \|\| FEAT_SVE2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3ab?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3ab" />

</div>

###### Encoding

<div>

    SQCVTUN  <Zd>.H, { <Zn1>.S-<Zn2>.S }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let n : integer = UInt(Zn::‘0’);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sqcvtun_z_mz2_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_sqcvtun_z_mz2_zn1__4">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Zn2\>  
<a href="" id="isa_sqcvtun_z_mz2_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (2 * esize);
    var result : bits(VL);
    for e = 0 to elements-1 do
        for i = 0 to 1 do
            let operand : bits(VL) = Z{VL}(n+i);
            let opelt : bits(2 * esize) = GetElem{2 * esize, VL}(operand, e);
            let element : integer = SInt(opelt);
            result = SetElem{VL, esize}(result, 2*e + i, UnsignedSat{esize}(element));
        end;
    end;
    Z{VL}(d) = result;

</div>
