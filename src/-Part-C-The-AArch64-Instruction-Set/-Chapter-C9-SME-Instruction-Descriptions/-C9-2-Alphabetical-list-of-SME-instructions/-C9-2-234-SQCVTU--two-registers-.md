##### ​C9.2.234
SQCVTU (two registers)

##### C9.2.234 SQCVTU (two registers)

Multi-vector signed 32-bit integer saturating extract narrow to unsigned 16-bit integer

This instruction saturates the signed 32-bit integer value in each element of the two source vectors to unsigned integer value that is half the original source element width, and places the 16-bit results in the half-width destination elements.

This instruction is unpredicated.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adb1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adb1" />

</div>

###### Encoding

<div>

    SQCVTU  <Zd>.H, { <Zn1>.S-<Zn2>.S }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 16;
    let n : integer = UInt(Zn::‘0’);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sqcvtu_z_mz2_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_sqcvtu_z_mz2_zn1__4">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Zn2\>  
<a href="" id="isa_sqcvtu_z_mz2_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (2 * esize);
    var result : bits(VL);
    for r = 0 to 1 do
        let operand : bits(VL) = Z{VL}(n+r);
        for e = 0 to elements-1 do
            let element : integer = SInt(GetElem{2 * esize, VL}(operand, e));
            result = SetElem{VL, esize}(result, r*elements + e, UnsignedSat{esize}(element));
        end;
    end;
    Z{VL}(d) = result;

</div>
