##### ​C8.2.263
FRECPE

##### C8.2.263 FRECPE

Floating-point reciprocal estimate (unpredicated)

This instruction finds the approximate reciprocal of each floating-point element of the source vector, and places the results in the corresponding elements of the destination vector. This instruction is unpredicated.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2da?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2da" />

</div>

###### Encoding

<div>

    FRECPE  <Zd>.<T>, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_frecpe_z_z_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_frecpe_z_z_t__38">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_frecpe_z_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand : bits(VL) = Z{VL}(n);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element : bits(esize) = GetElem{esize, VL}(operand, e);
        let res : bits(esize) = FPRecipEstimate{esize}(element, FPCR());
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(d) = result;

</div>
