##### ​C8.2.909
USHLLB

##### C8.2.909 USHLLB

Unsigned shift left long by immediate (bottom)

This instruction shifts left by immediate each even-numbered unsigned element of the source vector, and places the results in the overlapping double-width elements of the destination vector. The immediate shift amount is an unsigned value in the range 0 to number of bits per element minus 1. This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e50?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e50" />

</div>

###### Encoding

<div>

    USHLLB  <Zd>.<T>, <Zn>.<Tb>, #<const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let tsize : bits(3) = tszh::tszl;
    if tsize == ‘000’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << HighestSetBitNZ(tsize);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let shift : integer = UInt(tsize::imm3) - esize;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_ushllb_z_zi_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_ushllb_z_zi_t__93">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<T\>**  |
|----------|----------|------------|
| `0`      | `00`     | `RESERVED` |
| `0`      | `01`     | `H`        |
| `0`      | `1x`     | `S`        |
| `1`      | `xx`     | `D`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_ushllb_z_zi_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_ushllb_z_zi_tb__18">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<Tb\>** |
|----------|----------|------------|
| `0`      | `00`     | `RESERVED` |
| `0`      | `01`     | `B`        |
| `0`      | `1x`     | `H`        |
| `1`      | `xx`     | `S`        |

<!-- -->

\<const\>  
<a href="" id="isa_ushllb_z_zi_const__9">​</a>

Is the immediate shift amount, in the range 0 to number of bits per element minus 1, encoded in “tszh:tszl:imm3”.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (2 * esize);
    let operand : bits(VL) = Z{VL}(n);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element : bits(esize) = GetElem{esize, VL}(operand, 2*e + 0);
        let shifted_value : integer = UInt(element) << shift;
        result = SetElem{VL, 2*esize}(result, e, shifted_value[2*esize-1:0]);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
