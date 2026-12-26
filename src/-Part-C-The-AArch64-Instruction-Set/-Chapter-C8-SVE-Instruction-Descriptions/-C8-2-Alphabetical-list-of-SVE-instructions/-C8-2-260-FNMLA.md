##### ​C8.2.260
FNMLA

##### C8.2.260 FNMLA

Floating-point negated fused multiply-add (predicated)

This instruction multiplies the Active floating-point elements of the first source vector by the corresponding floating-point elements of the second source vector, and adds the result to elements of the third source (addend) vector without intermediate rounding. The negated results are destructively placed in the destination and third source (addend) vector. Inactive elements in the destination vector register remain unmodified.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a07e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a07e" />

</div>

###### Encoding

<div>

    FNMLA  <Zda>.<T>, <Pg>/M, <Zn>.<T>, <Zm>.<T>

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
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_fnmla_z_p_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<T\>  
<a href="" id="isa_fnmla_z_p_zzz_t__48">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_fnmla_z_p_zzz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fnmla_z_p_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fnmla_z_p_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let op1 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    let op2 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(m) else Zeros{VL};
    let op3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        var res : bits(esize);
        if ActivePredicateElement{PL}(mask, e, esize) then
            var elem1 : bits(esize) = GetElem{esize, VL}(op1, e);
            let elem2 : bits(esize) = GetElem{esize, VL}(op2, e);
            var elem3 : bits(esize) = GetElem{esize, VL}(op3, e);
            elem1 = FPNeg{esize}(elem1, FPCR());
            elem3 = FPNeg{esize}(elem3, FPCR());
            let sum : bits(esize) = FPMulAdd{esize}(elem3, elem1, elem2, FPCR());
            res = sum;
        else
            let element : bits(esize) = GetElem{esize, VL}(op3, e);
            res = element;
        end;
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of this instruction.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
