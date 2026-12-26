##### ​C8.2.298
LASTB (SIMD&FP scalar)

##### C8.2.298 LASTB (SIMD&FP scalar)

Extract last element to SIMD&FP scalar register

This instruction extracts the Last active element to a SIMD&FP scalar register. If there is an Active element, the Last active element from the final source vector register is extracted. If there are no Active elements, the highest-numbered element is extracted. Then the extracted element is placed in the destination SIMD&FP register.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89aae?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89aae" />

</div>

###### Encoding

<div>

    LASTB  <V><d>, <Pg>, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Vd);

</div>

###### Assembler Symbols

\<V\>  
<a href="" id="isa_lastb_v_p_z_v__7">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<V\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<d\>  
<a href="" id="isa_lastb_v_p_z_d__3">​</a>

Is the number \[0-31\] of the destination SIMD&FP register, encoded in the “Vd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_lastb_v_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_lastb_v_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<T\>  
<a href="" id="isa_lastb_v_p_z_t__62">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(VL) = Z{VL}(n);
    var last : integer = LastActiveElement{PL}(mask, esize);
    if last < 0 then last = elements - 1; end;
    V{esize}(d) = GetElem{esize, VL}(operand, last);

</div>
