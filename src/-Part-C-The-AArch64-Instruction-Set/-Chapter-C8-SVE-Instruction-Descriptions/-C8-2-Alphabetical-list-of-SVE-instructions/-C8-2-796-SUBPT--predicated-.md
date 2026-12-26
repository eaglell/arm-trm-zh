##### ​C8.2.796
SUBPT (predicated)

##### C8.2.796 SUBPT (predicated)

Subtract checked pointer vectors (predicated)

This instruction subtracts, with pointer check, Active elements of the second source vector from corresponding elements of the first source vector and destructively places the results in the corresponding elements of the first source vector. Inactive elements in the destination vector register remain unmodified.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE2

###### (FEAT_SVE && FEAT_CPA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f0e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f0e" />

</div>

###### Encoding

<div>

    SUBPT  <Zdn>.D, <Pg>/M, <Zdn>.D, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) || !IsFeatureImplemented(FEAT_CPA) then
        EndOfDecode(Decode_UNDEF);
    end;
    let g : integer =  UInt(Pg);
    let dn : integer = UInt(Zdn);
    let m : integer =  UInt(Zm);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_subpt_z_p_zz_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_subpt_z_p_zz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_subpt_z_p_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV 64;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = Z{VL}(dn);
    let operand2 : bits(VL) = if AnyActiveElement{PL}(mask, 64) then Z{VL}(m) else Zeros{VL};
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element1 : bits(64) = GetElem{64, VL}(operand1, e);
        let element2 : bits(64) = GetElem{64, VL}(operand2, e);
        if ActivePredicateElement{PL}(mask, e, 64) then
            let res : bits(64) = element1 - element2;
            let address : bits(64) = PointerAddCheck(res, element1);
            result = SetElem{VL, 64}(result, e, address);
        else
            result = SetElem{VL, 64}(result, e, element1);
        end;
        Z{VL}(dn) = result;
    end;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of this instruction.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
