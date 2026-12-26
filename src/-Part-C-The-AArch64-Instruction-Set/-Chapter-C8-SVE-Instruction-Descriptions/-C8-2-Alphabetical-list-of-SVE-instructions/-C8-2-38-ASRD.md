##### ​C8.2.38
ASRD

##### C8.2.38 ASRD

Arithmetic shift right for divide by immediate (predicated)

This instruction shifts right by immediate, preserving the sign bit, each Active element of the source vector, and destructively places the results in the corresponding elements of the source vector. The result rounds toward zero as in a signed division. The immediate shift amount is an unsigned value in the range 1 to number of bits per element. Inactive elements in the destination vector register remain unmodified.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abd4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abd4" />

</div>

###### Encoding

<div>

    ASRD  <Zdn>.<T>, <Pg>/M, <Zdn>.<T>, #<const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let tsize : bits(4) = tszh::tszl;
    if tsize == ‘0000’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << HighestSetBitNZ(tsize);
    let g : integer = UInt(Pg);
    let dn : integer = UInt(Zdn);
    let shift : integer = 2 * esize - UInt(tsize::imm3);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_asrd_z_p_zi_zdn__2">​</a>

Is the name of the source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_asrd_z_p_zi_t__14">​</a>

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
<a href="" id="isa_asrd_z_p_zi_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<const\>  
<a href="" id="isa_asrd_z_p_zi_const__2">​</a>

Is the immediate shift amount, in the range 1 to number of bits per element, encoded in “tszh:tszl:imm3”.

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
        if ActivePredicateElement{PL}(mask, e, esize) then
            var element1 : integer = SInt(GetElem{esize, VL}(operand1, e));
            if element1 < 0 then
                element1 = element1 + (1 << shift - 1);
            end;
            result = SetElem{VL, esize}(result, e, (element1 >> shift)[esize-1:0]);
        else
            let op1elt : bits(esize) = GetElem{esize, VL}(operand1, e);
            result = SetElem{VL, esize}(result, e, op1elt);
        end;
    end;
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of this instruction.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
