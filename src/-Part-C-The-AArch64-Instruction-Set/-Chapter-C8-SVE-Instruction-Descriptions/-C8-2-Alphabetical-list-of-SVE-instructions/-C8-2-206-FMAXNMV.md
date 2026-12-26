##### ​C8.2.206
FMAXNMV

##### C8.2.206 FMAXNMV

Floating-point maximum number recursive reduction to scalar

This instruction calculates a floating-point maximum number horizontally over all lanes of a vector using a recursive pairwise reduction, and places the result in the SIMD&FP scalar destination register. Inactive elements in the source vector are treated as the default NaN.

The behavior is as follows:

- Negative zero compares less than positive zero.
- If one value is numeric and the other is a quiet NaN, the quiet NaN value is ignored and the result is the numeric value.
- When FPCR.DN is 0, if either value is a signaling NaN or if both values are NaNs, the result is a quiet NaN derived as follows:
  - If FPCR.AH is 0:
    - If at least one value is a signaling NaN, the result is a quiet NaN derived from the first signaling NaN value.
    - Otherwise, the result is a quiet NaN derived from the first NaN value.
  - If FPCR.AH is 1, the result is a quiet NaN derived from the first NaN value.
- When FPCR.DN is 1, if either value is a signaling NaN or if both values are NaNs, the result is default NaN.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a065?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a065" />

</div>

###### Encoding

<div>

    FMAXNMV  <V><d>, <Pg>, <Zn>.<T>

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
<a href="" id="isa_fmaxnmv_v_p_z_v__5">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<V\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<d\>  
<a href="" id="isa_fmaxnmv_v_p_z_d__3">​</a>

Is the number \[0-31\] of the destination SIMD&FP register, encoded in the “Vd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_fmaxnmv_v_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fmaxnmv_v_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<T\>  
<a href="" id="isa_fmaxnmv_v_p_z_t__45">​</a>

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
    let identity : bits(esize) = FPDefaultNaN{esize}(FPCR());
    V{esize}(d) = FPReducePredicated{esize, VL, PL}(ReduceOp_FMAXNUM, operand, mask,
                                                    identity, FPCR());

</div>
