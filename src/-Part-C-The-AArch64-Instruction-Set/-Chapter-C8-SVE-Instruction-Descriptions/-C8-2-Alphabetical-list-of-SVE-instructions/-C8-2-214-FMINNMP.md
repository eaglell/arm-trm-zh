##### ​C8.2.214
FMINNMP

##### C8.2.214 FMINNMP

Floating-point minimum number pairwise

This instruction calculates the minimum value of each pair of adjacent floating-point elements within each source vector, and interleaves the results from corresponding lanes. The interleaved result values are destructively placed in the first source vector.

The behavior is as follows for each pairwise operation:

- Negative zero compares less than positive zero.
- If one element is numeric and the other is a quiet NaN, the quiet NaN element is ignored and the result is the numeric element.
- When FPCR.DN is 0, if either element is a signaling NaN or if both elements are NaNs, the result is a quiet NaN derived as follows:
  - If FPCR.AH is 0:
    - If at least one element is a signaling NaN, the result is a quiet NaN derived from the first signaling NaN element.
    - Otherwise, the result is a quiet NaN derived from the first NaN element.
  - If FPCR.AH is 1, the result is a quiet NaN derived from the first NaN element.
- When FPCR.DN is 1, if either element is a signaling NaN or if both elements are NaNs, the result is default NaN.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac20?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac20" />

</div>

###### Encoding

<div>

    FMINNMP  <Zdn>.<T>, <Pg>/M, <Zdn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << (UInt(size) as integer{1, 2, 3});
    let g : integer = UInt(Pg);
    let m : integer = UInt(Zm);
    let dn : integer = UInt(Zdn);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_fminnmp_z_p_zz_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_fminnmp_z_p_zz_t__37">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Pg\>  
<a href="" id="isa_fminnmp_z_p_zz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fminnmp_z_p_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = Z{VL}(dn);
    let operand2 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(m) else Zeros{VL};
    var result : bits(VL) = Z{VL}(dn);
    var element1 : bits(esize);
    var element2 : bits(esize);
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            if IsEven(e) then
                element1 = GetElem{esize, VL}(operand1, e + 0);
                element2 = GetElem{esize, VL}(operand1, e + 1);
            else
                element1 = GetElem{esize, VL}(operand2, e - 1);
                element2 = GetElem{esize, VL}(operand2, e + 0);
            end;
            let res : bits(esize) = FPMinNum{esize}(element1, element2, FPCR());
            result = SetElem{VL, esize}(result, e, res);
        end;
    end;
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
