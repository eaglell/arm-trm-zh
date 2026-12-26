##### ​C8.2.680
SQSHL (immediate)

##### C8.2.680 SQSHL (immediate)

Signed saturating shift left by immediate

This instruction shifts left by immediate each Active signed element of the source vector, and destructively places the results in the corresponding elements of the source vector. Each result element is saturated to the N-bit element’s signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1. The immediate shift amount is an unsigned value in the range 0 to number of bits per element minus 1. Inactive elements in the destination vector register remain unmodified.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a58e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a58e" />

</div>

###### Encoding

<div>

    SQSHL  <Zdn>.<T>, <Pg>/M, <Zdn>.<T>, #<const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let tsize : bits(4) = tszh::tszl;
    if tsize == ‘0000’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << HighestSetBitNZ(tsize);
    let g : integer = UInt(Pg);
    let dn : integer = UInt(Zdn);
    let shift : integer = UInt(tsize::imm3) - esize;

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_sqshl_z_p_zi_zdn__2">​</a>

Is the name of the source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_sqshl_z_p_zi_t__14">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<T\>**  |
|----------|----------|------------|
| `00`     | `00`     | `RESERVED` |
| `00`     | `01`     | `B`        |
| `00`     | `1x`     | `H`        |
| `01`     | `xx`     | `S`        |
| `1x`     | `xx`     | `D`        |

<!-- -->

\<Pg\>  
<a href="" id="isa_sqshl_z_p_zi_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<const\>  
<a href="" id="isa_sqshl_z_p_zi_const__9">​</a>

Is the immediate shift amount, in the range 0 to number of bits per element minus 1, encoded in “tszh:tszl:imm3”.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(dn);
    let mask : bits(PL) = P{PL}(g);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let op1elt : bits(esize) = GetElem{esize, VL}(operand1, e);
        let element1 : integer = SInt(op1elt);
        if ActivePredicateElement{PL}(mask, e, esize) then
            let res : integer = element1 << shift;
            result = SetElem{VL, esize}(result, e,
                                        SignedSat{esize}(res));
        else
            let destelt : bits(esize) = GetElem{esize, VL}(operand1, e);
            result = SetElem{VL, esize}(result, e, destelt);
        end;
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
