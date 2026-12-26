##### ​C8.2.908
USDOT (indexed)

##### C8.2.908 USDOT (indexed)

Unsigned by signed 8-bit integer dot product by indexed element to 32-bit integer

This instruction calculates the dot product of a group of four unsigned 8-bit integer values held in each 32-bit element of the first source vector multiplied by a group of four signed 8-bit integer values in an indexed 32-bit element of the second source vector, and then destructively adds the widened dot product to the corresponding 32-bit element of the destination vector.

The groups within the second source vector are specified using an immediate index that selects the same group position within each 128-bit vector segment.

This instruction is unpredicated.

ID_AA64ZFR0_EL1.I8MM indicates whether this instruction is implemented.

###### SVE

###### ((FEAT_SVE \|\| FEAT_SME) && FEAT_I8MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab0b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab0b" />

</div>

###### Encoding

<div>

    USDOT  <Zda>.S, <Zn>.B, <Zm>.B[<imm>]

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME)) ||
        !IsFeatureImplemented(FEAT_I8MM)) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 32;
    let index : integer = UInt(i2);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_usdot_z_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_usdot_z_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_usdot_z_zzzi_zm__4">​</a>

Is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_usdot_z_zzzi_imm__40">​</a>

Is the immediate index of a group of four 8-bit values within each 128-bit vector segment, in the range 0 to 3, encoded in the “i2” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let eltspersegment : integer = 128 DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let segmentbase : integer = e - e MOD eltspersegment;
        let s : integer = segmentbase + index;
        var res : bits(esize) = GetElem{esize, VL}(operand3, e);
        for i = 0 to 3 do
            let element1 : integer = UInt(GetElem{esize DIV 4, VL}(operand1, 4 * e + i));
            let element2 : integer = SInt(GetElem{esize DIV 4, VL}(operand2, 4 * s + i));
            res = res + element1 * element2;
        end;
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
