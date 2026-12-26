##### ​C8.2.210
FMIN (immediate)

##### C8.2.210 FMIN (immediate)

Floating-point minimum with immediate (predicated)

This instruction determines the minimum of an immediate and each Active floating-point element of the source vector, and destructively places the results in the corresponding elements of the source vector. The immediate may take the value +0.0 or +1.0 only.

When FPCR.AH is 0, the behavior is as follows:

- Negative zero compares less than positive zero.
- When FPCR.DN is 0, if the element is a NaN, the result is a quiet NaN derived from it.
- When FPCR.DN is 1, if the element is a NaN, the result is default NaN.

When FPCR.AH is 1, the behavior is as follows:

- If both the element and the immediate are zeros, regardless of the sign of either zero, the result is the immediate.
- If the element is a NaN, regardless of the value of FPCR.DN, the result is the immediate.

Inactive elements in the destination vector register remain unmodified.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a892?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a892" />

</div>

###### Encoding

<div>

    FMIN  <Zdn>.<T>, <Pg>/M, <Zdn>.<T>, <const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << (UInt(size) as integer{1, 2, 3});
    let g : integer = UInt(Pg);
    let dn : integer = UInt(Zdn);
    let imm : bits(esize) = if i1 == ‘0’ then Zeros{esize} else FPOne{esize}(‘0’);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_fmin_z_p_zs_zdn__2">​</a>

Is the name of the source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_fmin_z_p_zs_t__40">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Pg\>  
<a href="" id="isa_fmin_z_p_zs_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<const\>  
<a href="" id="isa_fmin_z_p_zs_const__7">​</a>

Is the floating-point immediate value, encoded in “i1”:

| **i1** | **\<const\>** |
|--------|---------------|
| `0`    | `#0.0`        |
| `1`    | `#1.0`        |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = Z{VL}(dn);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
        var res : bits(esize);
        if ActivePredicateElement{PL}(mask, e, esize) then
            res = FPMin{esize}(element1, imm, FPCR());
        else
            res = element1;
        end;
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of this instruction.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
