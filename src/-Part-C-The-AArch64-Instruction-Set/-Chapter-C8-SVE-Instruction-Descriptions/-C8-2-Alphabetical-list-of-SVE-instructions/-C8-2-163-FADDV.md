##### ​C8.2.163
FADDV

##### C8.2.163 FADDV

Floating-point add recursive reduction to scalar

This instruction adds horizontally the floating-point values over all lanes of a vector using a recursive pairwise reduction, and places the result in the SIMD&FP scalar destination register. Inactive elements in the source vector are treated as +0.0.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed8986c?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed8986c" />

</div>

###### Encoding

<div>

    FADDV  <V><d>, <Pg>, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Vd);

</div>

###### Assembler Symbols

\<V\>  
<a href="" id="isa_faddv_v_p_z_v__5">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<V\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<d\>  
<a href="" id="isa_faddv_v_p_z_d__3">​</a>

Is the number \[0-31\] of the destination SIMD&FP register, encoded in the “Vd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_faddv_v_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_faddv_v_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<T\>  
<a href="" id="isa_faddv_v_p_z_t__45">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    let identity : bits(esize) = FPZero{esize}(‘0’);
    V{esize}(d) = FPReducePredicated{esize, VL, PL}(ReduceOp_FADD, operand, mask,
                                                    identity, FPCR());

</div>
