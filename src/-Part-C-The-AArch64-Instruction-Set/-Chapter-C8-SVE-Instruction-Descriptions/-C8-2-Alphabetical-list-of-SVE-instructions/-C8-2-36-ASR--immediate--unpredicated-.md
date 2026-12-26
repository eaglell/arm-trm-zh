##### ​C8.2.36 ASR
(immediate, unpredicated)

##### C8.2.36 ASR (immediate, unpredicated)

Arithmetic shift right by immediate (unpredicated)

This instruction shifts right by immediate, preserving the sign bit, each element of the source vector, and places the results in the corresponding elements of the destination vector. The immediate shift amount is an unsigned value in the range 1 to number of bits per element. This instruction is unpredicated.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af1a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af1a" />

</div>

###### Encoding

<div>

    ASR  <Zd>.<T>, <Zn>.<T>, #<const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let tsize : bits(4) = tszh::tszl;
    if tsize == ‘0000’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << HighestSetBitNZ(tsize);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let shift : integer = 2 * esize - UInt(tsize::imm3);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_asr_z_zi_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_asr_z_zi_t__16">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<T\>**  |
|----------|----------|------------|
| `00`     | `00`     | `RESERVED` |
| `00`     | `01`     | `B`        |
| `00`     | `1x`     | `H`        |
| `01`     | `xx`     | `S`        |
| `1x`     | `xx`     | `D`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_asr_z_zi_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<const\>  
<a href="" id="isa_asr_z_zi_const__2">​</a>

Is the immediate shift amount, in the range 1 to number of bits per element, encoded in “tszh:tszl:imm3”.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
        let shifted : bits(esize) = ASR(element1, shift);
        result = SetElem{VL, esize}(result, e, shifted);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
