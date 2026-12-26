##### ​C8.2.215
FMINNMQV

##### C8.2.215 FMINNMQV

Floating-point minimum number recursive reduction of quadword vector segments

This instruction calculates a floating-point minimum number of the same element numbers from each 128-bit source vector segment using a recursive pairwise reduction, and places each result into the corresponding element number of the 128-bit SIMD&FP destination register. Inactive elements in the source vector are treated as the default NaN.

The behavior is as follows:

- Negative zero compares less than positive zero.
- If one value is numeric and the other is a quiet NaN, the quiet NaN value is ignored and the result is the numeric value.
- When FPCR.DN is 0, if either value is a signaling NaN or if both values are NaNs, the result is a quiet NaN derived as follows:
  - If FPCR.AH is 0:
    - If at least one value is a signaling NaN, the result is a quiet NaN derived from the first signaling NaN value.
    - Otherwise, the result is a quiet NaN derived from the first NaN value.
  - If FPCR.AH is 1, the result is a quiet NaN derived from the first NaN value.
- When FPCR.DN is 1, if either value is a signaling NaN or if both values are NaNs, the result is default NaN.

###### SVE2

###### (FEAT_SVE2p1 \|\| FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab68?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab68" />

</div>

###### Encoding

<div>

    FMINNMQV  <Vd>.<T>, <Pg>, <Zn>.<Tb>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Vd);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fminnmqv_z_p_z_vd__5">​</a>

Is the name of the destination SIMD&FP register, encoded in the “Vd” field.

<!-- -->

\<T\>  
<a href="" id="isa_fminnmqv_z_p_z_t__44">​</a>

Is an arrangement specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `8H`       |
| `10`     | `4S`       |
| `11`     | `2D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_fminnmqv_z_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fminnmqv_z_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_fminnmqv_z_p_z_tb__5">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<Tb\>** |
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
    let segments : integer{} = VL DIV 128;
    let elempersegment : integer = 128 DIV esize;
    let segbits : integer{} = segments*esize;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    let identity : bits(esize) = FPDefaultNaN{esize}(FPCR());
    var result : bits(128) = Zeros{128};
    for e = 0 to elempersegment-1 do
        var stmp : bits(segbits);
        for s = 0 to segments-1 do
            if ActivePredicateElement{PL}(mask, s * elempersegment + e, esize) then
                let opelt : bits(esize) = GetElem{esize, VL}(operand, s * elempersegment + e);
                stmp = SetElem{segbits, esize}(stmp, s, opelt);
            else
                stmp = SetElem{segbits, esize}(stmp, s, identity);
            end;
        end;
        let reduced : bits(esize) = FPReduce{esize, segbits}(ReduceOp_FMINNUM, stmp, FPCR());
        result = SetElem{128, esize}(result, e, reduced);
    end;
    V{128}(d) = result;

</div>
