##### ​C8.2.696
SQXTUNB

##### C8.2.696 SQXTUNB

Signed saturating extract narrow to unsigned integer (bottom)

This instruction saturates the signed integer value in each source element to an unsigned integer value that is half the original source element width, and places the results in the even-numbered half-width destination elements, while setting the odd-numbered elements to zero.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae2d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae2d" />

</div>

###### Encoding

<div>

    SQXTUNB  <Zd>.<T>, <Zn>.<Tb>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let tsize : bits(3) = tszh::tszl;
    if !(tsize IN {‘001’, ‘010’, ‘100’}) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16 << HighestSetBitNZ(tsize);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sqxtunb_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_sqxtunb_z_zz_t__90">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<T\>**  |
|----------|----------|------------|
| `0`      | `00`     | `RESERVED` |
| `0`      | `01`     | `B`        |
| `0`      | `10`     | `H`        |
| `0`      | `11`     | `RESERVED` |
| `1`      | `00`     | `S`        |
| `1`      | `01`     | `RESERVED` |
| `1`      | `1x`     | `RESERVED` |

<!-- -->

\<Zn\>  
<a href="" id="isa_sqxtunb_z_zz_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_sqxtunb_z_zz_tb__16">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<Tb\>** |
|----------|----------|------------|
| `0`      | `00`     | `RESERVED` |
| `0`      | `01`     | `H`        |
| `0`      | `10`     | `S`        |
| `0`      | `11`     | `RESERVED` |
| `1`      | `00`     | `D`        |
| `1`      | `01`     | `RESERVED` |
| `1`      | `1x`     | `RESERVED` |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    var result : bits(VL) = Zeros{VL};
    let halfesize : integer{} = esize DIV 2;
    for e = 0 to elements-1 do
        let op1elt : bits(esize) = GetElem{esize, VL}(operand1, e);
        let element1 : integer = SInt(op1elt);
        let res : bits(halfesize) = UnsignedSat{halfesize}(element1);
        result = SetElem{VL, halfesize}(result, 2*e + 0, res);
        result = SetElem{VL, halfesize}(result, 2*e + 1, Zeros{halfesize}());
    end;
    Z{VL}(d) = result;

</div>
