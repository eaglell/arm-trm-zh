##### ​C8.2.825 UCVTF
(bottom, unpredicated)

##### C8.2.825 UCVTF (bottom, unpredicated)

Unsigned integer convert to floating-point (bottom, unpredicated)

This instruction converts each even-numbered unsigned integer element of the source vector to floating-point, and places the results in the overlapping double-width elements of the destination vector.

This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE2p3 \|\| FEAT_SME2p3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fd0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fd0" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.<T>, <Zn>.<Tb>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p3) && !IsFeatureImplemented(FEAT_SME2p3) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_ucvtf_z_z_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_ucvtf_z_z_t__105">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_ucvtf_z_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_ucvtf_z_z_tb__20">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<Tb\>** |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `B`        |
| `10`     | `H`        |
| `11`     | `S`        |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer = VL DIV esize;
    let operand : bits(VL) = Z{VL}(n);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand, 2*e + 0);
        let fpval : bits(esize) = FixedToFP{esize, esize DIV 2}(element, 0, unsigned,
                                                                FPCR(), rounding);
        result = SetElem{VL, esize}(result, e, fpval);
    end;
    Z{VL}(d) = result;

</div>
