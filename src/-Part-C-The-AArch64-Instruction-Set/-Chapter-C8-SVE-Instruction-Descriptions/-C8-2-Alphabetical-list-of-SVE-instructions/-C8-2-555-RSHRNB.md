##### ​C8.2.555
RSHRNB

##### C8.2.555 RSHRNB

Rounding shift right narrow by immediate (bottom)

This instruction shifts each unsigned integer value in the source vector elements right by an immediate value, and places the rounded results in the even-numbered half-width destination elements, while setting the odd-numbered elements to zero. The immediate shift amount is an unsigned value in the range 1 to number of bits per element. This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aec6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aec6" />

</div>

###### Encoding

<div>

    RSHRNB  <Zd>.<T>, <Zn>.<Tb>, #<const>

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
    let shift : integer = 2 * esize - UInt(tsize::imm3);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_rshrnb_z_zi_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_rshrnb_z_zi_t__75">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<T\>**  |
|----------|----------|------------|
| `0`      | `00`     | `RESERVED` |
| `0`      | `01`     | `B`        |
| `0`      | `1x`     | `H`        |
| `1`      | `xx`     | `S`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_rshrnb_z_zi_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_rshrnb_z_zi_tb__7">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<Tb\>** |
|----------|----------|------------|
| `0`      | `00`     | `RESERVED` |
| `0`      | `01`     | `H`        |
| `0`      | `1x`     | `S`        |
| `1`      | `xx`     | `D`        |

<!-- -->

\<const\>  
<a href="" id="isa_rshrnb_z_zi_const__2">​</a>

Is the immediate shift amount, in the range 1 to number of bits per element, encoded in “tszh:tszl:imm3”.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (2 * esize);
    let operand : bits(VL) = Z{VL}(n);
    var result : bits(VL) = Zeros{VL};
    for e = 0 to elements-1 do
        let element : bits(2*esize) = GetElem{2*esize, VL}(operand, e);
        let res : integer = (UInt(element) + 1 << (shift-1)) >> shift;
        let narrowed : bits(esize) = res[esize-1:0];
        result = SetElem{VL, esize}(result, 2*e + 0, narrowed);
        result = SetElem{VL, esize}(result, 2*e + 1, Zeros{esize}());
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
