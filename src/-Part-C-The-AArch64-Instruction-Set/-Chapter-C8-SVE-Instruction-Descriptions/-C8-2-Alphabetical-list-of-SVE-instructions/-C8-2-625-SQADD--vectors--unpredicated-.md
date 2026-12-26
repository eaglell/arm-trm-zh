##### ​C8.2.625
SQADD (vectors, unpredicated)

##### C8.2.625 SQADD (vectors, unpredicated)

Signed saturating add (unpredicated)

This instruction performs a signed saturating addition of all elements of the first source vector to the corresponding elements of the second source vector, and places the results in the corresponding elements of the destination vector. Each result element is saturated to the N-bit element’s signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1. This instruction is unpredicated.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a277?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a277" />

</div>

###### Encoding

<div>

    SQADD  <Zd>.<T>, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd);
    let unsigned : boolean = FALSE;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sqadd_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_sqadd_z_zz_t__5">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Zn\>  
<a href="" id="isa_sqadd_z_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_sqadd_z_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
        let element2 : bits(esize) = GetElem{esize, VL}(operand2, e);
        if unsigned then
            var res : bits(esize);
            (res, -) = UnsignedSatQ{esize}(UInt(element1) + UInt(element2));
            result = SetElem{VL, esize}(result, e, res);
        else
            var res : bits(esize);
            (res, -) = SignedSatQ{esize}(SInt(element1) + SInt(element2));
            result = SetElem{VL, esize}(result, e, res);
        end;
    end;
    Z{VL}(d) = result;

</div>
