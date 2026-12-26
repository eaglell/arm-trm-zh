##### ​C8.2.103
CLASTB (SIMD&FP scalar)

##### C8.2.103 CLASTB (SIMD&FP scalar)

Conditionally extract last element to SIMD&FP scalar register

This instruction extracts and zero-extends the Last active element from the source vector register, and destructively places the zero-extended value in the destination and first source SIMD & floating-point scalar register. If there are no Active elements, the least significant element-size bits of the destination and first source SIMD & floating-point scalar register are destructively zero-extended.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b66?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b66" />

</div>

###### Encoding

<div>

    CLASTB  <V><dn>, <Pg>, <V><dn>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let dn : integer = UInt(Vdn);
    let m : integer = UInt(Zm);

</div>

###### Assembler Symbols

\<V\>  
<a href="" id="isa_clastb_v_p_z_v__2">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<V\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<dn\>  
<a href="" id="isa_clastb_v_p_z_dn__2">​</a>

Is the number \[0-31\] of the source and destination SIMD&FP register, encoded in the “Vdn” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_clastb_v_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_clastb_v_p_z_zm__5">​</a>

Is the name of the source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<T\>  
<a href="" id="isa_clastb_v_p_z_t__20">​</a>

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
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(esize) = V{esize}(dn);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(esize);
    let last : integer = LastActiveElement{PL}(mask, esize);
    if last < 0 then
        result = ZeroExtend{esize}(operand1);
    else
        result = GetElem{esize, VL}(operand2, last);
    end;
    V{esize}(dn) = result;

</div>
