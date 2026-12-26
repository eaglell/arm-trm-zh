##### ​C8.2.257
FMULX

##### C8.2.257 FMULX

Floating-point multiply extended (predicated)

This instruction multiplies Active floating-point elements of the first source vector by the corresponding floating-point elements of the second source vector except that ∞×0.0 gives 2.0 instead of NaN, and destructively places the results in the corresponding elements of the first source vector. Inactive elements in the destination vector register remain unmodified.

The instruction can be used with `FRECPX` to safely convert arbitrary elements in mathematical vector space to unit vectors or direction vectors with length 1.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a861?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a861" />

</div>

###### Encoding

<div>

    FMULX  <Zdn>.<T>, <Pg>/M, <Zdn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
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
<a href="" id="isa_fmulx_z_p_zz_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_fmulx_z_p_zz_t__37">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Pg\>  
<a href="" id="isa_fmulx_z_p_zz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmulx_z_p_zz_zm">​</a>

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
    var result : bits(VL);
    for e = 0 to elements-1 do
        var res : bits(esize);
        let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
        if ActivePredicateElement{PL}(mask, e, esize) then
            let element2 : bits(esize) = GetElem{esize, VL}(operand2, e);
            res = FPMulX{esize}(element1, element2, FPCR());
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
