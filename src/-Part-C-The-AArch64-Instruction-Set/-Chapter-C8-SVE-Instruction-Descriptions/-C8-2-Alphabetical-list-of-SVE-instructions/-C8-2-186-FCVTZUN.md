##### ​C8.2.186
FCVTZUN

##### C8.2.186 FCVTZUN

Floating-point narrowing convert to interleaved unsigned integer, rounding toward zero

This instruction converts each floating-point element of the pair of source vectors to half-width unsigned integer nearer to zero, and places the two-way interleaved results in the corresponding half-width elements of the destination vector.

This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE2p3 \|\| FEAT_SME2p3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a548?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a548" />

</div>

###### Encoding

<div>

    FCVTZUN  <Zd>.<T>, { <Zn1>.<Tb>-<Zn2>.<Tb> }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p3) && !IsFeatureImplemented(FEAT_SME2p3) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn::‘0’);
    let d : integer = UInt(Zd);
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRounding_ZERO;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_fcvtzun_z_mz2_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_fcvtzun_z_mz2_t__106">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `B`        |
| `10`     | `H`        |
| `11`     | `S`        |

<!-- -->

\<Zn1\>  
<a href="" id="isa_fcvtzun_z_mz2_zn1__4">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Tb\>  
<a href="" id="isa_fcvtzun_z_mz2_tb__21">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<Tb\>** |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Zn2\>  
<a href="" id="isa_fcvtzun_z_mz2_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n+0);
    let operand2 : bits(VL) = Z{VL}(n+1);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
        let element2 : bits(esize) = GetElem{esize, VL}(operand2, e);
        let intval1 : bits(esize DIV 2) = FPToFixed{esize DIV 2, esize}(element1, 0, unsigned,
                                                                        FPCR(), rounding);
        result = SetElem{VL, esize DIV 2}(result, 2*e + 0, intval1);
        let intval2 : bits(esize DIV 2) = FPToFixed{esize DIV 2, esize}(element2, 0, unsigned,
                                                                        FPCR(), rounding);
        result = SetElem{VL, esize DIV 2}(result, 2*e + 1, intval2);
    end;
    Z{VL}(d) = result;

</div>
