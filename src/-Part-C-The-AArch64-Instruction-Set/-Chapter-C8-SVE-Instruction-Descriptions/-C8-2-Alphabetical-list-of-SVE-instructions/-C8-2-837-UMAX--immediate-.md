##### ​C8.2.837 UMAX
(immediate)

##### C8.2.837 UMAX (immediate)

Unsigned maximum with immediate (unpredicated)

This instruction determines the unsigned maximum of an immediate and each element of the source vector, and destructively places the results in the corresponding elements of the source vector. The immediate is an unsigned 8-bit value in the range 0 to 255, inclusive. This instruction is unpredicated.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89983?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89983" />

</div>

###### Encoding

<div>

    UMAX  <Zdn>.<T>, <Zdn>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let dn : integer = UInt(Zdn);
    let unsigned : boolean = TRUE;
    let imm : integer = if unsigned then UInt(imm8) else SInt(imm8);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_umax_z_zi_zdn__2">​</a>

Is the name of the source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_umax_z_zi_t__4">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<imm\>  
<a href="" id="isa_umax_z_zi_imm__37">​</a>

Is the unsigned immediate operand, in the range 0 to 255, encoded in the “imm8” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(dn);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let op1elt : bits(esize) = GetElem{esize, VL}(operand1, e);
        let element1 : integer = if unsigned then UInt(op1elt) else SInt(op1elt);
        let maximum : integer = Max(element1, imm);
        result = SetElem{VL, esize}(result, e, maximum[esize-1:0]);
    end;
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
