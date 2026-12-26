##### ​C8.2.278
FSUBR (immediate)

##### C8.2.278 FSUBR (immediate)

Floating-point reversed subtract from immediate (predicated)

This instruction reverse subtracts from an immediate each Active floating-point element of the source vector, and destructively places the results in the corresponding elements of the source vector. The immediate may take the value +0.5 or +1.0 only. Inactive elements in the destination vector register remain unmodified.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b08c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b08c" />

</div>

###### Encoding

<div>

    FSUBR  <Zdn>.<T>, <Pg>/M, <Zdn>.<T>, <const>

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
    let imm : bits(esize) = if i1 == ‘0’ then FPPointFive{esize}(‘0’) else FPOne{esize}(‘0’);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_fsubr_z_p_zs_zdn__2">​</a>

Is the name of the source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_fsubr_z_p_zs_t__40">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Pg\>  
<a href="" id="isa_fsubr_z_p_zs_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<const\>  
<a href="" id="isa_fsubr_z_p_zs_const__5">​</a>

Is the floating-point immediate value, encoded in “i1”:

| **i1** | **\<const\>** |
|--------|---------------|
| `0`    | `#0.5`        |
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
            res = FPSub{esize}(imm, element1, FPCR());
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
