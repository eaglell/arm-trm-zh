##### ​C8.2.580
SDIVR

##### C8.2.580 SDIVR

Signed reversed divide (predicated)

This instruction performs a signed reversed divide on Active elements of the second source vector by the corresponding elements of the first source vector, and destructively places the quotient in the corresponding elements of the first source vector. Inactive elements in the destination vector register remain unmodified.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5b2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5b2" />

</div>

###### Encoding

<div>

    SDIVR  <Zdn>.<T>, <Pg>/M, <Zdn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size IN {‘0x’} then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let dn : integer = UInt(Zdn);
    let m : integer = UInt(Zm);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_sdivr_z_p_zz_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_sdivr_z_p_zz_t__82">​</a>

Is the size specifier, encoded in “size\<0\>”:

| **size\<0\>** | **\<T\>** |
|---------------|-----------|
| `0`           | `S`       |
| `1`           | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_sdivr_z_p_zz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_sdivr_z_p_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = Z{VL}(dn);
    let operand2 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(m) else Zeros{VL};
    var result : bits(VL);

    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            let op1elt : bits(esize) = GetElem{esize, VL}(operand1, e);
            let divisor : integer = SInt(op1elt);
            let op2elt : bits(esize) = GetElem{esize, VL}(operand2, e);
            let dividend : integer = SInt(op2elt);
            var quotient : integer;
            if divisor == 0 then
                quotient = 0;
            elsif dividend < 0 == divisor < 0 then
                // same signs - positive result
                quotient = Abs(dividend) DIVRM Abs(divisor);
            else
                // different signs - negative result
                quotient = -(Abs(dividend) DIVRM Abs(divisor));
            end;
            result = SetElem{VL, esize}(result, e, quotient[esize-1:0]);
        else
            let op1elt : bits(esize) = GetElem{esize, VL}(operand1, e);
            result = SetElem{VL, esize}(result, e, op1elt);
        end;
    end;

    Z{VL}(dn) = result;

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of this instruction.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
